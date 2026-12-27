#!/usr/bin/env python3
"""validar — controle de qualidade automático das matérias da newsletter.

Uso:
  validar.py materia   DIR [--mergulho-literal] [--curta]
                                                   materia.md (>= 4000 palavras, proibições, parágrafos, figuras);
                                                   --curta, ou "extensao": "curta" em fonte.json: reportagem curta
                                                   (2000 a 3000 palavras), a do tipo resumo do roteiro de produção
  validar.py figuras   DIR                         figuras.json + arquivos em imagens/
  validar.py fonte     DIR                         fonte.json (url_astrobiology dispensado com "origem_pauta": "editor")
  validar.py editorial DIR                         editorial.json (metadados editoriais)
  validar.py kit       DIR                         kit.json (30 tags maiúsculas, meta-texto, SEO, briefing)
  validar.py post      DIR [--sem-artigo]          post-blog.md (700–850 palavras, 16–20 parágrafos, um H2)
  validar.py tudo      DIR [...]                   todas as verificações

Sai com código 1 se houver ERRO. AVISOS não reprovam, mas devem ser lidos.
"""
import json
import os
import re
import sys
import unicodedata

PROIBIDAS = [
    (r"além disso", "conector proibido"),
    (r"no entanto", "conector proibido"),
    (r"por outro lado", "conector proibido"),
    (r"vale ressaltar", "conector proibido"),
    (r"é importante destacar", "conector proibido"),
    (r"nesse contexto", "conector proibido"),
    (r"neste contexto", "conector proibido"),
    (r"sendo assim", "conector proibido"),
    (r"dessa forma", "conector proibido"),
    (r"desta forma", "conector proibido"),
    (r"em suma", "conector proibido"),
    (r"por fim", "conector proibido"),
    (r"cabe destacar", "conector proibido"),
    (r"vale destacar", "conector proibido"),
    (r"vale lembrar", "conector proibido"),
    (r"navega\w*\s+p(?:or|el[oa]s?)\b", "metáfora gasta (navegar por)"),
    (r"explor\w+\s+o\s+tema", "metáfora gasta (explorar o tema)"),
    (r"fascinant\w*", "adjetivo proibido"),
    (r"incríve(?:l|is)", "adjetivo proibido"),
    (r"incrivelmente", "adjetivo proibido"),
    (r"surpreendent\w*", "adjetivo proibido"),
    (r"revolucionári\w*", "adjetivo proibido"),
    (r"impressionant\w*", "adjetivo proibido"),
]
MERGULHO = r"mergulh\w+\s+(?:em|n[oa]s?|nel[ea]s?|ness[ea]s?|nest[ea]s?|nisso|nisto|fundo)\b"

PROIBIDAS_POST = [
    r"além disso", r"no entanto", r"vale ressaltar", r"em suma", r"por fim",
    r"fascinant\w*", r"incríve(?:l|is)", r"revolucionári\w*", r"impressionant\w*",
]

FIG_RE = re.compile(r"^\[\[FIGURA:([a-z0-9_-]+)\]\]$")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF\U00002B00-\U00002BFF\U0001F000-\U0001F2FF]")


class Rel:
    def __init__(self, nome):
        self.nome, self.erros, self.avisos, self.infos = nome, [], [], []

    def erro(self, m):
        self.erros.append(m)

    def aviso(self, m):
        self.avisos.append(m)

    def info(self, m):
        self.infos.append(m)

    def imprime(self):
        print(f"== {self.nome}")
        for m in self.infos:
            print(f"   info : {m}")
        for m in self.avisos:
            print(f"   AVISO: {m}")
        for m in self.erros:
            print(f"   ERRO : {m}")
        print(f"   -> {'REPROVADO' if self.erros else 'APROVADO'} ({len(self.erros)} erro(s), {len(self.avisos)} aviso(s))")
        return not self.erros


def ler_json(path, rel):
    if not os.path.exists(path):
        rel.erro(f"arquivo ausente: {path}")
        return None
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except Exception as e:  # noqa: BLE001
        rel.erro(f"JSON inválido em {path}: {e}")
        return None


def blocos_md(path):
    with open(path, encoding="utf-8") as fh:
        txt = fh.read().replace("\r\n", "\n")
    return [b.strip() for b in re.split(r"\n\s*\n", txt) if b.strip()]


def n_palavras(t):
    return len(t.split())


def n_frases(t):
    t2 = re.sub(r"\b(?:et al|Fig|fig|Dr|Dra|Sr|Sra|p\.ex|etc|cf|vs|aprox|ca)\.", "x", t)
    t2 = re.sub(r"(\d)\.(\d)", r"\1,\2", t2)
    # inicial de nome próprio ("Daniel A. Yahalomi", "Instituto J. Heyrovský") não encerra frase
    t2 = re.sub(r"\b([A-ZÀ-Ý][\wÀ-ÿ]+ [A-Z])\.(?= [A-ZÀ-Ý])", r"\1", t2)
    return max(1, len(re.findall(r"[.!?…]+[\"”’)\]]*(?:\s|$)", t2)))


def checa_marcacao(blocos, rel, permite_h2=False):
    for i, b in enumerate(blocos, 1):
        for ln in b.split("\n"):
            s = ln.strip()
            if s.startswith("#") and not (permite_h2 and s.startswith("## ")):
                rel.erro(f"bloco {i}: subtítulo/título interno não permitido: {s[:60]!r}")
            if re.match(r"^(?:[-•–]\s+|\*\s+|\d+[.)]\s+)", s):
                rel.erro(f"bloco {i}: lista/enumeração vertical não permitida: {s[:60]!r}")
        if "**" in b or "__" in b:
            rel.erro(f"bloco {i}: negrito não permitido")
        if re.search(r"<[a-zA-Z/][^>]*>", b):
            rel.erro(f"bloco {i}: HTML não permitido no texto")
        if b.count("*") % 2:
            rel.erro(f"bloco {i}: marcação de itálico (*termo*) desbalanceada")


def curta_em(d):
    """Reportagem curta (tipo resumo: artigo lido só pelo resumo e pelo comunicado): "extensao": "curta" em fonte.json."""
    try:
        return str(json.load(open(os.path.join(d, "fonte.json"), encoding="utf-8")).get("extensao", "")).strip() == "curta"
    except Exception:  # noqa: BLE001
        return False


def v_materia(d, mergulho_literal=False, curta=False):
    rel = Rel("materia.md")
    curta = curta or curta_em(d)
    path = os.path.join(d, "materia.md")
    if not os.path.exists(path):
        rel.erro("materia.md ausente")
        return rel
    blocos = blocos_md(path)
    checa_marcacao(blocos, rel)
    figs = [(i, FIG_RE.match(b).group(1)) for i, b in enumerate(blocos) if FIG_RE.match(b)]
    for i, b in enumerate(blocos):
        if "[[" in b and not FIG_RE.match(b):
            rel.erro(f"bloco {i + 1}: marcador de figura malformado (use uma linha isolada [[FIGURA:figNN]])")
    paras = [b for b in blocos if not FIG_RE.match(b)]
    for p in paras:
        if "\n" in p:
            rel.erro(f"parágrafo com quebra de linha interna (cada parágrafo deve ficar em uma única linha): {p[:50]!r}")
            break
    total = sum(n_palavras(p) for p in paras)
    rel.info(f"palavras: {total} | parágrafos: {len(paras)} | figuras no texto: {len(figs)}" + (" | reportagem curta" if curta else ""))
    if curta:
        if total < 2000:
            rel.erro(f"texto com {total} palavras — a reportagem curta tem de 2000 a 3000 (faltam {2000 - total})")
        elif total > 3000:
            rel.erro(f"texto com {total} palavras — a reportagem curta tem no máximo 3000 (sobram {total - 3000})")
        if not 16 <= len(paras) <= 30:
            rel.aviso(f"{len(paras)} parágrafos (a reportagem curta pede entre 16 e 30 parágrafos densos)")
    else:
        if total < 4000:
            rel.erro(f"texto com {total} palavras — o mínimo é 4000 (faltam {4000 - total})")
        if not 32 <= len(paras) <= 50:
            rel.aviso(f"{len(paras)} parágrafos (a skill indica entre 32 e 50 parágrafos densos)")
    for i, p in enumerate(paras, 1):
        w = n_palavras(p)
        if w < 55:
            rel.erro(f"parágrafo {i} curto demais ({w} palavras; mínimo de quatro linhas ≈ 55+ palavras): {p[:50]!r}")
        elif w > 185:
            rel.erro(f"parágrafo {i} longo demais ({w} palavras; máximo de doze linhas ≈ 185 palavras): {p[:50]!r}")
        elif w > 165:
            rel.aviso(f"parágrafo {i} próximo do limite de doze linhas ({w} palavras)")
        if n_frases(p) < 2:
            rel.aviso(f"parágrafo {i} parece ter uma única frase")
    if paras:
        if n_palavras(paras[0]) < 100:
            rel.erro(f"abertura com {n_palavras(paras[0])} palavras (mínimo 100)")
        if n_palavras(paras[-1]) < 80:
            rel.erro(f"fechamento com {n_palavras(paras[-1])} palavras (mínimo 80)")
    texto = "\n".join(paras)
    for rx, motivo in PROIBIDAS:
        for m in re.finditer(rx, texto, flags=re.I):
            ctx = texto[max(0, m.start() - 40): m.end() + 40].replace("\n", " ")
            rel.erro(f"{motivo}: «{m.group(0)}» em …{ctx}…")
    for m in re.finditer(MERGULHO, texto, flags=re.I):
        ctx = texto[max(0, m.start() - 40): m.end() + 40].replace("\n", " ")
        msg = f"«{m.group(0)}» em …{ctx}…"
        if mergulho_literal:
            rel.aviso("verbo mergulhar: confirme que o uso é literal (mergulho real), nunca metáfora — " + msg)
        else:
            rel.erro("metáfora gasta (mergulhar em): " + msg)
    # aberturas repetidas em parágrafos consecutivos
    def abre(p):
        return " ".join(re.sub(r"[^\wÀ-ÿ ]", "", p.lower()).split()[:2])
    for a, b in zip(paras, paras[1:]):
        if abre(a) == abre(b):
            rel.aviso(f"dois parágrafos consecutivos começam igual: «{abre(a)}…»")
    # figuras
    fj = os.path.join(d, "figuras.json")
    if os.path.exists(fj):
        try:
            ids = [f["id"] for f in json.load(open(fj, encoding="utf-8"))]
        except Exception as e:  # noqa: BLE001
            ids = []
            rel.erro(f"figuras.json inválido: {e}")
        usados = [f for _, f in figs]
        for fid in ids:
            c = usados.count(fid)
            if c == 0:
                rel.erro(f"figura {fid} não aparece no texto (todas as figuras extraídas devem ser usadas)")
            elif c > 1:
                rel.erro(f"figura {fid} aparece {c} vezes no texto")
        for fid in usados:
            if fid not in ids:
                rel.erro(f"marcador [[FIGURA:{fid}]] não existe em figuras.json")
        if figs:
            if figs[0][0] == 0:
                rel.erro("a matéria não pode começar com uma figura (abertura é o primeiro parágrafo)")
            if figs[-1][0] == len(blocos) - 1:
                rel.erro("a matéria não pode terminar com uma figura (o fechamento é o último parágrafo)")
            run = 1
            for (i1, _), (i2, _) in zip(figs, figs[1:]):
                run = run + 1 if i2 == i1 + 1 else 1
                if run >= 3:
                    rel.erro("três ou mais figuras seguidas — intercale as figuras com o texto")
                    break
                if run == 2:
                    rel.aviso("duas figuras seguidas — prefira intercalar com parágrafos")
    else:
        rel.aviso("figuras.json ausente — marcadores de figura não foram conferidos")
    return rel


def v_figuras(d):
    rel = Rel("figuras.json")
    figs = ler_json(os.path.join(d, "figuras.json"), rel)
    if figs is None:
        return rel
    if not isinstance(figs, list) or not figs:
        rel.erro("figuras.json deve ser uma lista não vazia")
        return rel
    vistos = set()
    for f in figs:
        fid = f.get("id", "?")
        if not re.fullmatch(r"fig\d{2}", str(fid)):
            rel.erro(f"id inválido: {fid!r} (use fig01, fig02, …)")
        if fid in vistos:
            rel.erro(f"id duplicado: {fid}")
        vistos.add(fid)
        for k in ("arquivo", "rotulo_original", "legenda_original", "legenda_pt", "alt", "credito"):
            if not str(f.get(k, "")).strip():
                rel.erro(f"{fid}: campo obrigatório vazio: {k}")
        arq = os.path.join(d, str(f.get("arquivo", "")))
        if not os.path.isfile(arq):
            rel.erro(f"{fid}: arquivo de imagem ausente: {f.get('arquivo')}")
        else:
            try:
                from PIL import Image
                with Image.open(arq) as im:
                    w, h = im.size
                if w < 500:
                    rel.aviso(f"{fid}: imagem estreita ({w}x{h}px) — confira se o recorte está em 300 dpi")
                if w * h > 40_000_000:
                    rel.aviso(f"{fid}: imagem muito grande ({w}x{h}px)")
            except Exception as e:  # noqa: BLE001
                rel.erro(f"{fid}: imagem ilegível: {e}")
        cred = str(f.get("credito", ""))
        if cred and not cred.startswith("Crédito:"):
            rel.erro(f"{fid}: a linha de crédito deve começar com 'Crédito:'")
        if len(str(f.get("legenda_pt", "")).split()) < 12:
            rel.aviso(f"{fid}: legenda em português muito curta")
    rel.info(f"{len(figs)} figura(s)")
    return rel


ORIGENS_PAUTA = ("astrobiology", "editor")


def v_fonte(d):
    rel = Rel("fonte.json")
    f = ler_json(os.path.join(d, "fonte.json"), rel)
    if f is None:
        return rel
    # origem_pauta: "astrobiology" (padrão, pauta do resumo diário) ou "editor" (fonte primária enviada pelo
    # editor, matéria avulsa); só nesta última url_astrobiology deixa de ser obrigatório
    origem = f.get("origem_pauta", "astrobiology")
    if origem not in ORIGENS_PAUTA:
        rel.erro(f"origem_pauta inválida: {origem!r} (use \"astrobiology\" ou \"editor\"; ausente vale \"astrobiology\")")
    obrigatorios = ["titulo_original", "autores", "veiculo", "ano", "url_principal", "url_astrobiology", "licenca", "citacao_completa"]
    if origem == "editor":
        obrigatorios.remove("url_astrobiology")
        for k in ("url_astrobiology", "titulo_astrobiology"):
            if f.get(k):
                rel.aviso(f"origem_pauta é \"editor\", mas {k} está preenchido (deixe ausente ou vazio: não há post do Astrobiology.com nesta pauta)")
    for k in obrigatorios:
        if not f.get(k):
            rel.erro(f"campo obrigatório vazio: {k}")
    if f.get("autores") and not isinstance(f["autores"], list):
        rel.erro("autores deve ser uma lista")
    return rel


def v_editorial(d):
    rel = Rel("editorial.json")
    e = ler_json(os.path.join(d, "editorial.json"), rel)
    if e is None:
        return rel
    for k in ("cartola", "titulo", "linha_fina", "chamada_redes", "tags_blog", "estimativa_palavras", "nivel_tecnico", "fontes"):
        if not e.get(k):
            rel.erro(f"campo obrigatório vazio: {k}")
    tags = e.get("tags_blog") or []
    if len(tags) != 30:
        rel.erro(f"tags_blog deve ter exatamente 30 itens (tem {len(tags)})")
    if len({t.strip().lower() for t in tags}) != len(tags):
        rel.erro("tags_blog tem itens repetidos")
    if e.get("nivel_tecnico") not in ("Iniciante", "Intermediário", "Avançado"):
        rel.erro("nivel_tecnico deve ser Iniciante, Intermediário ou Avançado")
    lf = str(e.get("linha_fina", ""))
    if len(lf) > 170:
        rel.aviso(f"linha_fina longa ({len(lf)} caracteres; é um subtítulo de uma linha, até ~160)")
    ch = str(e.get("chamada_redes", ""))
    if len([ln for ln in ch.split("\n") if ln.strip()]) > 5:
        rel.erro("chamada_redes deve ter no máximo 5 linhas")
    if len(ch) > 400:
        rel.aviso(f"chamada_redes longa ({len(ch)} caracteres; o pedido é um texto curto, de até 5 linhas na tela)")
    nh = len(re.findall(r"#\w+", ch))
    if nh > 5 or nh < 1:
        rel.erro(f"chamada_redes deve ter de 1 a 5 hashtags (tem {nh})")
    if not EMOJI_RE.search(ch):
        rel.aviso("chamada_redes sem emojis")
    t = str(e.get("titulo", ""))
    if len(t) > 110:
        rel.aviso(f"título longo ({len(t)} caracteres)")
    pal = [w for w in t.split() if len(w) > 3]
    if pal and sum(1 for w in pal if w[0].isupper()) / len(pal) > 0.75:
        rel.aviso("título parece estar em Caixa Alta Em Cada Palavra")
    if not isinstance(e.get("fontes"), list):
        rel.erro("fontes deve ser uma lista")
    return rel


def v_kit(d):
    rel = Rel("kit.json")
    k = ler_json(os.path.join(d, "kit.json"), rel)
    if k is None:
        return rel
    tags = k.get("tags_maiusculas") or []
    if len(tags) != 30:
        rel.erro(f"tags_maiusculas deve ter exatamente 30 itens (tem {len(tags)})")
    for t in tags:
        if t != t.upper():
            rel.erro(f"tag não está em maiúsculas: {t!r}")
        if "," in t:
            rel.erro(f"tag contém vírgula: {t!r}")
    if len({t.strip() for t in tags}) != len(tags):
        rel.erro("tags_maiusculas tem itens repetidos")
    mt = k.get("meta_texto") or {}
    for c in ("chamada", "manchete", "paragrafos", "hashtags"):
        if not mt.get(c):
            rel.erro(f"meta_texto.{c} vazio")
    man = str(mt.get("manchete", "")).strip()
    if man:
        if not (man.startswith("🚨") and man.endswith("🚨")):
            rel.erro("meta_texto.manchete deve ter o alerta 🚨 dos dois lados")
        miolo = man.strip("🚨 ").strip()
        if miolo != miolo.upper():
            rel.erro("meta_texto.manchete deve estar toda em MAIÚSCULAS")
    if not EMOJI_RE.search(str(mt.get("chamada", ""))):
        rel.aviso("meta_texto.chamada sem emoji")
    ps = mt.get("paragrafos") or []
    if len(ps) != 3:
        rel.erro(f"meta_texto.paragrafos deve ter exatamente 3 parágrafos (tem {len(ps)})")
    for i, p in enumerate(ps, 1):
        w = n_palavras(p)
        if w > 48:
            rel.erro(f"meta_texto parágrafo {i} longo demais ({w} palavras; são 3 PEQUENOS parágrafos, até ~45 palavras)")
        if w < 12:
            rel.erro(f"meta_texto parágrafo {i} curto demais ({w} palavras)")
    if ps and not any(EMOJI_RE.search(p) for p in ps):
        rel.aviso("parágrafos do meta-texto sem emojis")
    hs = mt.get("hashtags") or []
    if not 5 <= len(hs) <= 12:
        rel.erro(f"meta_texto.hashtags deve ter de 5 a 12 hashtags (tem {len(hs)})")
    for h in hs:
        if not re.fullmatch(r"#[\wÀ-ÿ]+", h):
            rel.erro(f"hashtag malformada: {h!r}")
    seo = k.get("seo") or {}
    for c in ("titulo", "alternativos", "linha_fina", "meta_descricao", "slug", "palavra_chave", "secundarias"):
        if not seo.get(c):
            rel.erro(f"seo.{c} vazio")
    t = str(seo.get("titulo", ""))
    if t and not 55 <= len(t) <= 75:
        rel.erro(f"seo.titulo deve ter de 55 a 75 caracteres (tem {len(t)})")
    if len(seo.get("alternativos") or []) != 2:
        rel.erro("seo.alternativos deve ter exatamente 2 títulos")
    md = str(seo.get("meta_descricao", ""))
    if len(md) > 155:
        rel.erro(f"seo.meta_descricao deve ter até 155 caracteres (tem {len(md)})")
    slug = str(seo.get("slug", ""))
    if slug and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        rel.erro("seo.slug deve ter apenas minúsculas sem acento, dígitos e hífens")
    if len(seo.get("secundarias") or []) != 4:
        rel.erro("seo.secundarias deve ter exatamente 4 palavras-chave")
    pk = str(seo.get("palavra_chave", "")).lower()
    if pk and t and pk not in t.lower()[: max(len(pk) + 25, 45)]:
        rel.aviso("a palavra-chave principal deveria aparecer no começo do título SEO")
    for tt in [t] + list(seo.get("alternativos") or []):
        pal = [w for w in tt.split() if len(w) > 3]
        if pal and sum(1 for w in pal if w[0].isupper()) / len(pal) > 0.75:
            rel.aviso(f"título parece estar em Caixa Alta Em Cada Palavra: {tt!r}")
    br = k.get("briefing_imagens") or []
    if len(br) != 3:
        rel.erro(f"briefing_imagens deve ter exatamente 3 itens (tem {len(br)})")
    for b in br:
        for c in ("n", "posicao", "cena", "paragrafo"):
            if not b.get(c):
                rel.erro(f"briefing_imagens: campo vazio: {c}")
    return rel


def v_post(d, sem_artigo=False):
    rel = Rel("post-blog.md")
    path = os.path.join(d, "post-blog.md")
    if not os.path.exists(path):
        rel.erro("post-blog.md ausente")
        return rel
    blocos = blocos_md(path)
    checa_marcacao(blocos, rel, permite_h2=True)
    h2 = [i for i, b in enumerate(blocos) if b.startswith("## ")]
    if len(h2) != 1:
        rel.erro(f"a postagem deve ter exatamente um intertítulo (## …); tem {len(h2)}")
    img = {n: [i for i, b in enumerate(blocos) if b.strip() == f"[IMAGEM {n}]"] for n in (1, 2, 3)}
    for n, pos in img.items():
        if len(pos) != 1:
            rel.erro(f"o marcador [IMAGEM {n}] deve aparecer exatamente uma vez, sozinho em uma linha (aparece {len(pos)})")
    fecho_rev = [i for i, b in enumerate(blocos) if re.match(r"O estudo (?:foi|está|será) ", b)]
    saiba = [i for i, b in enumerate(blocos) if b.startswith("Saiba mais:")]
    if not saiba:
        rel.erro("falta a linha final 'Saiba mais:' com o link")
    elif saiba[-1] != len(blocos) - 1:
        rel.erro("'Saiba mais:' deve ser a última linha")
    elif not re.search(r"https?://\S+", blocos[saiba[-1]]):
        rel.erro("'Saiba mais:' deve trazer o link (DOI)")
    if not sem_artigo:
        if not fecho_rev:
            rel.erro("falta a linha 'O estudo foi publicado na revista …' (para preprint: 'O estudo foi aceito para publicação na revista …' ou 'O estudo está disponível no arXiv …')")
        elif saiba and fecho_rev[-1] != saiba[-1] - 1:
            rel.erro("'O estudo foi publicado…' deve vir imediatamente antes de 'Saiba mais:'")
    especiais = set(h2) | {p for pos in img.values() for p in pos} | set(fecho_rev) | set(saiba)
    paras = [(i, b) for i, b in enumerate(blocos) if i not in especiais]
    total = sum(n_palavras(b) for _, b in paras)
    rel.info(f"palavras: {total} | parágrafos: {len(paras)}")
    if not 700 <= total <= 850:
        rel.erro(f"a postagem deve ter de 700 a 850 palavras (tem {total})")
    if not 16 <= len(paras) <= 20:
        rel.erro(f"a postagem deve ter de 16 a 20 parágrafos (tem {len(paras)})")
    for n, (i, b) in enumerate(paras, 1):
        w, f = n_palavras(b), n_frases(b)
        if not 25 <= w <= 60:
            rel.erro(f"parágrafo {n} com {w} palavras (o intervalo é 25 a 60): {b[:45]!r}")
        if f > 3:
            rel.erro(f"parágrafo {n} com {f} frases (máximo 3): {b[:45]!r}")
    if paras:
        lide = paras[0][1]
        if n_frases(lide) != 1:
            rel.erro("o lide deve ter uma única frase")
        if not sem_artigo and "segundo um novo estudo" not in lide.lower():
            rel.erro("o lide deve conter 'segundo um novo estudo'")
        if n_frases(paras[-1][1]) != 1:
            rel.erro("o fecho (último parágrafo antes da linha da revista) deve ter uma única frase")
    if h2 and paras:
        antes = sum(n_palavras(b) for i, b in paras if i < h2[0])
        frac = antes / max(1, total)
        rel.info(f"intertítulo aos {frac:.0%} do texto")
        if not 0.45 <= frac <= 0.65:
            rel.erro(f"o intertítulo deve ficar mais ou menos aos 55% do texto (está aos {frac:.0%})")
    texto = "\n".join(b for _, b in paras)
    for rx in PROIBIDAS_POST:
        for m in re.finditer(rx, texto, flags=re.I):
            rel.erro(f"expressão proibida na postagem: «{m.group(0)}»")
    if EMOJI_RE.search("\n".join(blocos)):
        rel.erro("a postagem não pode ter emojis")
    cit = len(re.findall(r"escreveram os autores no artigo", texto, flags=re.I))
    # artigo de um único autor: "escreveu o autor no artigo", "escreveu a autora no artigo" ou "escreveu Sobrenome no artigo"
    cit += len(re.findall(r"[Ee]screveu (?:o autor|a autora|[A-ZÀ-Ý][\wÀ-ÿ’'.-]*(?: [A-ZÀ-Ý][\wÀ-ÿ’'.-]*){0,3}) no artigo", texto))
    if not sem_artigo and not 1 <= cit <= 2:
        rel.erro(f"a postagem deve ter uma ou duas citações atribuídas como 'escreveram os autores no artigo' (autor único: 'escreveu o autor no artigo' ou 'escreveu Sobrenome no artigo'; tem {cit})")
    if img[1] and paras and img[1][0] > paras[0][0]:
        rel.aviso("[IMAGEM 1] é a imagem de abertura — o usual é vir antes do primeiro parágrafo")
    return rel


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if len(args) != 2:
        sys.exit(__doc__)
    cmd, d = args
    todos = {
        "materia": lambda: v_materia(d, "--mergulho-literal" in flags, "--curta" in flags),
        "figuras": lambda: v_figuras(d),
        "fonte": lambda: v_fonte(d),
        "editorial": lambda: v_editorial(d),
        "kit": lambda: v_kit(d),
        "post": lambda: v_post(d, "--sem-artigo" in flags),
    }
    if cmd == "tudo":
        ordem = ["fonte", "figuras", "materia", "editorial", "kit", "post"]
    elif cmd in todos:
        ordem = [cmd]
    else:
        sys.exit(__doc__)
    ok = True
    for nome in ordem:
        ok = todos[nome]().imprime() and ok
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
