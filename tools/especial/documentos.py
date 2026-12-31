"""Word e PDF do vídeo especial: roteiro (leitura e edição) e dossiê de apoio."""
import os, re, subprocess, sys, tempfile
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from comum import ENDERECO, ENLACES, MARCA, hm, mil, mm, total

AZUL, LARANJA, CINZA, CLARO, LINK = "14304F", "B4551D", "555555", "8A8A8A", "1F6F8B"
CORES = {"IMAGEM": LINK, "VÍDEO": LINK, "ÁUDIO": "7A3E9D", "FONTE": "6B6B6B", "NOTA": "A33B2E"}
cor = RGBColor.from_string


def base(margens, corpo, depois, linha, estilos):
    """Documento A4 em Calibri. margens = (lados, topo, pé) em cm; estilos = [(nome, tamanho, cor, antes, depois)]."""
    d = Document(); s = d.sections[0]
    for l in d.styles.element.iter(qn("w:lang")): l.set(qn("w:val"), "pt-BR")     # senão o Word sublinha o texto todo como erro de inglês
    s.page_width, s.page_height = Cm(21), Cm(29.7); s.left_margin = s.right_margin = Cm(margens[0]); s.top_margin = Cm(margens[1]); s.bottom_margin = Cm(margens[2])
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri"); st.font.size = Pt(corpo)
    st.paragraph_format.space_after = Pt(depois); st.paragraph_format.line_spacing = linha
    for nome, tam, c, antes, dep in estilos:
        h = d.styles[nome]; h.font.name = "Calibri"; h.font.size = Pt(tam); h.font.bold = True; h.font.color.rgb = cor(c)
        rf = h.element.get_or_add_rPr().get_or_add_rFonts()
        for at in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"): rf.set(qn(at), "Calibri")
        for at in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            if rf.get(qn(at)) is not None: del rf.attrib[qn(at)]
        if antes is not None: h.paragraph_format.space_before = Pt(antes); h.paragraph_format.space_after = Pt(dep); h.paragraph_format.keep_with_next = True
    return d


def capa(d, titulo):
    t = d.add_paragraph(titulo, style="Title"); t.paragraph_format.space_after = Pt(4)
    pb = t._p.get_or_add_pPr().find(qn("w:pBdr"))
    if pb is not None: t._p.pPr.remove(pb)


def fecha(d, titulo, saida):
    """Rodapé com número de página, propriedades limpas e gravação."""
    f = d.sections[0].footer.paragraphs[0]; f.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = f.add_run(f"Space Today  |  {titulo}  |  "); r2 = f.add_run()
    for x in (r, r2): x.font.size = Pt(8.5); x.font.color.rgb = cor(CLARO)
    for tp in ("begin", "instr", "end"):
        if tp == "instr": e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = "PAGE"
        else: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), tp)
        r2._r.append(e)
    p = d.core_properties; p.title = titulo; p.author = "Space Today"; p.language = "pt-BR"; p.comments = ""
    d.save(saida)


def enlace(par, texto, url, tam, c):
    rid = par.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), rid); r = par.add_run(texto); r.underline = True; r.font.color.rgb = cor(c)
    if tam: r.font.size = Pt(tam)
    h.append(r._r); par._p.append(h)


def pdfs(docxs):
    """Converte todos de uma vez no LibreOffice e devolve {arquivo: páginas}."""
    with tempfile.TemporaryDirectory() as perfil:
        subprocess.run(["soffice", f"-env:UserInstallation=file://{perfil}", "--headless", "--convert-to", "pdf", "--outdir", os.path.dirname(os.path.abspath(docxs[0])), *docxs], check=True, capture_output=True)
    return {x: int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", x[:-5] + ".pdf"], capture_output=True, text=True).stdout)[1]) for x in docxs}


# ---------- roteiro ----------
def com_enlaces(cfg, par, texto, tam, c):
    """Escreve a deixa e torna clicável todo endereço e todo código de arquivo conhecido."""
    regras = [(re.compile(r"https?://" + ENDERECO), "{0}")] + [(re.compile(k), v) for k, v in {**cfg["enlaces"], **ENLACES}.items()]
    achados = []
    for ordem, (rx, alvo) in enumerate(regras):
        for m in rx.finditer(texto):
            if m[0] not in cfg["sem_enlace"]: achados.append((m.start(), ordem, m.end(), alvo.format(m[0], *m.groups())))
    fim = 0
    def corre(t):
        if t: r = par.add_run(t); r.font.size = Pt(tam); r.font.color.rgb = cor(c)
    for ini, _, ate, url in sorted(achados):
        if ini < fim: continue
        corre(texto[fim:ini]); enlace(par, texto[ini:ate], url, tam, c); fim = ate
    corre(texto[fim:])


def doc_roteiro(cfg, partes, saida, edicao=False, apresentacao=None, espaco=None):
    ppm = cfg["ppm"]; n = total(partes)
    d = base((2.4, 2, 1.9), 12 if edicao else 14, 8 if edicao else 11, 1.18 if edicao else (espaco or cfg["espaco"]), [("Title", 26, AZUL, None, None), ("Heading 1", 16 if edicao else 18, LARANJA, 22, 8)])
    capa(d, cfg["titulo"])
    def pequeno(txt, c=CINZA, tam=10.5, depois=3):
        p = d.add_paragraph(); r = p.add_run(txt); r.font.size = Pt(tam); r.font.color.rgb = cor(c); p.paragraph_format.space_after = Pt(depois); p.paragraph_format.line_spacing = 1.1; return p
    pequeno(f"{'Versão de edição, com imagens, áudios e fontes' if edicao else 'Versão de leitura'}. {mil(n)} palavras de fala, cerca de {n / ppm:.0f} minutos.", AZUL)
    pequeno(apresentacao or cfg["apresentacao"] + ("" if edicao else " As fontes de cada trecho estão na versão de edição."))
    if edicao:
        pequeno("Mapa das partes", LARANJA, depois=2).runs[0].bold = True
        tb = d.add_table(rows=0, cols=3); tb.autofit = False; ac = 0; larg = (9.6, 3.8, 2.8)
        for col, w in zip(tb.columns, larg): col.width = Cm(w)
        for k, p in enumerate(partes, 1):
            for cel, tx, w in zip(tb.add_row().cells, (f"{k}. {p['nome']}".replace("*", ""), f"começa em {mm(ac, ppm)}", f"dura {mm(p['n'], ppm)}"), larg):
                cel.width = Cm(w); cp = cel.paragraphs[0]; cp.paragraph_format.space_after = Pt(1); cp.paragraph_format.line_spacing = 1.0; cp.add_run(tx).font.size = Pt(9.5)
            ac += p["n"]
    ac = 0
    for k, p in enumerate(partes, 1):
        d.add_heading(f"{k}. {p['nome']}".replace("*", ""), level=1)
        if edicao: pequeno(f"começa em {mm(ac, ppm)}, dura {mm(p['n'], ppm)}", CLARO, 9, 6).paragraph_format.keep_with_next = True
        ac += p["n"]
        for j0, i in enumerate(p["itens"]):
            m = MARCA.match(i)
            if m and not edicao: continue
            q = d.add_paragraph(); segue = edicao and j0 + 1 < len(p["itens"]) and MARCA.match(p["itens"][j0 + 1])     # a nota fica colada ao trecho de que fala
            if segue: q.paragraph_format.space_after = Pt(3)
            if m:
                q.paragraph_format.left_indent = Cm(0.6); q.paragraph_format.space_after = Pt(3 if segue else 12); q.paragraph_format.line_spacing = 1.0
                r = q.add_run(m[1] + "  "); r.bold = True; r.font.size = Pt(9); r.font.color.rgb = cor(CORES[m[1]]); com_enlaces(cfg, q, re.sub(r"\*(.+?)\*", r"\1", m[2]), 9, CORES[m[1]])
            else:
                q.paragraph_format.widow_control = True
                for j, seg in enumerate(re.split(r"\*(.+?)\*", i)):
                    if seg: q.add_run(seg).italic = bool(j % 2)
    fecha(d, cfg["titulo"], saida)


# ---------- dossiê ----------
SEG = re.compile(r"\[([^\]]+)\]\((https?://(?:\([^\s()]*\)|[^\s()])+)\)|(https?://" + ENDERECO + r")|\*\*(.+?)\*\*|(?<!\()\*(?!\))([^*]+?)(?<!\()\*(?!\))")
UTIL = 21 - 3.8


def rico(par, t, tam=None, negrito=False, c=None):
    """Texto com **negrito**, *itálico*, [rótulo](endereço) e endereço solto."""
    def corre(x, b=False, i=False):
        if not x: return
        r = par.add_run(x); r.bold = b or negrito or None; r.italic = i or None
        if tam: r.font.size = Pt(tam)
        if c: r.font.color.rgb = cor(c)
    fim = 0
    for m in SEG.finditer(t):
        corre(t[fim:m.start()]); fim = m.end()
        if m[1]: enlace(par, m[1], m[2], tam, LINK)
        elif m[3]: enlace(par, m[3], m[3], tam, LINK)
        elif m[4]: corre(m[4], b=True)
        else: corre(m[5], i=True)
    corre(t[fim:])


def larguras(ls):
    n = len(ls[0]); limpa = lambda x: re.sub(r"\]\([^)]*\)", "]", x).replace("*", ""); col = [[limpa(l[k]) for l in ls] for k in range(n)]
    peso = [max((sum(map(len, c)) / len(c)) ** 0.72, max((len(w) for x in c for w in x.split()), default=1) * 0.62, 2.2) for c in col]
    maxi = [max(map(len, c)) for c in col]; fixo = {k: 0.178 * m + 0.45 for k, m in enumerate(maxi) if m <= 18}
    if len(fixo) == n: fixo = {}
    resto = UTIL - sum(fixo.values()); tot = sum(p for k, p in enumerate(peso) if k not in fixo)
    w = [fixo[k] if k in fixo else p / tot * resto for k, p in enumerate(peso)]; falta = sum(max(0, 1.2 - x) for x in w); w = [max(1.2, x) for x in w]
    if falta: w[w.index(max(w))] -= falta
    return w


def tabela(d, ls):
    tb = d.add_table(rows=0, cols=len(ls[0])); tb.autofit = False; b = OxmlElement("w:tblBorders"); w = larguras(ls)
    for lado in ("top", "bottom", "insideH"):
        e = OxmlElement("w:" + lado); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), "C9CED6"); b.append(e)
    tb._tbl.tblPr.append(b)
    for col, x in zip(tb.columns, w): col.width = Cm(x)
    for k, l in enumerate(ls):
        row = tb.add_row(); tp = row._tr.get_or_add_trPr(); tp.append(OxmlElement("w:cantSplit"))
        if k == 0: tp.append(OxmlElement("w:tblHeader"))
        for cel, tx, x in zip(row.cells, l, w):
            cel.width = Cm(x); p = cel.paragraphs[0]; p.paragraph_format.space_after = p.paragraph_format.space_before = Pt(2); p.paragraph_format.line_spacing = 1.0
            rico(p, tx, 9.2, negrito=(k == 0), c=(AZUL if k == 0 else None))
            if k == 0: sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), "EEF2F7"); cel._tc.get_or_add_tcPr().append(sh)
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(4); p.paragraph_format.line_spacing = 0.7


def doc_dossie(md, saida, titulo, apresentacao):
    """Markdown simples (## e ###, parágrafos, listas, tabelas) -> Word."""
    d = base((1.9, 1.8, 1.7), 11, 7, 1.12, [("Title", 25, AZUL, None, None), ("Heading 1", 16, LARANJA, 20, 7), ("Heading 2", 12.5, AZUL, 12, 5)]); capa(d, titulo)
    for x in apresentacao: p = d.add_paragraph(); rico(p, x, 10.5, c=CINZA); p.paragraph_format.space_after = Pt(3)
    ls = md.split("\n"); i = 0; miudo = None
    while i < len(ls):
        l = ls[i].strip()
        if l.startswith("### "): d.add_heading(l[4:].strip(), level=2)
        elif l.startswith("## "): d.add_heading(l[3:].strip(), level=1); miudo = 10 if "Fontes" in l else None
        elif l.startswith("|"):
            bl = []
            while i < len(ls) and ls[i].startswith("|"): bl.append([c.strip() for c in ls[i].strip().strip("|").split("|")]); i += 1
            bl = [x for x in bl if not all(re.fullmatch(r":?-+:?", c or "-") for c in x)]; ruim = [x for x in bl if len(x) != len(bl[0])]
            if ruim: sys.exit(f"ERRO: tabela do dossiê com número de colunas diferente: {ruim[0]}")
            tabela(d, bl); continue
        elif re.match(r"[-*] ", l): p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(3); rico(p, l[2:].strip(), miudo)
        elif l:
            p = d.add_paragraph(); rico(p, l)
            if re.fullmatch(r"\*\*[^*]+\*\*", l): p.paragraph_format.keep_with_next = True
        i += 1
    fecha(d, titulo, saida)
