#!/usr/bin/env python3
"""figtool — extração de figuras de PDFs científicos por renderização da região da página.

As figuras de artigos costumam ser vetoriais, então recortamos a região da página
(acima da legenda) e renderizamos a 300 dpi, aparando as bordas brancas.

Uso:
  figtool.py captions PDF                      lista todas as legendas (página, rótulo, retângulo)
  figtool.py auto PDF OUTDIR [--dpi 300]       recorte automático de todas as figuras + auto.json
  figtool.py clip PDF PAG X0 Y0 X1 Y1 OUT.png  recorte manual (pontos PDF, origem no canto superior esquerdo; PAG começa em 1)
  figtool.py page PDF PAG OUT.png [--dpi 80]   prévia da página com grade de coordenadas (para escolher o recorte)
  figtool.py join OUT.png A.png B.png [...]    empilha recortes verticalmente (figura que ocupa mais de uma página)
  figtool.py sheet OUTDIR OUT.png              folha de contato com todas as figuras de OUTDIR
"""
import argparse
import json
import os
import re
import sys

import pymupdf as fitz
from PIL import Image, ImageChops, ImageDraw

CAP_RE = re.compile(
    r"^\s*(Figure|Fig\.|FIG\.|Figura|Scheme|Chart|Extended Data Fig\.)\s*([A-Z]?\.?\s?\d+[a-z]?)\s*([.:|—–-])",
    re.I,
)


def trim_white(im, pad=14, thresh=14):
    """Apara bordas brancas (ou quase brancas) e devolve a imagem com uma pequena margem."""
    rgb = im.convert("RGB")
    bg = Image.new("RGB", rgb.size, (255, 255, 255))
    diff = ImageChops.difference(rgb, bg).convert("L").point(lambda p: 255 if p > thresh else 0)
    box = diff.getbbox()
    if not box:
        return rgb
    x0, y0, x1, y1 = box
    x0, y0 = max(0, x0 - pad), max(0, y0 - pad)
    x1, y1 = min(rgb.width, x1 + pad), min(rgb.height, y1 + pad)
    return rgb.crop((x0, y0, x1, y1))


def render_clip(page, rect, dpi=300, trim=True):
    rect = fitz.Rect(rect) & page.rect
    pix = page.get_pixmap(matrix=fitz.Matrix(dpi / 72, dpi / 72), clip=rect, alpha=False)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    return trim_white(im) if trim else im


def text_blocks(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0 or not b["lines"]:
            continue
        lines = ["".join(s["text"] for s in ln["spans"]) for ln in b["lines"]]
        text = " ".join(t.strip() for t in lines if t.strip())
        if not text:
            continue
        sizes = [s["size"] for ln in b["lines"] for s in ln["spans"] if s["text"].strip()]
        out.append(
            {
                "rect": fitz.Rect(b["bbox"]),
                "text": text,
                "first": lines[0].strip(),
                "nlines": len([t for t in lines if t.strip()]),
                "size": sorted(sizes)[len(sizes) // 2] if sizes else 0,
            }
        )
    return out


def find_captions(page):
    caps = []
    for b in text_blocks(page):
        m = CAP_RE.match(b["first"])
        if m:
            label = re.sub(r"\s+", "", m.group(2))
            kind = "Scheme" if m.group(1).lower().startswith("scheme") else "Figure"
            caps.append({"kind": kind, "label": label, "rect": b["rect"], "text": b["text"]})
    return caps


def graphics_rects(page):
    rects = []
    for info in page.get_image_info():
        r = fitz.Rect(info["bbox"])
        if r.width > 8 and r.height > 8:
            rects.append(r)
    try:
        for d in page.get_drawings():
            r = fitz.Rect(d["rect"])
            if r.is_empty and not (r.width > 2 or r.height > 2):
                continue
            # ignora fios de página inteira (cabeçalho/rodapé) e retângulos de fundo da página
            if r.width > 0.9 * page.rect.width and r.height > 0.9 * page.rect.height:
                continue
            rects.append(r)
    except Exception:
        pass
    return rects


def auto_region(page, cap, caps, blocks, graphics):
    pr = page.rect
    xs0 = min([b["rect"].x0 for b in blocks] + [pr.width * 0.08])
    xs1 = max([b["rect"].x1 for b in blocks] + [pr.width * 0.92])
    textw = xs1 - xs0
    c = cap["rect"]
    mid = (xs0 + xs1) / 2
    if c.width > 0.62 * textw or (c.x0 < mid - 20 and c.x1 > mid + 20):
        col = (xs0 - 4, xs1 + 4)  # largura total
    elif (c.x0 + c.x1) / 2 < mid:
        col = (xs0 - 4, mid + 2)
    else:
        col = (mid - 2, xs1 + 4)

    def in_col(r):
        cx = (r.x0 + r.x1) / 2
        return col[0] - 6 <= cx <= col[1] + 6

    body_size = sorted(b["size"] for b in blocks)[len(blocks) // 2] if blocks else 10
    top_margin = pr.height * 0.045
    upper = top_margin
    # cabeçalho corrente (título abreviado, nome da revista) fica fora da figura
    for b in blocks:
        r = b["rect"]
        if r.y1 < pr.height * 0.085 and b["nlines"] <= 2:
            upper = max(upper, r.y1 + 1)
    # limite superior: legenda anterior na mesma coluna ou parágrafo de corpo de texto
    for other in caps:
        r = other["rect"]
        if r.y1 <= c.y0 - 2 and in_col(r):
            upper = max(upper, r.y1)
    colw = col[1] - col[0]
    for b in blocks:
        r = b["rect"]
        if r.y1 > c.y0 - 2 or not in_col(r) or r.y1 <= upper:
            continue
        paragraph_like = b["nlines"] >= 3 and r.width >= 0.72 * colw and abs(b["size"] - body_size) < 1.2
        if not paragraph_like:
            continue
        overlaps = any((g & r).get_area() > 0.25 * r.get_area() for g in graphics)
        if not overlaps:
            upper = max(upper, r.y1)

    cand = [g for g in graphics if in_col(g) and g.y0 >= upper - 3 and g.y1 <= c.y0 + 6 and g.x0 >= col[0] - 12 and g.x1 <= col[1] + 12]
    if cand:
        region = fitz.Rect(cand[0])
        for g in cand[1:]:
            region |= g
        # inclui rótulos de eixos e legendas internas próximos à região
        for _ in range(2):
            for b in blocks:
                r = b["rect"]
                if r.y1 > c.y0 + 1 or r.y0 < upper - 1 or not in_col(r):
                    continue
                grown = fitz.Rect(region.x0 - 34, region.y0 - 26, region.x1 + 34, region.y1 + 26)
                if grown.intersects(r):
                    region |= r
        region = fitz.Rect(region.x0 - 6, region.y0 - 6, region.x1 + 6, min(region.y1 + 6, c.y0 - 1))
        method = "graficos"
    else:
        # legenda lateral (comum na A&A): a figura fica ao lado da legenda, não acima
        side = [g for g in graphics if (g.x1 <= c.x0 + 4 or g.x0 >= c.x1 - 4) and g.y1 <= c.y1 + 14 and g.y0 >= upper - 3 and g.width > 6 and g.height > 6]
        prev = [o["rect"].y1 for o in caps if o["rect"].y1 <= c.y0 - 2]
        floor = max(prev) if prev else upper
        side = [g for g in side if g.y0 >= floor - 3]
        if side:
            region = fitz.Rect(side[0])
            for g in side[1:]:
                region |= g
            for b in blocks:
                r = b["rect"]
                if r.intersects(c) or r.y0 < floor - 1 or r.y1 > c.y1 + 14:
                    continue
                grown = fitz.Rect(region.x0 - 30, region.y0 - 24, region.x1 + 30, region.y1 + 24)
                if grown.intersects(r) and not (b["nlines"] >= 3 and abs(b["size"] - body_size) < 1.2 and r.width > 0.3 * textw):
                    region |= r
            region = fitz.Rect(region.x0 - 6, region.y0 - 6, region.x1 + 6, region.y1 + 6)
            method = "legenda-lateral"
        else:
            region = fitz.Rect(col[0], upper + 2, col[1], c.y0 - 2)
            method = "area-acima-da-legenda"
    region &= pr
    return region, method


def cmd_captions(args):
    doc = fitz.open(args.pdf)
    for i, page in enumerate(doc, 1):
        for cap in find_captions(page):
            r = cap["rect"]
            print(f"p{i:>2}  {cap['kind']} {cap['label']:<5} [{r.x0:.0f},{r.y0:.0f},{r.x1:.0f},{r.y1:.0f}]  {cap['text'][:150]}")
    print(f"(páginas: {len(doc)}; tamanho da página 1: {doc[0].rect.width:.0f} x {doc[0].rect.height:.0f} pt)")


def cmd_auto(args):
    doc = fitz.open(args.pdf)
    os.makedirs(args.outdir, exist_ok=True)
    result = []
    for i, page in enumerate(doc, 1):
        caps = find_captions(page)
        if not caps:
            continue
        blocks = text_blocks(page)
        graphics = graphics_rects(page)
        for cap in caps:
            region, method = auto_region(page, cap, caps, blocks, graphics)
            name = f"auto_{'S' if cap['kind'] == 'Scheme' else 'F'}{cap['label'].replace('.', '_')}_p{i}.png"
            ok = region.width > 30 and region.height > 30
            if ok:
                im = render_clip(page, region, args.dpi)
                im.save(os.path.join(args.outdir, name), optimize=True)
            result.append(
                {
                    "kind": cap["kind"],
                    "label": cap["label"],
                    "page": i,
                    "caption_rect": [round(v, 1) for v in cap["rect"]],
                    "clip": [round(v, 1) for v in region],
                    "method": method,
                    "file": name if ok else None,
                    "size_px": list(im.size) if ok else None,
                    "caption": cap["text"],
                }
            )
            print(f"p{i:>2} {cap['kind']} {cap['label']:<5} clip={[round(v) for v in region]} {method:<22} -> {name if ok else 'FALHOU'} {im.size if ok else ''}")
    with open(os.path.join(args.outdir, "auto.json"), "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
    print(f"{len(result)} legendas processadas; detalhes em {os.path.join(args.outdir, 'auto.json')}")


def cmd_clip(args):
    doc = fitz.open(args.pdf)
    page = doc[args.page - 1]
    im = render_clip(page, fitz.Rect(args.x0, args.y0, args.x1, args.y1), args.dpi, trim=not args.no_trim)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    im.save(args.out, optimize=True)
    print(f"{args.out} {im.size}")


def cmd_page(args):
    doc = fitz.open(args.pdf)
    page = doc[args.page - 1]
    s = args.dpi / 72
    pix = page.get_pixmap(matrix=fitz.Matrix(s, s), alpha=False)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    d = ImageDraw.Draw(im)
    w, h = page.rect.width, page.rect.height
    for x in range(0, int(w) + 1, 50):
        d.line([(x * s, 0), (x * s, h * s)], fill=(255, 120, 120) if x % 100 else (230, 40, 40), width=1)
        if x % 100 == 0:
            d.text((x * s + 2, 2), str(x), fill=(200, 0, 0))
    for y in range(0, int(h) + 1, 50):
        d.line([(0, y * s), (w * s, y * s)], fill=(120, 120, 255) if y % 100 else (40, 40, 230), width=1)
        if y % 100 == 0:
            d.text((2, y * s + 2), str(y), fill=(0, 0, 200))
    for cap in find_captions(page):
        r = cap["rect"]
        d.rectangle([r.x0 * s, r.y0 * s, r.x1 * s, r.y1 * s], outline=(0, 160, 0), width=2)
    im.save(args.out)
    print(f"{args.out} {im.size} (página {args.page}: {w:.0f} x {h:.0f} pt; grade a cada 50 pt; legendas em verde)")


def cmd_join(args):
    ims = [Image.open(p).convert("RGB") for p in args.parts]
    w = max(i.width for i in ims)
    gap = 24
    out = Image.new("RGB", (w, sum(i.height for i in ims) + gap * (len(ims) - 1)), (255, 255, 255))
    y = 0
    for i in ims:
        out.paste(i, ((w - i.width) // 2, y))
        y += i.height + gap
    out.save(args.out, optimize=True)
    print(f"{args.out} {out.size}")


def cmd_sheet(args):
    files = sorted(f for f in os.listdir(args.dir) if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp")))
    if not files:
        sys.exit("nenhuma imagem")
    cell, cols = 420, 4
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell, rows * (cell + 22)), (245, 245, 245))
    d = ImageDraw.Draw(sheet)
    for n, f in enumerate(files):
        im = Image.open(os.path.join(args.dir, f)).convert("RGB")
        im.thumbnail((cell - 12, cell - 12))
        x, y = (n % cols) * cell, (n // cols) * (cell + 22)
        sheet.paste(im, (x + (cell - im.width) // 2, y + 22 + (cell - im.height) // 2))
        d.text((x + 6, y + 4), f, fill=(0, 0, 0))
    sheet.save(args.out)
    print(f"{args.out} {sheet.size} ({len(files)} imagens)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("captions"); p.add_argument("pdf"); p.set_defaults(fn=cmd_captions)
    p = sub.add_parser("auto"); p.add_argument("pdf"); p.add_argument("outdir"); p.add_argument("--dpi", type=int, default=300); p.set_defaults(fn=cmd_auto)
    p = sub.add_parser("clip"); p.add_argument("pdf"); p.add_argument("page", type=int)
    for k in ("x0", "y0", "x1", "y1"):
        p.add_argument(k, type=float)
    p.add_argument("out"); p.add_argument("--dpi", type=int, default=300); p.add_argument("--no-trim", action="store_true"); p.set_defaults(fn=cmd_clip)
    p = sub.add_parser("page"); p.add_argument("pdf"); p.add_argument("page", type=int); p.add_argument("out"); p.add_argument("--dpi", type=int, default=80); p.set_defaults(fn=cmd_page)
    p = sub.add_parser("join"); p.add_argument("out"); p.add_argument("parts", nargs="+"); p.set_defaults(fn=cmd_join)
    p = sub.add_parser("sheet"); p.add_argument("dir"); p.add_argument("out"); p.set_defaults(fn=cmd_sheet)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
