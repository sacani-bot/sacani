#!/usr/bin/env python3
"""juntar — reúne matérias prontas numa edição especial nova, copiando-as, sem nunca mexer nas originais.

Uso:
  python3 tools/juntar.py --listar
  python3 tools/juntar.py --data AAAA-MM-DD --nome NOME [--titulo TEXTO] [--olho TEXTO] [--rotulo TEXTO]
                          MATERIA [MATERIA ...]

O que faz:
  --listar   imprime cada edição de edicoes/ (pasta, tipo e rótulo) e, abaixo dela, cada matéria pronta
             (a que tem as seis entregas): o caminho pasta/NN-slug, o título (editorial.json) e, se for o
             caso, as edições especiais em que ela já foi reunida. No fim, sugere a lista das matérias
             avulsas ainda não reunidas, em ordem.
  juntar     cria edicoes/AAAA-MM-DD-NOME/ (a edição especial) e copia para lá cada MATERIA, na ordem
             dada, renumerada 01-, 02-, ... e com o mesmo slug sem o prefixo antigo (se dois slugs
             coincidirem, o segundo ganha -2, o terceiro -3). Copia tudo da matéria, menos as páginas
             geradas index.html e kit.html (o montador as refaz) e caches como __pycache__; as datas dos
             arquivos são preservadas. Em cada cópia grava origem.json, que diz de onde ela veio:
               {"edicao": PASTA, "materia": NN-slug, "tipo": diaria|avulsa|especial, "data": AAAA-MM-DD}
             (se a matéria já tinha origem.json, porque veio de outra especial, a cópia mantém o
             original: vale a primeira publicação). Por fim grava o edicao.json da especial:
               {data, tipo: "especial", titulo_capa?, olho_capa?, rotulo?, origem: [{pasta, de}, ...]}

  MATERIA aceita três formas:
    edicoes/PASTA/NN-slug   uma matéria
    PASTA/NN-slug           a mesma coisa, sem o edicoes/ do começo
    PASTA                   todas as matérias prontas daquela edição, na ordem
  PASTA é AAAA-MM-DD (edição diária) ou AAAA-MM-DD-nome (matéria avulsa ou edição especial).

O que NÃO faz:
  não apaga, não renomeia e não regrava nada, e nunca escreve nas pastas de origem. Se a pasta de
  destino já existir, recusa e termina com código 3, como tools/nova_edicao.py. Matéria inexistente,
  incompleta (falta alguma das seis entregas), repetida (o mesmo caminho, ou a mesma primeira
  publicação segundo o origem.json) ou dentro da própria pasta de destino é recusada com código 5,
  antes de criar qualquer coisa. --data anterior à de alguma edição de origem é recusada com código 2.

Opções:
  --listar           só lista; não cria nada (não se combina com as outras opções)
  --data AAAA-MM-DD  data da edição especial: o dia em que o editor pediu a junção
  --nome NOME        nome da pasta depois da data, sem acento, em minúsculas e com hífens
                     (especial-marte); a pasta fica AAAA-MM-DD-NOME
  --titulo TEXTO     titulo_capa da especial (sem ele, a capa sai com texto genérico e um aviso)
  --olho TEXTO       olho_capa da especial (idem)
  --rotulo TEXTO     até 60 caracteres, para as listas de edições do site
  --raiz DIR         raiz do repositório (padrão: a pasta acima de tools/); serve para testes
  --edicoes NOME     nome da pasta das edições dentro da raiz (padrão: edicoes)

Depois de juntar: escreva titulo_capa e olho_capa em edicao.json se faltarem; rode tools/validar.py
em cada matéria, tools/qa/confere_edicao.py e tools/build_site.py --edicao AAAA-MM-DD-NOME.

Códigos de saída: 0 certo; 1 a cópia falhou no meio (a pasta de destino fica como está, incompleta;
as origens não mudam); 2 argumentos inválidos; 3 a pasta de destino já existe; 5 matéria de origem
inválida (nada foi criado).

Só usa a biblioteca padrão do Python.
"""
import argparse
import datetime
import json
import os
import re
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
MESES_PT = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
            "setembro", "outubro", "novembro", "dezembro"]
# nome de pasta de edição: AAAA-MM-DD (diária) ou AAAA-MM-DD-nome (matéria avulsa, edição especial)
PASTA_EDICAO = re.compile(r"^\d{4}-\d{2}-\d{2}(-[a-z0-9]+(-[a-z0-9]+)*)?$")
NOME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
ENTREGAS = ("materia.md", "editorial.json", "fonte.json", "figuras.json", "kit.json", "post-blog.md")
GERADAS = ("index.html", "kit.html")          # páginas da matéria refeitas pelo montador
CACHES = shutil.ignore_patterns("__pycache__", "*.pyc")
TIPOS = {"diaria": "diária", "avulsa": "avulsa", "especial": "especial", "universe-today": "Universe Today", "astronomy-daily": "Astronomy Daily"}


def extenso(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} de {MESES_PT[d.month - 1]} de {d.year}"


def simples(t):
    """Tira a marcação leve (*itálico*) de um título, como o montador faz."""
    return re.sub(r"\*([^*\n]+)\*", r"\1", str(t)).strip()


def ler_json(path):
    """Conteúdo de um JSON, ou None se faltar ou estiver ilegível."""
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def edicoes(base):
    """Pastas de edição em base, na ordem do nome (a ordem do site)."""
    if not os.path.isdir(base):
        return []
    return sorted(d for d in os.listdir(base) if PASTA_EDICAO.fullmatch(d) and os.path.isdir(os.path.join(base, d)))


def materias(pasta):
    """Lista (nome, entregas que faltam) das subpastas NN-slug da edição, em ordem."""
    achadas = []
    for nome in sorted(os.listdir(pasta)):
        sub = os.path.join(pasta, nome)
        if os.path.isdir(sub) and re.match(r"\d{2}-", nome):
            achadas.append((nome, [a for a in ENTREGAS if not os.path.isfile(os.path.join(sub, a))]))
    return achadas


def config(base, pasta):
    cfg = ler_json(os.path.join(base, pasta, "edicao.json"))
    return cfg if isinstance(cfg, dict) else None


def tipo_de(cfg):
    return (cfg or {}).get("tipo", "diaria")


def titulo_de(d):
    ed = ler_json(os.path.join(d, "editorial.json"))
    return simples(ed.get("titulo", "")) if isinstance(ed, dict) and ed.get("titulo") else "(sem título em editorial.json)"


def rotulo_de(base, pasta, cfg):
    """Rótulo da edição para a lista: o de edicao.json ou um feito a partir do tipo."""
    if cfg and str(cfg.get("rotulo") or "").strip():
        return simples(cfg["rotulo"])
    tipo = tipo_de(cfg)
    if tipo == "avulsa":
        prontas = [n for n, faltam in materias(os.path.join(base, pasta)) if not faltam]
        return titulo_de(os.path.join(base, pasta, prontas[0])) if prontas else "matéria avulsa"
    if tipo == "especial":
        return simples((cfg or {}).get("titulo_capa") or "") or "edição especial"
    try:
        return f"edição de {extenso(pasta[:10])}"
    except ValueError:
        return pasta


def reunidas(base, pastas):
    """Mapa "pasta/NN-slug" -> edições especiais em que a matéria já foi reunida (pela lista origem de
    cada especial e pelo origem.json das cópias, que aponta a primeira publicação)."""
    mapa = {}

    def marca(chave, especial):
        lista = mapa.setdefault(chave, [])
        if especial not in lista:
            lista.append(especial)

    for p in pastas:
        cfg = config(base, p)
        if tipo_de(cfg) != "especial":
            continue
        for item in cfg.get("origem") or []:
            if isinstance(item, dict) and item.get("de"):
                marca(str(item["de"]).strip("/"), p)
        for nome, _ in materias(os.path.join(base, p)):
            o = ler_json(os.path.join(base, p, nome, "origem.json"))
            if isinstance(o, dict) and o.get("edicao") and o.get("materia"):
                marca(f"{o['edicao']}/{o['materia']}", p)
    return mapa


def listar(base, nome_base):
    pastas = edicoes(base)
    if not pastas:
        print(f"nenhuma edição em {nome_base}/")
        return 0
    ja = reunidas(base, pastas)
    print(f"edições em {nome_base}/ (pasta · tipo · rótulo) e as matérias prontas de cada uma:")
    esperando = []
    for p in pastas:
        cfg = config(base, p)
        tipo = tipo_de(cfg)
        print()
        print(f"{p} · {TIPOS.get(tipo, 'tipo desconhecido: ' + str(tipo))} · {rotulo_de(base, p, cfg)}")
        todas = materias(os.path.join(base, p))
        prontas = [n for n, faltam in todas if not faltam]
        for n in prontas:
            chave = f"{p}/{n}"
            extra = ""
            if tipo == "especial":
                o = ler_json(os.path.join(base, p, n, "origem.json"))
                if isinstance(o, dict) and o.get("edicao"):
                    extra += f" · cópia de {o['edicao']}/{o.get('materia', '?')}"
            if ja.get(chave):
                extra += " · já reunida em " + ", ".join(ja[chave])
            print(f"  {chave} · {titulo_de(os.path.join(base, p, n))}{extra}")
        incompletas = [n for n, faltam in todas if faltam]
        if incompletas:
            print(f"  (incompleta(s), fora da junção: {', '.join(incompletas)})")
        if not prontas:
            print("  (nenhuma matéria pronta)")
        if tipo == "avulsa" and prontas and any(f"{p}/{n}" not in ja for n in prontas):
            esperando.append(p)
    print()
    if esperando:
        print("matérias avulsas ainda não reunidas, em ordem: " + " ".join(esperando))
        print('  para juntá-las: python3 tools/juntar.py --data AAAA-MM-DD --nome NOME --titulo "…" --olho "…" '
              '--rotulo "…" ' + " ".join(esperando))
    else:
        print("nenhuma matéria avulsa à espera de junção.")
    return 0


def resolve(arg, base, nome_base, destino):
    """(lista de (pasta, NN-slug), problemas) de um argumento MATERIA."""
    s = arg.strip()
    if os.path.isabs(s):
        rel = os.path.relpath(os.path.normpath(s), base)
    else:
        rel = os.path.normpath(s)
        prefixo = os.path.normpath(nome_base) + os.sep
        if rel.startswith(prefixo):
            rel = rel[len(prefixo):]
    partes = rel.split(os.sep)
    if rel in ("", ".") or partes[0] == ".." or len(partes) > 2:
        return [], [f"{arg}: use {nome_base}/PASTA/NN-slug, PASTA/NN-slug ou PASTA"]
    pasta = partes[0]
    if pasta == destino:
        return [], [f"{arg}: está dentro da pasta de destino ({destino})"]
    if not PASTA_EDICAO.fullmatch(pasta) or not os.path.isdir(os.path.join(base, pasta)):
        return [], [f"{arg}: a edição {pasta} não existe em {nome_base}/"]
    cfg = config(base, pasta)
    if cfg is None:
        return [], [f"{arg}: {pasta}/edicao.json ausente ou ilegível (não dá para saber o tipo da edição)"]
    if tipo_de(cfg) not in TIPOS:
        return [], [f"{arg}: {pasta}/edicao.json traz tipo desconhecido {tipo_de(cfg)!r}"]
    if len(partes) == 2:
        nome = partes[1]
        d = os.path.join(base, pasta, nome)
        if not re.match(r"\d{2}-", nome) or not os.path.isdir(d):
            return [], [f"{arg}: a matéria {pasta}/{nome} não existe"]
        faltam = [a for a in ENTREGAS if not os.path.isfile(os.path.join(d, a))]
        if faltam:
            return [], [f"{arg}: a matéria {pasta}/{nome} está incompleta (falta {', '.join(faltam)})"]
        escolhidas = [nome]
    else:
        todas = materias(os.path.join(base, pasta))
        escolhidas = [n for n, faltam in todas if not faltam]
        if not escolhidas:
            return [], [f"{arg}: a edição {pasta} não tem nenhuma matéria pronta"]
        fora = [n for n, faltam in todas if faltam]
        if fora:
            print(f"aviso: {pasta}: matéria(s) incompleta(s) deixada(s) de fora: {', '.join(fora)}", file=sys.stderr)
    problemas = []
    for n in escolhidas:
        arq = os.path.join(base, pasta, n, "origem.json")
        if os.path.exists(arq) and not isinstance(ler_json(arq), dict):
            problemas.append(f"{arg}: {pasta}/{n}/origem.json existe mas está ilegível")
    return [(pasta, n) for n in escolhidas], problemas


def main():
    ap = argparse.ArgumentParser(description="Reúne matérias prontas numa edição especial nova, copiando-as.")
    ap.add_argument("materias", nargs="*", metavar="MATERIA")
    ap.add_argument("--listar", action="store_true")
    ap.add_argument("--data", default=None, metavar="AAAA-MM-DD")
    ap.add_argument("--nome", default=None, metavar="NOME")
    ap.add_argument("--titulo", default=None, metavar="TEXTO")
    ap.add_argument("--olho", default=None, metavar="TEXTO")
    ap.add_argument("--rotulo", default=None, metavar="TEXTO")
    ap.add_argument("--raiz", default=os.path.dirname(AQUI), metavar="DIR")
    ap.add_argument("--edicoes", default="edicoes", metavar="NOME")
    args = ap.parse_args()

    if not os.path.isdir(args.raiz):
        ap.error(f"--raiz não é uma pasta: {args.raiz}")
    base = os.path.join(args.raiz, args.edicoes)

    if args.listar:
        usadas = [o for o, v in (("--data", args.data), ("--nome", args.nome), ("--titulo", args.titulo),
                                 ("--olho", args.olho), ("--rotulo", args.rotulo)) if v is not None]
        if usadas or args.materias:
            ap.error("--listar não se combina com " + (", ".join(usadas) if usadas else "matérias"))
        return listar(base, args.edicoes)

    if args.data is None or args.nome is None:
        ap.error("informe --data e --nome (ou use --listar)")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.data):
        ap.error("--data deve ter o formato AAAA-MM-DD")
    try:
        data_ext = extenso(args.data)
    except ValueError:
        ap.error(f"--data não é uma data válida: {args.data}")
    nome = args.nome.strip()
    if not NOME.fullmatch(nome):
        ap.error(f"--nome deve ter só minúsculas sem acento, dígitos e hífens, como especial-marte (recebido: {args.nome!r})")
    titulo = " ".join((args.titulo or "").split())
    olho = " ".join((args.olho or "").split())
    rotulo = " ".join((args.rotulo or "").split())
    if len(rotulo) > 60:
        ap.error(f"--rotulo tem {len(rotulo)} caracteres (o máximo é 60)")
    if not args.materias:
        ap.error("diga quais matérias juntar (edicoes/PASTA/NN-slug, PASTA/NN-slug ou PASTA); veja --listar")
    destino_nome = f"{args.data}-{nome}"
    destino = os.path.join(base, destino_nome)

    # 1. as origens: todas válidas, sem repetição, antes de criar qualquer coisa
    escolhidas, problemas, vistas = [], [], {}
    for arg in args.materias:
        achadas, erros = resolve(arg, base, args.edicoes, destino_nome)
        problemas += erros
        for par in achadas:
            # a identidade da matéria é a primeira publicação (origem.json de uma cópia), não o caminho
            o = ler_json(os.path.join(base, par[0], par[1], "origem.json"))
            chave = (o["edicao"], o["materia"]) if isinstance(o, dict) and o.get("edicao") and o.get("materia") else par
            if chave in vistas:
                antes = vistas[chave]
                if antes == par:
                    problemas.append(f"{arg}: matéria repetida ({par[0]}/{par[1]} já está na lista)")
                else:
                    problemas.append(f"{arg}: matéria repetida ({par[0]}/{par[1]} é a mesma matéria que {antes[0]}/{antes[1]}; "
                                     f"primeira publicação {chave[0]}/{chave[1]})")
                continue
            vistas[chave] = par
            escolhidas.append(par)
    if problemas:
        print("RECUSADO: há matéria de origem inválida. Nada foi criado.", file=sys.stderr)
        for p in problemas:
            print(f"  {p}", file=sys.stderr)
        print("  Veja as matérias prontas com: python3 tools/juntar.py --listar", file=sys.stderr)
        return 5
    if len(escolhidas) > 99:
        print(f"RECUSADO: {len(escolhidas)} matérias; uma edição tem no máximo 99. Nada foi criado.", file=sys.stderr)
        return 2
    # a especial é do mesmo dia ou posterior a cada edição de onde copia
    tardias = sorted({p for p, _ in escolhidas if p[:10] > args.data})
    if tardias:
        print(f"RECUSADO: --data {args.data} é anterior à edição de origem {', '.join(tardias)}; "
              "a data da especial é o dia da junção (hoje). Nada foi criado.", file=sys.stderr)
        return 2

    # 2. o destino: pasta nova, criada de forma exclusiva
    if os.path.exists(destino):
        print(f"RECUSADO: {destino} já existe.", file=sys.stderr)
        print("  Uma edição que já existe nunca é sobrescrita nem apagada. Escolha outro --nome ou pergunte ao editor.",
              file=sys.stderr)
        return 3
    try:
        os.mkdir(destino)
    except FileExistsError:
        print(f"RECUSADO: {destino} acabou de ser criada por outro processo. Nada foi alterado.", file=sys.stderr)
        return 3

    # 3. a cópia, renumerada, com origem.json
    usados, origem, copiadas = set(), [], []
    for i, (pasta, nome_mat) in enumerate(escolhidas, 1):
        slug = re.sub(r"^\d{2}-", "", nome_mat)
        cand, k = slug, 2
        while cand in usados:
            cand, k = f"{slug}-{k}", k + 1
        usados.add(cand)
        novo = f"{i:02d}-{cand}"
        src = os.path.join(base, pasta, nome_mat)
        dst = os.path.join(destino, novo)

        def ignorar(d, nomes, src=src):
            fora = set(CACHES(d, nomes))
            if os.path.normpath(d) == os.path.normpath(src):
                fora |= {n for n in nomes if n in GERADAS}
            return fora

        tipo_origem = tipo_de(config(base, pasta))
        try:
            shutil.copytree(src, dst, ignore=ignorar, copy_function=shutil.copy2)
            manteve = os.path.exists(os.path.join(src, "origem.json"))
            if not manteve:
                o = {"edicao": pasta, "materia": nome_mat, "tipo": tipo_origem, "data": pasta[:10]}
                with open(os.path.join(dst, "origem.json"), "x", encoding="utf-8") as fh:
                    fh.write(json.dumps(o, ensure_ascii=False, indent=2) + "\n")
        except OSError as e:
            print(f"ERRO: a cópia de {pasta}/{nome_mat} falhou ({e}).", file=sys.stderr)
            print(f"  {destino} ficou incompleta e sem edicao.json; as origens não mudaram.", file=sys.stderr)
            return 1
        origem.append({"pasta": novo, "de": f"{pasta}/{nome_mat}"})
        copiadas.append((novo, pasta, nome_mat, tipo_origem, manteve))

    # 4. edicao.json da especial, por último
    dados = {"data": args.data, "tipo": "especial"}
    if titulo:
        dados["titulo_capa"] = titulo
    if olho:
        dados["olho_capa"] = olho
    if rotulo:
        dados["rotulo"] = rotulo
    dados["origem"] = origem
    arq = os.path.join(destino, "edicao.json")
    try:
        with open(arq, "x", encoding="utf-8") as fh:
            fh.write(json.dumps(dados, ensure_ascii=False, indent=2) + "\n")
    except OSError as e:
        print(f"ERRO: não foi possível gravar {arq} ({e}); as matérias já foram copiadas.", file=sys.stderr)
        return 1

    print(f"edição especial de {data_ext} criada: {destino}")
    largura = max(len(c[0]) for c in copiadas)
    for novo, pasta, nome_mat, tipo_origem, manteve in copiadas:
        nota = " (origem.json mantido da cópia anterior)" if manteve else ""
        print(f"  {novo.ljust(largura)}  <- {pasta}/{nome_mat} ({TIPOS[tipo_origem]}){nota}")
    print(f"gravado {arq}")
    print("as páginas geradas das matérias (index.html e kit.html) não foram copiadas: o montador as refaz.")
    faltam = [k for k, v in (("titulo_capa", titulo), ("olho_capa", olho)) if not v]
    outras = [p for p in edicoes(base) if p != destino_nome]
    if outras and outras[-1] > destino_nome:
        print(f"atenção: já existe uma edição mais recente ({outras[-1]}); a capa do site continuará sendo a dela.")
    print("próximo passo: " + (f"escreva {' e '.join(faltam)} em edicao.json (faltam); " if faltam else "")
          + f"rode validar, confere_edicao e build_site --edicao {destino_nome}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
