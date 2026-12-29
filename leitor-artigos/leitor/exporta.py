"""Arquivos para levar embora: DOCX, HTML para PDF, Markdown, OPML e ZIP."""
import html as H
import re, zipfile
from pathlib import Path
from xml.sax.saxutils import quoteattr

from docx import Document
from docx.shared import Cm, Pt, RGBColor

from .pdf import CATEGORIAS


def conta_palavras(md):
    fala = [x for x in md.splitlines() if x.strip() and not re.match(r"\s*(#|\[(VISUAL|SOM))", x)]
    return sum(len(re.findall(r"\w[\w\-,.]*", x)) for x in fala)


def _blocos(md):
    for x in md.splitlines():
        x = x.strip()
        if not x or x.startswith("# ") or re.fullmatch(r"\*[^*].*\*", x):
            continue                                    # título e linha fina entram pelo cabeçalho
        if x.startswith("## "):
            yield "h", x[3:]
        elif x.startswith("["):
            yield "m", x
        else:
            yield "p", x.replace("**", "")


def docx(md, saida, titulo, sub):
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2.4)
    s.top_margin = s.bottom_margin = Cm(2)
    n = d.styles["Normal"]
    n.font.name, n.font.size = "Calibri", Pt(12)
    n.paragraph_format.space_after, n.paragraph_format.line_spacing = Pt(8), 1.2
    h1 = d.add_heading(titulo, 1)
    h1.runs[0].font.color.rgb, h1.runs[0].font.size = RGBColor(0x1C, 0x23, 0x33), Pt(20)
    if sub:
        r = d.add_paragraph().add_run(sub)
        r.italic, r.font.color.rgb = True, RGBColor(0x55, 0x5B, 0x66)
    for t, x in _blocos(md):
        if t == "h":
            h = d.add_heading(x, 2)
            h.runs[0].font.color.rgb = RGBColor(0x1D, 0x5F, 0x8A)
        elif t == "m":
            r = d.add_paragraph().add_run(x)
            r.italic, r.font.size, r.font.color.rgb = True, Pt(10), RGBColor(0x1D, 0x5F, 0x8A)
        else:
            d.add_paragraph(x)
    d.save(saida)


def html(md, titulo, sub):
    corpo = "".join({"h": f"<h2>{H.escape(x)}</h2>", "m": f"<p class=m>{H.escape(x)}</p>", "p": f"<p>{H.escape(x)}</p>"}[t] for t, x in _blocos(md))
    return f"""<!doctype html><html lang=pt-BR><meta charset=utf-8><style>@page{{size:A4;margin:20mm 24mm}}
body{{font:11.5pt/1.55 Georgia,'Times New Roman',serif;color:#1c2333}}h1{{font-size:21pt;line-height:1.2;margin:0 0 4mm}}h2{{font-size:13pt;color:#1d5f8a;margin:6mm 0 2mm;break-after:avoid}}
p{{margin:0 0 3mm;orphans:3;widows:3}}.s{{color:#555b66;font-style:italic;margin-bottom:7mm}}.m{{font:italic 9.5pt Arial,sans-serif;color:#1d5f8a;break-after:avoid}}</style>
<h1>{H.escape(titulo)}</h1><p class=s>{H.escape(sub)}</p>{corpo}</html>"""


def grifos_md(gs, d, saida):
    out = [f"# Grifos: {d['titulo_pt'] or d['titulo']}", ""]
    for g in gs:
        out += [f"## {g['id']} · página {g['pag']} · {CATEGORIAS[g['cat']][0]}", "", f"> {g['trecho']}", "", g["traducao"], "", f"*{g['nota']}*", ""]
    Path(saida).write_text("\n".join(out), "utf-8")


def _filhos(m):
    f = {}
    for n in m["nos"]:
        f.setdefault(n["pai"], []).append(n)
    return f


def mapa_md(m, saida):
    f, out = _filhos(m), [f"# {m['centro']}", "", m["resumo"], ""]
    def desce(pai, nivel):
        for n in f.get(pai, []):
            pag = f" (p. {n['pag']})" if n["pag"] else ""
            out.append("  " * nivel + f"- **{n['titulo']}**" + (f": {n['detalhe']}" if n["detalhe"] else "") + pag)
            desce(n["id"], nivel + 1)
    desce("centro", 0)
    Path(saida).write_text("\n".join(out) + "\n", "utf-8")


def mapa_opml(m, saida):
    f = _filhos(m)
    def no(n):
        nota = n["detalhe"] + (f" (p. {n['pag']})" if n["pag"] else "")
        return f"<outline text={quoteattr(n['titulo'])} _note={quoteattr(nota)}>" + "".join(map(no, f.get(n["id"], []))) + "</outline>"
    Path(saida).write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<opml version="2.0"><head><title>{H.escape(m["centro"])}</title></head><body>'
                           f"<outline text={quoteattr(m['centro'])} _note={quoteattr(m['resumo'])}>" + "".join(map(no, f.get("centro", []))) + "</outline></body></opml>", "utf-8")


def zipar(saida, arquivos):
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        for a in arquivos:
            z.write(a, Path(a).name)


def pacote(projeto, saida):
    """Tudo o que já ficou pronto, em pastas com nome de gente."""
    from .projeto import ETAPAS, le_json
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        for i, (e, nome, _) in enumerate(ETAPAS, 1):
            for a in projeto.estado["etapas"][e]["arquivos"]:
                arq = projeto.pasta / e / a["nome"]
                if a["rotulo"] and arq.exists() and arq.suffix != ".json":
                    if arq.name == "imagens-do-artigo.zip":
                        for f in le_json(projeto.pasta / "figuras" / "figuras.json"):
                            z.write(projeto.pasta / "figuras" / f["arquivo"], f"{i} {nome}/{f['arquivo']}")
                    else:
                        z.write(arq, f"{i} {nome}/{arq.name}")
