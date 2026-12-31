"""Peças comuns das ferramentas do vídeo especial: configuração, partes do roteiro, contagem, estilo e tabelas do dossiê."""
import csv, difflib, json, re, sys, unicodedata
from datetime import datetime, timedelta
from pathlib import Path

MARCA = re.compile(r"^\[(IMAGEM|VÍDEO|ÁUDIO|FONTE|NOTA)\s*:\s*(.+)\]$")
DEIXA = re.compile(r"\[\s*(IMAGEM|V[ÍI]DEO|[ÁA]UDIO|FONTE|NOTA)\b", re.I)     # qualquer coisa que pareça deixa, para achar a que saiu do formato
PADRAO = {"apresentacao": "Roteiro do vídeo especial do Space Today. Texto original.", "ppm": 150, "espaco": 1.36,
          "relogio": None, "acontecimento": None, "enlaces": {}, "sem_enlace": [], "versoes": []}
# resto de um endereço: aceita parênteses em par e não leva a pontuação do fim
ENDERECO = r"(?:\([^\s()]*\)|[^\s()\[\]<>|\"”])*(?:\([^\s()]*\)|[^\s()\[\]<>|\"”.,;:])"
# códigos que viram link sozinhos; o especial.json acrescenta os do tema em "enlaces" ({0} é o código inteiro, {1} o primeiro grupo)
ENLACES = {r"\bPIA\d{5}\b": "https://images.nasa.gov/details/{0}", r"\bNHQ\d{12}\b": "https://images.nasa.gov/details/{0}",
           r"\bart\d{3}e\d{6}\b": "https://images.nasa.gov/details/{0}", r"\bGSFC_\d{8}_[\w-]+\b": "https://images.nasa.gov/details/{0}",
           r"\barXiv:(\d{4}\.\d{4,5})(?:v\d+)?\b": "https://arxiv.org/abs/{1}", r"\b10\.\d{4,9}/" + ENDERECO: "https://doi.org/{0}"}

# começo de palavra ou de expressão; \b no fim fecha a palavra
PROIBIDAS = ["além disso", "no entanto", "vale ressaltar", "vale destacar", "vale lembrar", "vale a pena lembrar", r"em suma\b", "em resumo", "por fim", "em conclusão",
             "fascinante", "incrível", "incríve", "incrivel", "surpreendente", "revolucionári", "impressionante", "intrigante", "inovador", "é importante notar", "é importante destacar",
             "é fundamental", "dessa forma", "desta forma", "desse modo", "deste modo", "sendo assim", "diante disso", "dito isso", "vamos mergulhar", r"mergulh\w+ (?:em|n[oa]s?) (?:\w+ ){0,2}(?:mundo|universo|histórias?|temas?|assunto|mistérios?|jornada|detalhes)\b", "desvend", "fronteira final", "dança cósmica",
             "palco cósmico", "nos dias de hoje", "no mundo atual", "ademais", "outrossim", "isso significa que", r"um marco\b", "divisor de águas", "sem precedentes", "épic",
             "literalmente", "absolutamente", "completamente", "totalmente", "por outro lado", "nada mais nada menos", "deixe o like", "inscreva"]
TIQUES = {"ninguém": r"\bningu[eé]m\b", "só que": r"\bs[óo] que\b", "faltava(m)": r"\bfaltavam?\b", "frase que começa com Era": r"(?:^|[.?!…]\s+)Era\b", "frase que começa com E": r"(?:^|[.?!…]\s+)E\b",
          "frase que começa com Mas": r"(?:^|[.?!…]\s+)Mas\b", "frase que começa com Aí": r"(?:^|[.?!…]\s+)A[íi]\b", "nunca": r"\bnunca\b", "pela(s) nossa(s) conta(s)": r"\bpelas? nossas? contas?\b"}
HORA_OU_DATA = re.compile(r"\b(horas?|manhã|tarde|noite|madrugada|meia-noite|meio-dia|(?:segunda|terça|quarta|quinta|sexta)-feira|sábado|domingo|janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)\b", re.I)

mil = lambda n: f"{n:,}".replace(",", ".")
pal = lambda t: len(re.findall(r"[^\W_]+(?:[-'’.,][^\W_]+)*", t))
mm = lambda n, ppm: "{}min{:02d}".format(*divmod(round(n / ppm * 60), 60))
fala = lambda p: [i for i in p["itens"] if not MARCA.match(i)]
frases = lambda t: [f for f in re.split(r"(?<=[.?!…])[\"”]?\s+", t) if f.strip()]
norm = lambda t: " ".join(re.findall(r"[a-z0-9]+", "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")))
total = lambda ps: sum(p["n"] for p in ps)


def hm(n, ppm):
    m = round(n / ppm)
    return f"{m // 60}h{m % 60:02d}" if m >= 60 else f"{m} minutos"


def carrega(pasta):
    """Lê <pasta>/especial.json, com os valores padrão."""
    S = Path(pasta).resolve(); arq = S / "especial.json"
    if not arq.exists(): sys.exit(f"ERRO: não achei {arq} (crie a pasta com novo.py)")
    c = {**PADRAO, **json.loads(arq.read_text(encoding="utf-8")), "S": S}
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", c.get("nome") or ""): sys.exit('ERRO: "nome" do especial.json: só minúsculas, números e hífen (vira nome de arquivo)')
    if not c.get("titulo"): sys.exit('ERRO: falta "titulo" no especial.json')
    return c


def le_partes(pasta):
    """Lê p00.md, p01.md…: a primeira linha é "## Título da parte"; o resto, fala e linhas entre colchetes."""
    out = []
    for f in sorted(Path(pasta).glob("p[0-9][0-9].md")):
        ls = [re.sub("[“”]", '"', l.strip()) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
        if not ls or not ls[0].startswith("## "): sys.exit(f"ERRO: {f.name}: a primeira linha tem de ser '## Título da parte'")
        p = {"id": f.stem, "nome": ls[0][3:].strip(), "itens": ls[1:]}; p["n"] = sum(pal(i) for i in fala(p)); out.append(p)
    if not out: sys.exit(f"ERRO: nenhuma parte pNN.md em {pasta}")
    return out


def confere_estilo(partes):
    """Devolve (erros de formato, avisos de estilo). O aviso é para olhar, não para obedecer sem ler."""
    erros, avisos = [], []
    for p in partes:
        onde = f"[{p['id']}] "
        if not any(i.startswith("[FONTE") for i in p["itens"]): avisos.append(onde + "parte sem nenhuma linha [FONTE: …]")
        for i in p["itens"]:
            if MARCA.match(i):
                if DEIXA.search(i, 1): erros.append(onde + "duas deixas na mesma linha: " + i[:80])
                continue
            if i.startswith(("[", "#", ">", "|", "- ", "* ", "<<<", "===")) or DEIXA.search(i): erros.append(onde + "linha fora do formato (deixa vai em linha própria): " + i[:80]); continue
            if "**" in i: erros.append(onde + "negrito não existe na fala; use *itálico*: " + i[:80])
            low = i.lower()
            avisos += [f"{onde}'{m[0]}': …{i[max(0, m.start() - 45):m.end() + 45]}…" for m in (re.search(r"\b" + x, low) for x in PROIBIDAS) if m]
            if re.search(r"[—–]", i): avisos.append(onde + "travessão: " + i[:70])
            if re.search(r"n[ãa]o (é|era|foi|são|eram) (só|apenas|somente|um|uma|o|a)\b[^.?!]{0,80}[,.;] (é|era|foi|são|eram) ", low): avisos.append(onde + "fórmula 'não é X, é Y': " + i[:110])
            if re.search(r"\b\d{1,3}(?:\.\d{3})+\b", i) and len(re.findall(r"\d[\d.,]*", i)) > 7: avisos.append(onde + "muitos números no parágrafo: " + i[:80])
            m = re.search(r"\b(de|do|da|que|e|a|o|em|no|na|um|uma|para|com|se|por) \1\b", low)
            if m: avisos.append(f"{onde}palavra repetida '{m[0]}': …{i[max(0, m.start() - 40):m.end() + 40]}…")
            avisos += [f"{onde}frase longa ({pal(f)} palavras): {f[:90]}" for f in frases(i) if pal(f) > 38]
            if not re.search(r"[.?!…:][\"')*]*$", i): avisos.append(onde + "parágrafo sem ponto no fim (linha quebrada ou corte pela metade): …" + i[-80:])
            if i.count('"') % 2: avisos.append(onde + "aspas sem par: " + i[:80])
    return erros, avisos


def tiques(partes):
    """Aberturas, fechos e contagem dos cacoetes: o retrato que o revisor de voz faria à mão."""
    out = ["ABERTURA E FECHO DE CADA PARTE"]; relogio = 0
    for p in partes:
        f = fala(p)
        if not f: continue
        ini, fim = frases(f[0])[0], frases(f[-1])[-1]; r = bool(HORA_OU_DATA.search(ini)); relogio += r
        out.append(f"  {p['id']} {'(hora/data) ' if r else ''}{ini[:88]}\n      … {fim[:92]}")
    t = "\n".join(x for p in partes for x in fala(p)); n = total(partes)
    out.append(f"{relogio} de {len(partes)} partes abrem com hora ou data" + (" (passa de um terço)" if relogio * 3 > len(partes) else ""))
    fechos = [frases(i)[-1] for p in partes for i in fala(p) if len(frases(i)) > 1]; curtos = sum(pal(f) <= 6 and '"' not in f for f in fechos)
    out.append(f"{curtos} de {len(fechos)} parágrafos fecham em frase de até seis palavras ({round(100 * curtos / max(1, len(fechos)))}%): nas cenas calmas, junte com a anterior")
    out.append("CACOETES (vezes; a cada mil palavras): " + "; ".join(f"{k} {c} ({c / n * 1000:.1f})" for k, r in TIQUES.items() for c in [len(re.findall(r, t, re.M | re.I))]))
    return "\n".join(out)


COLUNAS = {"audios.tsv": "parte tempo quem original legenda arquivo endereco minuto".split(), "falas.tsv": "parte fala quem original".split(), "imagens.tsv": "parte mostra codigo endereco credito dono fazer".split()}


def tsv(arq):
    """Lê uma tabela separada por tabulação, com cabeçalho; devolve lista de dicionários ([] se o arquivo não existe)."""
    if not Path(arq).exists(): return []
    with open(arq, encoding="utf-8-sig", newline="") as f: ls = [[c.strip() for c in l] for l in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE) if any(c.strip() for c in l)]
    nome = Path(arq).name; cab = ls[0] if ls else []; falta = [c for c in COLUNAS[nome] if c not in cab]
    if falta: sys.exit(f"ERRO: {nome}: faltam no cabeçalho as colunas {', '.join(falta)} (escreva como em formatos.md, sem acento)")
    ruim = [n for n, l in enumerate(ls[1:], 2) if len(l) not in (len(cab), 3 if nome == "falas.tsv" else 0) or (nome == "imagens.tsv" and not dict(zip(cab, l)).get("dono"))]
    if ruim: sys.exit(f"ERRO: {nome}: linhas com tabulação a mais ou a menos (a coluna vazia também leva a sua), ou sem dono: {', '.join(map(str, ruim))}")
    return [{c: (l[k] if k < len(l) else "") for k, c in enumerate(cab)} for l in ls[1:]]


cel = lambda t: re.sub(r"\s+", " ", t.replace("|", "/")).strip()
elo = lambda nome, url: f"[{cel(nome).replace('[', '(').replace(']', ')')}]({url.strip().replace(' ', '%20').replace('(', '%28').replace(')', '%29')})" if url else cel(nome)     # parêntese no endereço quebraria o link
parte_n = lambda ids: ", ".join(str(int(x[1:]) + 1) for x in re.findall(r"p\d\d", ids)) or "—"


def quando(cfg, t):
    """Tempo de missão HHH:MM:SS -> dia e hora local, quando o especial.json tem "relogio": {"zero": "AAAA-MM-DDTHH:MM:SS"} (hora local do instante zero)."""
    m = re.fullmatch(r"(-?)(\d+):(\d\d):(\d\d)", t)
    if not (m and cfg["relogio"]): return t
    s = (int(m[2]) * 3600 + int(m[3]) * 60 + int(m[4])) * (-1 if m[1] else 1); d = datetime.fromisoformat(cfg["relogio"]["zero"]) + timedelta(seconds=s)
    return f"{d.day}/{d.month}, {d.hour}h{d.minute:02d}"


def legendas_velhas(ls, partes):
    """Pedaços de legenda parecidos com uma fala da mesma parte, mas não iguais: a fala mudou numa correção e audios.tsv ficou para trás."""
    ditas, out = {}, []
    for p in partes: ditas[p["id"]] = [norm(x) for i in fala(p) for qs in [re.findall(r'"([^"]+)"', i)] for x in qs + [" ".join(qs)]]     # a última junta a fala partida por "disse Fulano"
    for l in ls:
        aqui = [x for p in re.findall(r"p\d\d", l["parte"]) for x in ditas.get(p, []) if len(x.split()) > 2]
        for trecho in re.split(r"\s+/\s+|\s*\[?(?:…|\.\.\.)\]?\s*", l["legenda"]):     # " / " separa quem fala
            n = norm(trecho)
            if len(n.split()) < 3 or not aqui: continue
            r = max(1 if f" {n} " in f" {x} " or f" {x} " in f" {n} " else difflib.SequenceMatcher(None, n.split(), x.split()).ratio() for x in aqui)
            if 0.5 <= r < 1: out.append(f"legenda de áudio diferente da fala do roteiro [{l['parte']}] (acerte em audios.tsv, ou a fala): {trecho}")
    return out


def tabela_audios(cfg, partes=()):
    ls = tsv(cfg["S"] / "apoio/audios.tsv"); chave = lambda l: ((-1 if l["tempo"][0] == "-" else 1) * int(re.sub(r"\D", "", l["tempo"])) if re.fullmatch(r"-?\d+:\d\d:\d\d", l["tempo"]) else -10**9, l["parte"])
    rot = (cfg["relogio"] or {}).get("rotulo", "Quando"); out = [f"| Parte | {rot} | Quem | O que se ouve | Arquivo e minuto |", "|---|---|---|---|---|"]
    for l in sorted(ls, key=chave):
        leg = f" *{cel(l['legenda'])}*" if l.get("legenda") else ""; arq = elo(l["arquivo"], l.get("endereco"))
        out.append(f"| {parte_n(l['parte'])} | {quando(cfg, l['tempo'])} | {cel(l['quem'])} | {cel(l['original'])}{leg} | {arq}{', ' + l['minuto'] if l.get('minuto') else ''} |")
    return "\n".join(out), legendas_velhas(ls, partes) + [f"áudio sem legenda em português: {l['arquivo']} {l['minuto']}" for l in ls if not l.get("legenda")] + [f"áudio sem minuto: {l['arquivo']}" for l in ls if not l.get("minuto")]


def imagens(cfg, partes):
    """Linhas de apoio/imagens.tsv. A parte que ninguém preencheu sai do roteiro: é a que cita o código numa linha [IMAGEM: …] ou [VÍDEO: …]."""
    ls = tsv(cfg["S"] / "apoio/imagens.tsv"); deixas = [(p["id"], "\n".join(i for i in p["itens"] if i.startswith(("[IMAGEM", "[VÍDEO")))) for p in partes]
    for l in ls:
        cods = [re.escape(l["codigo"])] if l["codigo"] and any(l["codigo"] in t for _, t in deixas) else [re.escape(c.strip()) for c in re.split(r"[;,()]|\s/\s", l["codigo"]) if len(c.strip()) > 4 and re.search(r"[\d_]|\.(?:jpe?g|png|tiff?|gif|mp4|mov|webm|svg)$", c.strip(), re.I)]     # "Wikimedia Commons" não é código
        if cods and not re.search(r"p\d\d", l["parte"]): l["parte"] = " ".join(p for p, t in deixas if re.search(r"(?<![\w-])(?:" + "|".join(cods) + r")(?![\w-])", t, re.I))
    return ls


def tabela_imagens(cfg, partes, terceiros):
    """Devolve (tabela, avisos): as livres, com link e crédito, ou as que têm dono, com o que fazer."""
    livre = lambda l: norm(l.get("dono", "")) in ("", "livre", "nasa", "dominio publico"); ls = [l for l in imagens(cfg, partes) if livre(l) != terceiros]; ls.sort(key=lambda l: l["parte"] or "z")
    sem = [l for l in ls if not re.search(r"p\d\d", l["parte"])]; av = [f"imagens.tsv: {len(sem)} {'com dono' if terceiros else 'livres'} sem parte: nenhuma linha [IMAGEM: …] cita o código (preencha a coluna, ou apague a linha que não vai ser usada)"] if sem else []
    if terceiros: av += [f"imagens.tsv: {l['mostra'][:60]} tem dono ({l['dono']}) e a coluna fazer está vazia" for l in ls if not l.get("fazer")]
    if terceiros: return "\n".join(["| Parte | O quê | De quem é | O que fazer |", "|---|---|---|---|"] + [f"| {parte_n(l['parte'])} | {cel(l['mostra'])} | {cel(l['dono'])} | {cel(l.get('fazer', ''))} |" for l in ls]), av
    nota = lambda l: "; ".join(x for x in (l.get("fazer", ""), "abra antes de usar" if l.get("conferida", "").lower() in ("não", "nao") else "") if x)
    return "\n".join(["| Parte | O que mostra | Arquivo | Crédito |", "|---|---|---|---|"] + [f"| {parte_n(l['parte'])} | {cel(l['mostra'])}{' (' + cel(nota(l)) + ')' if nota(l) else ''} | {elo(l['codigo'] or 'abrir', l.get('endereco'))} | {cel(l.get('credito', ''))} |" for l in ls]), av


def semelhanca(a, b):
    """0 a 1 entre duas falas já normalizadas; um pedaço de uma fala maior também conta, e conta mais na fala de que ele é parte maior."""
    if a and f" {a} " in f" {b} ": return 1.0 if a == b else 0.9 + 0.09 * len(a) / len(b)
    r = difflib.SequenceMatcher(None, a, b).ratio(); pa = set(a.split()); c = len(pa & set(b.split())) / max(1, len(pa))
    return r if r >= 0.7 else 0.4 if c >= 0.75 and len(pa) >= 3 else 0.0


def casa_em_ordem(qs, ls):
    """Casa as falas do roteiro (qs) com as linhas da tabela (ls), as duas na ordem em que aparecem; pedaços seguidos podem cair na mesma linha."""
    n, m = len(qs), len(ls); s = [[semelhanca(q, l) for l in ls] for q in qs]; B = [[0.0] * (m + 1) for _ in range(n + 1)]
    for j in range(n - 1, -1, -1):
        for i in range(m - 1, -1, -1): B[j][i] = max(B[j][i + 1], B[j + 1][i], (s[j][i] + 0.001 + B[j + 1][i + 1]) if s[j][i] else 0, (s[j][i] + B[j + 1][i]) if s[j][i] else 0)
    out, j, i = {}, 0, 0
    while j < n and i < m:
        if s[j][i] and B[j][i] == s[j][i] + 0.001 + B[j + 1][i + 1]: out[j] = i; j += 1; i += 1
        elif s[j][i] and B[j][i] == s[j][i] + B[j + 1][i]: out[j] = i; j += 1
        elif B[j][i] == B[j][i + 1]: i += 1
        else: j += 1
    return out


def cabe(xs, alvo):
    """As falas do roteiro (xs), juntas e na ordem, estão inteiras dentro da linha da tabela? Tudo normalizado."""
    i, alvo = 0, f" {alvo} "
    for x in xs:
        i = alvo.find(f" {x} ", i)
        if i < 0: return False
        i += len(x) + 1
    return True


def tabela_falas(cfg, partes):
    """Casa cada fala entre aspas do roteiro atual com o original de apoio/falas.tsv. Devolve (tabela, falas sem par, quantas falas há, pares duvidosos)."""
    ls = tsv(cfg["S"] / "apoio/falas.tsv"); ns = [norm(l["fala"]) for l in ls]; out, falta, quantas, duvida = [], [], 0, []
    for p in partes:
        qs = [x for i in fala(p) for x in re.findall(r'"([^"]+)"', i)]; quantas += len(qs); nq = [norm(x) for x in qs]
        daqui = [k for k, l in enumerate(ls) if l["parte"] == p["id"]]; casa = {j: daqui[i] for j, i in casa_em_ordem(nq, [ns[k] for k in daqui]).items()}; linhas = []
        for j, x in enumerate(qs):
            k = casa.get(j)
            if k is None:       # o capítulo mudou de lugar, ou a fala volta em outro capítulo
                r, k = max(((difflib.SequenceMatcher(None, nq[j], n).ratio(), i) for i, n in enumerate(ns)), default=(0, None))
                if r < 0.8: falta.append((p["id"], x)); continue
            if ls[k]["quem"] == "-":      # aspas que não são fala de ninguém (título, palavra destacada)
                if nq[j] != ns[k]: duvida.append((p["id"], x, ls[k]["fala"]))
                continue
            if linhas and linhas[-1][0] == k: linhas[-1][1].append(x)
            else: linhas.append((k, [x]))
        if linhas: out += ["", f"### Parte {int(p['id'][1:]) + 1}. {p['nome']}", "", "| Quem e quando | Original | No roteiro |", "|---|---|---|"]
        for k, xs in linhas:
            if not cabe([norm(x) for x in xs], ns[k]): duvida.append((p["id"], " … ".join(xs), ls[k]["fala"]))
            t = xs[0]
            for y in xs[1:]: t += (" " if t[-1] in ".!?…,;:" else " … ") + y
            out.append(f"| {cel(ls[k]['quem'])} | {cel(ls[k]['original']) or '—'} | {cel(t)} |")
    return "\n".join(out).strip(), falta, quantas, duvida


PEDE = re.compile(r"\bconfirm(?:ar|e)\b|\b(?:falta|sem) confirmação\b|\b(?:re)?conf(?:erir|ira)\b|\bche(?:car|que)\b|\bverifi(?:car|que)\b|\bnão (?:foi |foram |está |estão )?(?:confirm|confer|checa|verific|medi)\w*", re.I)
BUSCA = re.compile(r"\b(?:resultados?|resumos?|trechos?) d[ae] busca\b|\bve(?:io|m) d[ae] busca\b|\bWebSearch\b|\b(?:só|apenas|lid[oa]s?|vist[oa]s?|achad[oa]s?)(?: só| apenas)? (?:em|na|pela|por) busca\b", re.I)


def tabela_confirmar(partes):
    """O que pede conferência antes da gravação (nas notas) ou só foi visto em resultado de busca (notas e fontes), com o começo do trecho falado a que se refere."""
    out = []
    for p in partes:
        trecho = ""
        for i in p["itens"]:
            m = MARCA.match(i)
            if not m: ws = i.split(); trecho = " ".join(ws[:9]).rstrip(".,;:") + "…" if len(ws) > 9 else i
            elif m[1] == "NOTA" and (PEDE.search(m[2]) or BUSCA.search(m[2])): out.append(f"| {int(p['id'][1:]) + 1} | {cel(trecho)} | {cel(m[2])} |")
            else: out += [f"| {int(p['id'][1:]) + 1} | {cel(trecho)} | {cel(s)} |" for s in re.split(r"(?<=[.;]) ", m[2]) if BUSCA.search(s)]
    return "\n".join(["| Parte | Trecho que começa em | O que confirmar |", "|---|---|---|"] + out) if out else "Nenhuma nota do roteiro pede confirmação."


def tabela_versao(cfg, inteiro, v, curtas):
    ppm = cfg["ppm"]; out = ["| Parte na versão completa | Título | Começa em | Dura |", "|---|---|---|---|"]; ac = 0
    for p in curtas: out.append(f"| {int(p['id'][1:]) + 1} | {p['nome']} | {mm(ac, ppm)} | {mm(p['n'], ppm)} |"); ac += p["n"]
    ids = {p["id"] for p in curtas}; fora = [p for p in inteiro if p["id"] not in ids]
    if fora: out += ["", "**O que ficou de fora, inteiro:** " + "; ".join(f"{int(p['id'][1:]) + 1}, {p['nome']}" for p in fora) + "."]
    return "\n".join(out)


def tabela_devolve(cfg, inteiro, v, curtas):
    """Capítulos que voltam para fazer uma versão intermediária: v["devolve"] = {"p08": "o que ajustar", …}"""
    ppm = cfg["ppm"]; d = v.get("devolve") or {}; ps = [p for p in inteiro if p["id"] in d]; soma = total(ps); t = total(curtas)
    mau = sorted(set(d) - ({p["id"] for p in inteiro} - {p["id"] for p in curtas}))
    if mau: raise ValueError(f"\"devolve\" da versão {v['id']}: {', '.join(mau)} não existe ou não saiu da versão curta")
    if not ps: return ""
    out = [f"### Para chegar a cerca de {hm(t + soma, ppm)}", "", f"Devolva à versão {v.get('rotulo', v['id'])} {'este capítulo' if len(ps) == 1 else f'estes {len(ps)} capítulos'}, por inteiro, como no roteiro completo. São mais {round(soma / ppm)} minutos: o vídeo fica com cerca de {hm(t + soma, ppm)}.", "", "| Capítulo | Quanto soma | O que ajustar |", "|---|---|---|"]
    return "\n".join(out + [f"| {int(p['id'][1:]) + 1}, {p['nome']} | {mm(p['n'], ppm)} | {cel(d[p['id']])} |" for p in ps])
