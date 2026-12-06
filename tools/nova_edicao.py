#!/usr/bin/env python3
"""nova_edicao — cria a pasta de uma edição nova da newsletter, sem nunca sobrescrever nada.

Uso:
  python3 tools/nova_edicao.py --data AAAA-MM-DD --pauta-url URL [--pauta-descricao TEXTO]
  python3 tools/nova_edicao.py --data AAAA-MM-DD --pauta-url URL --continuar

O que faz:
  cria edicoes/AAAA-MM-DD/ e grava ali edicao.json com os campos data, pauta_url e pauta_descricao.

O que NÃO faz:
  não apaga, não renomeia e não regrava nada. Se a pasta da edição já existir, o programa recusa e
  termina com código 3. Com --continuar ele aceita a pasta existente, mas só escreve o que estiver
  faltando: se edicao.json já existir com a mesma pauta, nada é gravado; se existir com outra pauta
  (ou outra data), ele recusa e termina com código 4.

Opções:
  --data AAAA-MM-DD      data da edição: o dia das notícias, não o dia em que se produz
  --pauta-url URL        o link colado pelo editor (o post do X com o resumo do dia)
  --pauta-descricao TXT  uma linha dizendo o que é o link; se faltar, é montada a partir da data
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
    ap = argparse.ArgumentParser(description="Cria a pasta de uma edição nova, sem sobrescrever nada.")
    ap.add_argument("--data", required=True, metavar="AAAA-MM-DD")
    ap.add_argument("--pauta-url", required=True, metavar="URL")
    ap.add_argument("--pauta-descricao", default="", metavar="TEXTO")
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
    url = args.pauta_url.strip()
    if not re.match(r"https?://\S+$", url):
        ap.error("--pauta-url deve ser um endereço http(s) sem espaços")
    if not os.path.isdir(args.raiz):
        ap.error(f"--raiz não é uma pasta: {args.raiz}")

    base = os.path.join(args.raiz, args.edicoes)
    pasta = os.path.join(base, args.data)
    arq = os.path.join(pasta, "edicao.json")
    dados = {
        "data": args.data,
        "pauta_url": url,
        "pauta_descricao": args.pauta_descricao.strip() or descricao_padrao(dia),
    }
    extenso = f"{dia.day} de {MESES_PT[dia.month - 1]} de {dia.year}"

    outras = []
    if os.path.isdir(base):
        outras = sorted(d for d in os.listdir(base) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) and d != args.data)

    if os.path.exists(pasta):
        if not os.path.isdir(pasta):
            print(f"RECUSADO: {pasta} existe e não é uma pasta.", file=sys.stderr)
            return 3
        feitas = materias_existentes(pasta)
        if not args.continuar:
            print(f"RECUSADO: a edição de {extenso} já existe em {pasta}.", file=sys.stderr)
            if feitas:
                print(f"  Ela tem {len(feitas)} pasta(s) de matéria: " + ", ".join(n for n, _ in feitas), file=sys.stderr)
            print("  Uma edição que já existe nunca é sobrescrita nem apagada. Pare e pergunte ao editor o que fazer.", file=sys.stderr)
            print("  Se ele pedir para completar o que falta, rode de novo com --continuar (que não regrava nada).", file=sys.stderr)
            return 3
        if os.path.exists(arq):
            try:
                with open(arq, encoding="utf-8") as fh:
                    atual = json.load(fh)
            except (OSError, ValueError) as e:
                print(f"RECUSADO: {arq} existe e não pôde ser lido ({e}). Nada foi alterado.", file=sys.stderr)
                return 4
            if atual.get("data", args.data) != args.data or atual.get("pauta_url") != url:
                print(f"RECUSADO: {arq} já existe com outra pauta.", file=sys.stderr)
                print(f"  gravado: data={atual.get('data')!r} pauta_url={atual.get('pauta_url')!r}", file=sys.stderr)
                print(f"  pedido:  data={args.data!r} pauta_url={url!r}", file=sys.stderr)
                print("  Nada foi alterado. Confira com o editor qual é o link certo.", file=sys.stderr)
                return 4
            print(f"edição de {extenso}: {arq} já existe com a mesma pauta; nada foi gravado.")
        else:
            with open(arq, "x", encoding="utf-8") as fh:
                fh.write(json.dumps(dados, ensure_ascii=False, indent=2) + "\n")
            print(f"edição de {extenso}: a pasta já existia; gravado {arq}")
        if feitas:
            print("matérias que já existem nesta edição (não mexa nas completas sem pedido do editor):")
            for nome, completa in feitas:
                print(f"  {nome}: {'completa' if completa else 'incompleta'}")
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
    print(f"edição de {extenso} criada: {pasta}")
    print(f"gravado {arq}")
    if outras:
        print("outras edições no repositório (somente leitura): " + ", ".join(outras))
        if outras[-1] > args.data:
            print(f"atenção: já existe uma edição mais recente ({outras[-1]}); a capa do site continuará sendo a dela.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
