#!/usr/bin/env python3
"""nova_edicao — cria a pasta de uma edição nova da newsletter (diária ou matéria avulsa), sem nunca
sobrescrever nada.

Uso:
  edição diária (a pauta é o resumo do @astrobiology no X):
    python3 tools/nova_edicao.py --data AAAA-MM-DD --pauta-url URL [--pauta-descricao TEXTO]
    python3 tools/nova_edicao.py --data AAAA-MM-DD --pauta-url URL --continuar
  matéria avulsa (a pauta é uma fonte primária enviada pelo editor: artigo, PDF, link ou texto):
    python3 tools/nova_edicao.py --tipo avulsa --data AAAA-MM-DD --nome NOME --fonte TEXTO
                                 [--fonte-url URL] [--rotulo TEXTO]
    python3 tools/nova_edicao.py --tipo avulsa --data AAAA-MM-DD --nome NOME --fonte TEXTO
                                 [--fonte-url URL] --continuar

O que faz:
  diária: cria edicoes/AAAA-MM-DD/ e grava ali edicao.json com os campos data, pauta_url e
  pauta_descricao.
  matéria avulsa: cria edicoes/AAAA-MM-DD-NOME/ e grava ali edicao.json com os campos data, tipo
  ("avulsa"), fonte_editor, fonte_editor_url e, se dado, rotulo. A matéria vai numa pasta só,
  01-<assunto>/, dentro dela.

O que NÃO faz:
  não apaga, não renomeia e não regrava nada. Se a pasta da edição já existir, o programa recusa e
  termina com código 3. Com --continuar ele aceita a pasta existente, mas só escreve o que estiver
  faltando: se edicao.json já existir com a mesma pauta, nada é gravado; se existir com outra pauta
  (ou outra data), ele recusa e termina com código 4. Na matéria avulsa, "a mesma pauta" quer dizer
  o mesmo tipo, a mesma fonte_editor e a mesma fonte_editor_url.

Opções:
  --data AAAA-MM-DD      diária: o dia das notícias, não o dia em que se produz;
                         matéria avulsa: o dia em que o editor mandou a fonte
  --tipo TIPO            diaria (padrão), avulsa ou universe-today (lote da fila do Universe Today, tools/pauta_ut.py:
                         a pasta é AAAA-MM-DD-universe-today, ou -universe-today-2, -3… com --nome; só --data e --rotulo)
                         ou astronomy-daily (episódio do podcast Astronomy Daily: a pasta é AAAA-MM-DD-astronomy-daily,
                         com a data do episódio; --pauta-url é o link do episódio; --rotulo opcional)
  --pauta-url URL        diária: o link colado pelo editor (o post do X com o resumo do dia);
                         obrigatório na diária, não se usa na matéria avulsa
  --pauta-descricao TXT  diária: uma linha dizendo o que é o link; se faltar, é montada a partir da data
  --nome NOME            matéria avulsa: o nome da pasta depois da data, de duas a quatro palavras sem
                         acento, em minúsculas e com hífens (gelo-de-europa); obrigatório na avulsa,
                         proibido na diária
  --fonte TEXTO          matéria avulsa: frase curta e publicável que diz o que o editor enviou (vira
                         fonte_editor); obrigatório na avulsa
  --fonte-url URL        matéria avulsa: o link enviado pelo editor, se houver (http ou https)
  --rotulo TEXTO         matéria avulsa: até 60 caracteres, para as listas de edições do site; sem ele,
                         vale o título da matéria
  --continuar            aceita a pasta já existente, sem sobrescrever nada
  --raiz DIR             raiz do repositório (padrão: a pasta acima de tools/); serve para testes
  --edicoes NOME         nome da pasta das edições dentro da raiz (padrão: edicoes)

Códigos de saída: 0 certo; 2 argumentos inválidos; 3 a edição já existe; 4 a edição existe com
outra pauta (só com --continuar).

Só usa a biblioteca padrão do Python.
"""
import argparse
import datetime
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
MESES_EN = ["January", "February", "March", "April", "May", "June", "July", "August",
            "September", "October", "November", "December"]
MESES_PT = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
            "setembro", "outubro", "novembro", "dezembro"]
# nome de pasta de edição: AAAA-MM-DD (diária) ou AAAA-MM-DD-nome (matéria avulsa, edição especial)
PASTA_EDICAO = re.compile(r"^\d{4}-\d{2}-\d{2}(-[a-z0-9]+(-[a-z0-9]+)*)?$")
NOME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def descricao_padrao(d):
    return f"Resumo diário do @astrobiology no X: Today ({d.day} {MESES_EN[d.month - 1]} {d.year}) on Astrobiology.com"


def materias_existentes(pasta):
    """Lista (nome, completa?) das subpastas NN-slug que já existem na edição."""
    achadas = []
    for nome in sorted(os.listdir(pasta)):
        sub = os.path.join(pasta, nome)
        if os.path.isdir(sub) and re.match(r"\d\d-", nome):
            completa = all(os.path.isfile(os.path.join(sub, f)) for f in
                           ("materia.md", "editorial.json", "fonte.json", "figuras.json", "kit.json", "post-blog.md"))
            achadas.append((nome, completa))
    return achadas


def main():
    ap = argparse.ArgumentParser(description="Cria a pasta de uma edição nova (diária ou matéria avulsa), sem sobrescrever nada.")
    ap.add_argument("--data", required=True, metavar="AAAA-MM-DD")
    ap.add_argument("--tipo", choices=("diaria", "avulsa", "universe-today", "astronomy-daily"), default="diaria")
    ap.add_argument("--pauta-url", default=None, metavar="URL")
    ap.add_argument("--pauta-descricao", default="", metavar="TEXTO")
    ap.add_argument("--nome", default=None, metavar="NOME")
    ap.add_argument("--fonte", default=None, metavar="TEXTO")
    ap.add_argument("--fonte-url", default=None, metavar="URL")
    ap.add_argument("--rotulo", default=None, metavar="TEXTO")
    ap.add_argument("--continuar", action="store_true")
    ap.add_argument("--raiz", default=os.path.dirname(AQUI), metavar="DIR")
    ap.add_argument("--edicoes", default="edicoes", metavar="NOME")
    args = ap.parse_args()

    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.data):
        ap.error("--data deve ter o formato AAAA-MM-DD")
    try:
        dia = datetime.date.fromisoformat(args.data)
    except ValueError:
        ap.error(f"--data não é uma data válida: {args.data}")
    avulsa = args.tipo == "avulsa"
    ad = args.tipo == "astronomy-daily"
    ut = args.tipo == "universe-today" or ad
    if ad:
        url = (args.pauta_url or "").strip()
        if not re.match(r"https://www\.astronomydaily\.io/episodes/\S+$", url):
            ap.error("--pauta-url é obrigatório: o link do episódio (https://www.astronomydaily.io/episodes/…)")
        nome = args.nome or "astronomy-daily"
        if not re.fullmatch(r"astronomy-daily(-[2-9])?", nome):
            ap.error("--nome da edição astronomy-daily é astronomy-daily, astronomy-daily-2…")
        rotulo = " ".join((args.rotulo or "").split())
        if len(rotulo) > 60:
            ap.error(f"--rotulo tem {len(rotulo)} caracteres (o máximo é 60)")
        nome_pasta = f"{args.data}-{nome}"
    elif ut:
        if any(v is not None for v in (args.pauta_url, args.fonte, args.fonte_url)) or args.pauta_descricao:
            ap.error("na edição universe-today a pauta é a fila do site: use só --data, --rotulo e, no segundo lote do dia, --nome")
        nome = args.nome or "universe-today"
        if not re.fullmatch(r"universe-today(-[2-9]|-[1-9]\d+)?", nome):
            ap.error("--nome da edição universe-today é universe-today, universe-today-2, universe-today-3…")
        rotulo = " ".join((args.rotulo or "").split())
        if len(rotulo) > 60:
            ap.error(f"--rotulo tem {len(rotulo)} caracteres (o máximo é 60)")
        nome_pasta, url = f"{args.data}-{nome}", "https://www.universetoday.com/"
    elif avulsa:
        if args.pauta_url is not None or args.pauta_descricao:
            ap.error("--pauta-url e --pauta-descricao são da edição diária; na matéria avulsa a pauta é a fonte "
                     "enviada pelo editor (--fonte e --fonte-url)")
        if args.nome is None:
            ap.error("--nome é obrigatório na matéria avulsa (duas a quatro palavras sem acento, em minúsculas e com hífens)")
        nome = args.nome.strip()
        if not NOME.fullmatch(nome):
            ap.error(f"--nome deve ter só minúsculas sem acento, dígitos e hífens, como gelo-de-europa (recebido: {args.nome!r})")
        fonte = " ".join((args.fonte or "").split())
        if not fonte:
            ap.error("--fonte é obrigatório na matéria avulsa: uma frase curta que diz o que o editor enviou")
        fonte_url = (args.fonte_url or "").strip()
        if fonte_url and not re.match(r"https?://\S+$", fonte_url):
            ap.error("--fonte-url deve ser um endereço http(s) sem espaços")
        rotulo = " ".join((args.rotulo or "").split())
        if len(rotulo) > 60:
            ap.error(f"--rotulo tem {len(rotulo)} caracteres (o máximo é 60)")
        nome_pasta = f"{args.data}-{nome}"
    else:
        so_avulsa = [o for o, v in (("--nome", args.nome), ("--fonte", args.fonte), ("--fonte-url", args.fonte_url),
                                    ("--rotulo", args.rotulo)) if v is not None]
        if so_avulsa:
            ap.error(f"{', '.join(so_avulsa)}: só na matéria avulsa (--tipo avulsa)")
        if args.pauta_url is None:
            ap.error("--pauta-url é obrigatório na edição diária (o link do post do X com o resumo do dia)")
        url = args.pauta_url.strip()
        if not re.match(r"https?://\S+$", url):
            ap.error("--pauta-url deve ser um endereço http(s) sem espaços")
        nome_pasta = args.data
    if not os.path.isdir(args.raiz):
        ap.error(f"--raiz não é uma pasta: {args.raiz}")

    base = os.path.join(args.raiz, args.edicoes)
    pasta = os.path.join(base, nome_pasta)
    arq = os.path.join(pasta, "edicao.json")
    extenso = f"{dia.day} de {MESES_PT[dia.month - 1]} de {dia.year}"
    if avulsa:
        dados = {"data": args.data, "tipo": "avulsa", "fonte_editor": fonte, "fonte_editor_url": fonte_url}
        if rotulo:
            dados["rotulo"] = rotulo
        desc = f"matéria avulsa de {extenso} ({nome_pasta})"
    elif ut:
        dados = {"data": args.data, "tipo": args.tipo, "pauta_url": url}
        if rotulo:
            dados["rotulo"] = rotulo
        desc = f"edição {'Astronomy Daily' if ad else 'Universe Today'} de {extenso} ({nome_pasta})"
    else:
        dados = {
            "data": args.data,
            "pauta_url": url,
            "pauta_descricao": args.pauta_descricao.strip() or descricao_padrao(dia),
        }
        desc = f"edição de {extenso}"

    outras = []
    if os.path.isdir(base):
        outras = sorted(d for d in os.listdir(base) if PASTA_EDICAO.fullmatch(d) and d != nome_pasta)

    if os.path.exists(pasta):
        if not os.path.isdir(pasta):
            print(f"RECUSADO: {pasta} existe e não é uma pasta.", file=sys.stderr)
            return 3
        feitas = materias_existentes(pasta)
        if not args.continuar:
            print(f"RECUSADO: a {desc} já existe em {pasta}.", file=sys.stderr)
            if feitas:
                print(f"  Ela tem {len(feitas)} pasta(s) de matéria: " + ", ".join(n for n, _ in feitas), file=sys.stderr)
            if avulsa:
                print("  Uma matéria avulsa que já existe nunca é sobrescrita nem apagada. Se a fonte é outra, escolha outro "
                      "--nome; se é a mesma, pare e pergunte ao editor o que fazer.", file=sys.stderr)
            else:
                print("  Uma edição que já existe nunca é sobrescrita nem apagada. Pare e pergunte ao editor o que fazer.", file=sys.stderr)
            print("  Se ele pedir para completar o que falta, rode de novo com --continuar (que não regrava nada).", file=sys.stderr)
            return 3
        if os.path.exists(arq):
            try:
                with open(arq, encoding="utf-8") as fh:
                    atual = json.load(fh)
                if not isinstance(atual, dict):
                    raise ValueError("o conteúdo não é um objeto JSON")
            except (OSError, ValueError) as e:
                print(f"RECUSADO: {arq} existe e não pôde ser lido ({e}). Nada foi alterado.", file=sys.stderr)
                return 4
            if avulsa:
                if (atual.get("data", args.data) != args.data or atual.get("tipo") != "avulsa"
                        or atual.get("fonte_editor") != fonte or (atual.get("fonte_editor_url") or "") != fonte_url):
                    print(f"RECUSADO: {arq} já existe com outra fonte.", file=sys.stderr)
                    print(f"  gravado: data={atual.get('data')!r} tipo={atual.get('tipo')!r} "
                          f"fonte_editor={atual.get('fonte_editor')!r} fonte_editor_url={atual.get('fonte_editor_url')!r}", file=sys.stderr)
                    print(f"  pedido:  data={args.data!r} tipo='avulsa' fonte_editor={fonte!r} fonte_editor_url={fonte_url!r}", file=sys.stderr)
                    print("  Nada foi alterado. Confira com o editor qual é a fonte certa (ou escolha outro --nome).", file=sys.stderr)
                    return 4
                print(f"{desc}: {arq} já existe com a mesma fonte; nada foi gravado.")
                if rotulo and atual.get("rotulo", "") != rotulo:
                    print(f"atenção: o rótulo gravado ({atual.get('rotulo', '')!r}) difere do pedido ({rotulo!r}); nada foi alterado.")
            else:
                if (atual.get("data", args.data) != args.data or atual.get("pauta_url") != url
                        or atual.get("tipo", "diaria") != args.tipo):
                    print(f"RECUSADO: {arq} já existe com outra pauta.", file=sys.stderr)
                    print(f"  gravado: data={atual.get('data')!r} pauta_url={atual.get('pauta_url')!r}", file=sys.stderr)
                    print(f"  pedido:  data={args.data!r} pauta_url={url!r}", file=sys.stderr)
                    print("  Nada foi alterado. Confira com o editor qual é o link certo.", file=sys.stderr)
                    return 4
                print(f"{desc}: {arq} já existe com a mesma pauta; nada foi gravado.")
        else:
            with open(arq, "x", encoding="utf-8") as fh:
                fh.write(json.dumps(dados, ensure_ascii=False, indent=2) + "\n")
            print(f"{desc}: a pasta já existia; gravado {arq}")
        if feitas:
            print("matérias que já existem nesta edição (não mexa nas completas sem pedido do editor):")
            for nome_sub, completa in feitas:
                print(f"  {nome_sub}: {'completa' if completa else 'incompleta'}")
        else:
            print("nenhuma pasta de matéria nesta edição ainda.")
        return 0

    os.makedirs(base, exist_ok=True)
    try:
        os.mkdir(pasta)
    except FileExistsError:
        print(f"RECUSADO: {pasta} acabou de ser criada por outro processo. Nada foi alterado.", file=sys.stderr)
        return 3
    with open(arq, "x", encoding="utf-8") as fh:
        fh.write(json.dumps(dados, ensure_ascii=False, indent=2) + "\n")
    print(f"{desc} criada: {pasta}")
    print(f"gravado {arq}")
    if avulsa:
        print("a matéria vai numa pasta só, 01-<assunto>/, dentro dela (com \"origem_pauta\": \"editor\" no fonte.json).")
    if outras:
        print("outras edições no repositório (somente leitura): " + ", ".join(outras))
        if outras[-1] > nome_pasta:
            print(f"atenção: já existe uma edição mais recente ({outras[-1]}); a capa do site continuará sendo a dela.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
