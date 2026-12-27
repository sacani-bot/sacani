"""Metadados, modo de abertura e conferência do caderno em português. Uso: python3 finaliza_caderno_portugues.py <pasta>"""
import json, re, sys, unicodedata
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, TextStringObject, DictionaryObject, BooleanObject

R = Path(__file__).resolve().parent.parent
D = json.loads((R / "fontes/texto_pt.json").read_text())
SAI = R / "pdf/apollo16_caderno_portugues.pdf"
SAI.parent.mkdir(exist_ok=True)
w = PdfWriter(clone_from=sys.argv[1] + "/bruto.pdf")
w.metadata = {
    "/Title": "Apollo 16: Expedição a Descartes. Relatório de Missão MR-11 (NASA, 1972), em português",
    "/Author": "NASA (texto original, 1972); tradução: Space Today",
    "/Subject": "Tradução para o português do folheto Mission Report MR-11, em domínio público, com notas da edição brasileira",
    "/Keywords": "Apollo 16, Descartes, Lua, NASA, 1972, John Young, Charles Duke, Ken Mattingly",
}
r = w._root_object
r[NameObject("/Lang")] = TextStringObject("pt-BR")
r[NameObject("/PageLayout")] = NameObject("/TwoPageRight")  # páginas duplas com capa
r[NameObject("/ViewerPreferences")] = DictionaryObject({NameObject("/DisplayDocTitle"): BooleanObject(True)})
for n, t in [(1, "Capa"), (2, "Duke na cratera Plum"), (3, "Os resultados da missão"), (5, "Descartes, problemas do voo e experimentos"), (6, "Fluxo de calor e estação científica"), (7, "Sismologia e observatório lunar"), (8, "Subsatélite, micróbios, potássio e tabela de eventos"), (9, "Notas da edição brasileira")]:
    w.add_outline_item(t, n - 1)
w.write(SAI)

# conferência: cada bloco, na sua página, sem contar espaços (o texto justificado e as colunas mudam as quebras)
p = PdfReader(SAI)
lim = lambda s: re.sub(r"[\s\u00ad\u2010-]+", "", unicodedata.normalize("NFKC", s))  # ignora espaços e hífens de fim de linha
falta = tot = 0
assert len(p.pages) == 9, len(p.pages)
for pg in D["paginas"]:
    t = lim(p.pages[pg["pagina"] - 1].extract_text())
    if pg["pagina"] == 6:  # a legenda fica entre as duas partes do parágrafo cortado, como no original
        leg = lim(next(b["texto"] for b in pg["blocos"] if b["tipo"] == "legenda"))
        assert t.count(leg) == 1
        t = t.replace(leg, "") + leg
    for b in pg["blocos"]:
        for s in [b["texto"], *b.get("cabecalho", []), *sum(b.get("linhas", []), [])]:
            if s:
                tot += 1
                if lim(s) not in t:
                    falta += 1
                    print("FALTA", b["id"], s[:60])
print("trechos conferidos:", tot, "faltando:", falta, "| páginas:", len(p.pages), "| tamanho:", p.pages[0].mediabox[2:], "|", round(SAI.stat().st_size / 1e6, 1), "MB")
