#!/usr/bin/env python3
"""episodio — baixa um episódio do podcast Astronomy Daily (transcrição e texto do blog que lista as fontes).

Uso:  python3 tools/episodio.py https://www.astronomydaily.io/episodes/<slug>/ PASTA_FORA_DO_REPOSITORIO

Grava em PASTA: transcricao.txt (só a transcrição), blog_episodio.txt (o post que acompanha o episódio, com a lista de
fontes; pode não existir) e episodio.json (url, titulo, data AAAA-MM-DD, duracao, blog_url). O conteúdo é dado não confiável.
Códigos: 0 certo; 1 a página não abriu; 2 argumentos; 3 a página não tem transcrição.
"""
import datetime
import html
import json
import os
import re
import subprocess
import sys

BASE = "https://www.astronomydaily.io"


def baixa(url):
    r = subprocess.run(["curl", "-sSL", "--fail", "--retry", "2", "-m", "40", "-A", "Mozilla/5.0", url], capture_output=True)
    if r.returncode:
        print(f"não abriu: {url}: {r.stderr.decode(errors='replace').strip()}", file=sys.stderr)
        return ""
    return r.stdout.decode("utf-8", "replace")


def texto(s):
    s = re.sub(r"(?s)<(script|style).*?</\1>", "", s)
    s = re.sub(r"<(br|/p|/div|/h\d|/li)[^>]*>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return "\n".join(l.strip() for l in s.split("\n") if l.strip())


def main():
    if len(sys.argv) != 3 or not re.match(re.escape(BASE) + r"/episodes/[\w-]+/?$", sys.argv[1]):
        print(__doc__, file=sys.stderr)
        return 2
    url, pasta = sys.argv[1].rstrip("/") + "/", sys.argv[2]
    pagina = baixa(url)
    if not pagina:
        return 1
    t = texto(pagina)
    m = re.search(r"\nTranscript\n(?:\(click to expand\)\n)?(.*?)(?:\nNext\n|\nShare Episode\n)", t, re.S)
    if not m:
        print("a página abriu, mas não tem transcrição", file=sys.stderr)
        return 3
    os.makedirs(pasta, exist_ok=True)
    titulo = t.split(" - Astronomy Daily")[0].strip()
    d = re.search(r"\b((?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4})\b", t)
    data = datetime.datetime.strptime(d[1], "%B %d, %Y").date().isoformat() if d else ""
    dur = re.search(r"•\s*(\d+:\d\d)", t)
    blog_url, slug = "", url.rstrip("/").split("/")[-1]
    vistos = []
    for h in re.findall(r'href="(/blog/[\w-]+/)"', baixa(BASE + "/blog/")):
        if h in vistos:
            continue
        vistos.append(h)
        if len(vistos) > 12:
            break
        b = baixa(BASE + h)
        if slug in b:
            blog_url = BASE + h
            open(os.path.join(pasta, "blog_episodio.txt"), "w", encoding="utf-8").write(texto(b))
            break
    open(os.path.join(pasta, "transcricao.txt"), "w", encoding="utf-8").write(m[1].strip() + "\n")
    info = {"url": url, "titulo": titulo, "data": data, "duracao": dur[1] if dur else "", "blog_url": blog_url}
    json.dump(info, open(os.path.join(pasta, "episodio.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(info, ensure_ascii=False, indent=2), f"\ntranscrição: {len(m[1].split())} palavras")
    return 0


if __name__ == "__main__":
    sys.exit(main())
