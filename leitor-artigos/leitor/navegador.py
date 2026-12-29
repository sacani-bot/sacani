"""Usa o Chrome, o Edge ou o Chromium da máquina, sem janela, para gerar PDF, mapa e vídeo.

Roda em processo separado (python -m leitor.navegador, tarefa em JSON pela entrada padrão), com prazo:
o código das animações é escrito por IA, então a página fica sem rede e é encerrada se travar.
"""
import base64, json, shutil, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WEB = RAIZ / "web"


class ErroNavegador(RuntimeError):
    pass


def ffmpeg():
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return shutil.which("ffmpeg")


def rodar(tarefa, prazo=600, cancelado=None):
    p = subprocess.Popen([sys.executable, "-m", "leitor.navegador"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         cwd=RAIZ, text=True, encoding="utf-8", creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    entrada, passou = json.dumps(tarefa), 0
    while True:
        try:
            out, err = p.communicate(entrada, timeout=2)
            break
        except subprocess.TimeoutExpired:
            entrada = None
            passou += 2
            if passou > prazo or (cancelado and cancelado.is_set()):
                p.kill()
                p.communicate()
                raise ErroNavegador("a geração passou do prazo" if passou > prazo else "cancelado")
    if p.returncode:
        ls = [x for x in err.strip().splitlines() if x.strip()]
        raise ErroNavegador(next((x[6:] for x in ls if x.startswith("ERRO: ")), ls[-1] if ls else "falha no navegador"))
    return json.loads(out or "{}")


def _abre(pw):
    falhas = []
    for op in ({}, {"channel": "chrome"}, {"channel": "msedge"}):
        try:
            return pw.chromium.launch(**op)
        except Exception as e:
            falhas.append(str(e).splitlines()[0])
    raise ErroNavegador("não achei Chrome, Edge nem Chromium. Instale o Google Chrome ou rode: playwright install chromium")


def _data_uri(caminho):
    tipo = "png" if str(caminho).lower().endswith("png") else "jpeg"
    return f"data:image/{tipo};base64," + base64.b64encode(Path(caminho).read_bytes()).decode()


def _principal(t):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        nav = _abre(pw)
        ctx = nav.new_context(viewport={"width": 1920, "height": 1080})
        ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(("data:", "about:", "blob:")) else r.abort())
        pg = ctx.new_page()
        erros = []
        pg.on("pageerror", lambda e: erros.append(str(e)))
        if t["tipo"] == "teste":
            r = {"navegador": nav.version, "ffmpeg": bool(ffmpeg())}
        elif t["tipo"] == "pdf":
            pg.set_content(t["html"])
            pg.evaluate("document.fonts.ready")
            pg.pdf(path=t["saida"], width=t.get("largura", "210mm"), height=t.get("altura", "297mm"), print_background=True, prefer_css_page_size=True)
            r = {}
        elif t["tipo"] == "slides":
            pg.set_content('<!doctype html><meta charset=utf-8><style>@page{size:13.333in 7.5in;margin:0}body{margin:0}.slide{width:13.333in;height:7.5in;break-after:page}</style><body></body>')
            pg.add_script_tag(path=str(WEB / "slides.js"))
            imgs = {k: _data_uri(v) for k, v in t["imagens"].items()}
            pg.evaluate("([ss,im])=>{for(const s of ss)document.body.appendChild(slideHTML(s,n=>im[n]))}", [t["slides"], imgs])
            pg.wait_for_function("[...document.images].every(i=>i.complete)")
            pg.pdf(path=t["saida"], width="13.333in", height="7.5in", print_background=True)
            r = {}
        elif t["tipo"] == "mapa":
            pg.set_content("<!doctype html><meta charset=utf-8><body style='margin:0'></body>")
            pg.add_script_tag(path=str(WEB / "mapa.js"))
            m = pg.evaluate("m=>{const r=mapaSVG(m,{detalhes:true});document.body.innerHTML=r.svg;return r}", t["mapa"])
            Path(t["base"] + ".svg").write_text(m["svg"], encoding="utf-8")
            L, A = int(m["largura"]) + 1, int(m["altura"]) + 1
            pg.pdf(path=t["base"] + ".pdf", width=f"{L}px", height=f"{A + 1}px", print_background=True)
            esc = min(2, 9000 / max(L, A))
            p2 = nav.new_context(viewport={"width": L, "height": A}, device_scale_factor=esc).new_page()
            p2.set_content("<!doctype html><meta charset=utf-8><body style='margin:0'>" + m["svg"] + "</body>")
            p2.screenshot(path=t["base"] + ".png")
            r = {"largura": L, "altura": A}
        else:
            r = _video(pg, t, erros)
        nav.close()
    print(json.dumps(r))


def _video(pg, t, erros):
    pg.set_content("<!doctype html><meta charset=utf-8><body></body>")
    spec = {**t["cena"], "imagens": {k: _data_uri(v) for k, v in t["cena"].get("imagens", {}).items()}}
    pg.add_script_tag(path=str(WEB / "anim_base.js"))
    pg.evaluate("s=>preparaCena(s)", spec)
    codigo = t["cena"].get("codigo") or (WEB / "anim_modelos.js").read_text("utf-8")
    pg.add_script_tag(content=codigo + "\nwindow.__d=DURACAO;window.__q=t=>{ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;desenha(t);return cv.toDataURL('image/jpeg',.92)};")
    if erros or not pg.evaluate("typeof window.__q==='function'"):
        raise ErroNavegador("erro no código: " + (erros[0] if erros else "faltou DURACAO ou desenha(t)"))
    dur = min(40, max(3, float(pg.evaluate("__d"))))
    fps = t.get("fps", 30)
    folha = t.get("folha")
    ts = [min(dur - .05, dur * f) for f in (.12, .4, .7, .98)] if folha else [i / fps for i in range(round(dur * fps))]
    exe = ffmpeg()
    if not exe:
        raise ErroNavegador("ffmpeg não encontrado")
    if t.get("capa"):
        Path(t["capa"]).write_bytes(base64.b64decode(pg.evaluate("t=>__q(t)", dur * .62).split(",", 1)[1]))
    saida = (["-vf", "scale=960:-1,tile=2x2", "-frames:v", "1"] if folha else
             ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]) + [t["saida"]]
    ff = subprocess.Popen([exe, "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(fps), "-i", "-", *saida], stdin=subprocess.PIPE)
    try:
        for x in ts:
            ff.stdin.write(base64.b64decode(pg.evaluate("t=>__q(t)", x).split(",", 1)[1]))
    finally:
        ff.stdin.close()
    if ff.wait():
        raise ErroNavegador("o ffmpeg não conseguiu montar o vídeo")
    return {"duracao": dur}


if __name__ == "__main__":
    try:
        _principal(json.load(sys.stdin))
    except Exception as e:
        print("ERRO: " + str(e).splitlines()[0], file=sys.stderr)
        sys.exit(1)
