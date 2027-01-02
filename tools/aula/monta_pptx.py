"""Monta a apresentação (.pptx) da aula. Uso: python3 tools/aula/monta_pptx.py <pasta de trabalho>
Lê aula.json, out/sl/s*.json, out/cat/*.json e fig/*.png; formato em .claude/skills/aula-video/formatos.md."""
import json,glob,os,sys
from pptx import Presentation
from pptx.util import Inches as I, Pt, Emu
from pptx.dml.color import RGBColor as C
from pptx.enum.dml import MSO_THEME_COLOR as TC
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree
from PIL import Image
if len(sys.argv)<2: sys.exit('uso: monta_pptx.py <pasta de trabalho da aula>')
S=os.path.abspath(sys.argv[1])+'/'
A=json.load(open(S+'aula.json')); TIT=A['titulo']; VIA=A['credito_padrao']
MOD={m['n']:m['nome'] for m in A['modulos']}; TMP={m['n']:m['inicio'] for m in A['modulos']}
cat={}
for f in glob.glob(S+'out/cat/*.json'):
    for x in json.load(open(f)): cat[x['id']]=x
slides=[]
for f in glob.glob(S+'out/sl/*.json'): slides+=json.load(open(f))
slides=[s for _,s in sorted(enumerate(slides),key=lambda t:(t[1]['modulo'],t[0]))]
P=Presentation(); P.slide_width=I(13.333); P.slide_height=I(7.5)
# tema
th=[r.target_part for r in P.slide_master.part.rels.values() if r.reltype.endswith('/theme')][0]
x=th.blob.decode()
import re
def setc(x,n,h): return re.sub(r'<a:%s>.*?</a:%s>'%(n,n),'<a:%s><a:srgbClr val="%s"/></a:%s>'%(n,h,n),x,flags=re.S)
for n,h in dict(dk1='F7F0E6',lt1='100C0E',dk2='CDBFAE',lt2='231A1A',accent1='FFB238',accent2='F0643C',accent3='7FB7D6',accent4='FFD88A',accent5='B98A6A',accent6='8FC9A8').items(): x=setc(x,n,h)
th._blob=x.encode()
M=P.slide_master
M.background.fill.solid(); M.background.fill.fore_color.theme_color=TC.BACKGROUND_1
L=P.slide_layouts[5]
for sh in list(L.placeholders):
    if sh.placeholder_format.type is not None and sh.placeholder_format.idx!=0: sh._element.getparent().remove(sh._element)
for mm in (M,L):
    for sh in mm.placeholders:
        if sh.placeholder_format.idx==0 and 'Title' in sh.name:
            sh.left,sh.top,sh.width,sh.height=I(.6),I(.5),I(12.1),I(1.1)
# estilo do título no mestre
ts=M._element.find(qn('p:txStyles')).find(qn('p:titleStyle')).find(qn('a:lvl1pPr'))
ts.set('algn','l'); d=ts.find(qn('a:defRPr')); d.set('sz','3000'); d.set('b','1')
T1,T2,B1,B2,A1,A2=TC.TEXT_1,TC.TEXT_2,TC.BACKGROUND_1,TC.BACKGROUND_2,TC.ACCENT_1,TC.ACCENT_2
def new(title,x=.6,y=.5,w=12.1,h=1.1,sz=30,anchor=MSO_ANCHOR.TOP):
    s=P.slides.add_slide(L); t=s.shapes.title
    t.left,t.top,t.width,t.height=I(x),I(y),I(w),I(h)
    tf=t.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    tf.text=title
    if sz!=30: tf.paragraphs[0].runs[0].font.size=Pt(sz)
    return s
def text(s,paras,x,y,w,h,sz=20,color=T1,bold=False,gap=8,anchor=MSO_ANCHOR.TOP,align=None,bullet=False,name=None):
    b=s.shapes.add_textbox(I(x),I(y),I(w),I(h)); tf=b.text_frame; tf.word_wrap=True; tf.vertical_anchor=anchor
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    if name: b.name=name
    for i,p in enumerate(paras if isinstance(paras,list) else [paras]):
        q=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        r=q.add_run(); r.text=p; r.font.size=Pt(sz); r.font.bold=bold; r.font.color.theme_color=color; q.space_after=Pt(gap)
        if align: q.alignment=align
        if bullet:
            pp=q._p.get_or_add_pPr(); pp.set('marL','228600'); pp.set('indent','-228600')
            bc=etree.SubElement(pp,qn('a:buClr')); etree.SubElement(bc,qn('a:schemeClr')).set('val','accent1')
            etree.SubElement(pp,qn('a:buFont')).set('typeface','Arial')
            etree.SubElement(pp,qn('a:buChar')).set('char','•')
    return b
def pic(s,fid,x,y,w,h,cover=False,legend=True):
    p=S+'fig/%s.png'%fid; jp=S+'fig/_%s.jpg'%fid
    im=Image.open(p).convert('RGB'); im.save(jp,quality=92); W,H=im.size; r=W/H
    alt=cat.get(fid,{}).get('alt') or cat.get(fid,{}).get('legenda') or fid
    if cover:
        q=s.shapes.add_picture(jp,I(x),I(y),I(w),I(h)); R=w/h
        if r>R: c=(1-R/r)/2; q.crop_left=q.crop_right=c
        else: c=(1-r/R)/2; q.crop_top=q.crop_bottom=c
    else:
        lh=.32 if legend else 0
        ww=min(w,(h-lh)*r); hh=ww/r; px=x+(w-ww)/2; py=y+(h-lh-hh)/2
        q=s.shapes.add_picture(jp,I(px),I(py),I(ww),I(hh))
        if legend: text(s,cred(fid),x if ww<w*.6 else px,py+hh+.08,max(ww,w*.6) if ww>=w*.6 else w,.3,10,T2,align=None if ww>=w*.6 else PP_ALIGN.CENTER,name='Crédito')
    q._element.nvPicPr.cNvPr.set('descr',alt); q.name='Figura '+fid
    return q
def cred(fid):
    c=cat.get(fid,{}).get('credito') or VIA
    if VIA not in c: c+=' · via '+A['via']
    if len(c)>115: c=c[:112].rsplit(' ',1)[0]+'…'
    return c
def math(p,eq,sz):
    for g in re.finditer(r'([_^])(\([^)]*\)|\{[^}]*\}|[^\s_^()/=·+]+?(?=[\s_^()/=·+|,;]|$))|([^_^]+)|(.)',eq):
        r=p.add_run(); k=g.group(1); u=g.group(2) or g.group(3) or g.group(4)
        r.text=u.strip('(){}') if k else u; r.font.size=Pt(sz); r.font.name='Cambria Math'; r.font.color.theme_color=A1
        if k: r._r.get_or_add_rPr().set('baseline','-25000' if k=='_' else '30000')
def panel(s,x,y,w,h,alpha=78):
    b=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,I(x),I(y),I(w),I(h)); b.fill.solid(); b.fill.fore_color.theme_color=B1; b.line.fill.background(); b.shadow.inherit=False
    a=etree.SubElement(b.fill._xPr.find(qn('a:solidFill'))[0],qn('a:alpha')); a.set('val',str(alpha*1000)); b.name='Painel'; return b
def foot(s,m,n):
    text(s,f'Módulo {m} · {MOD[m]}' if m else TIT,.6,7.08,8,.28,11,T2,name='Rodapé')
    text(s,str(n),12.1,7.08,.63,.28,11,T2,align=PP_ALIGN.RIGHT,name='Número')
def notes(s,t): s.notes_slide.notes_text_frame.text=t
def front(s,t): # título por cima
    el=s.shapes.title._element; el.getparent().append(el)
n=1
s=new(TIT,.7,2.3,6.2,2.0,54 if len(TIT)<28 else 40,MSO_ANCHOR.BOTTOM); q=pic(s,A['capa_fig'],6.0,0,7.333,7.5,True); front(s,0)
text(s,A['subtitulo'],.7,4.5,5.0,1.1,22,A1)
text(s,[A['publico'],'A partir de '+A['fonte']],.7,6.2,5,.9,13,T2,gap=3)
notes(s,A['notas_capa'])
n=2
s=new(A['titulo_mapa'],.6,.5,12.1,.8,34 if len(A['titulo_mapa'])<56 else 27)
for i,m in enumerate(A['modulos']):
    cx=.6+(i%3)*4.1; cy=1.6+(i//3)*1.32
    text(s,str(m['n']),cx,cy,.75,.8,36,A1,True); text(s,m['nome'],cx+.8,cy+.03,3.1,.45,19 if len(m['nome'])<29 else 16,T1,True); text(s,'vídeo a partir de '+m['inicio'],cx+.8,cy+.45,3.1,.35,13,T2)
foot(s,0,n); notes(s,A['notas_mapa'])
for d in slides:
    n+=1; m=d['modulo']; F=d['figs']; t=d['titulo']; tp=d.get('topicos') or []; k=d['tipo']
    if k=='duas' and len(F)<2: k='lado'
    if k=='tabela' and not d.get('tabela'): k='lado'
    if k=='cheia':
        s=new(t,.6,5.05,12.1,.75,30 if len(t)<56 else 25); pic(s,F[0],0,0,13.333,7.5,True); panel(s,0,4.8,13.333,2.7,88); front(s,0)
        for i,b in enumerate(tp[:2]): text(s,b,.6+i*6.2,5.85,5.8,.8,18)
        text(s,cred(F[0]),.6,6.76,12,.28,10,T2)
    elif k=='duas':
        s=new(t,sz=32 if len(t)<56 else 27 if len(t)<68 else 24); pic(s,F[0],.6,1.5,5.95,3.95); pic(s,F[1],6.78,1.5,5.95,3.95)
        w=12.1/max(1,len(tp[:3]))
        for i,b in enumerate(tp[:3]): text(s,b,.6+i*w,5.7,w-.35,1.25,18)
    elif k=='tabela':
        s=new(t,sz=32 if len(t)<56 else 27 if len(t)<68 else 24); R=d['tabela']; nc=max(map(len,R)); g=s.shapes.add_table(len(R),nc,I(.6),I(1.75),I(7.3),I(.68*len(R))); tb=g.table
        tp_=g._element.graphic.graphicData.tbl.tblPr;
        for c in list(tp_): tp_.remove(c)
        for i,row in enumerate(R):
            for j in range(nc):
                c=tb.cell(i,j); c.text=str(row[j]) if j<len(row) else ''; c.fill.solid(); c.fill.fore_color.theme_color=B2 if i==0 or i%2==0 else B1; c.vertical_anchor=MSO_ANCHOR.MIDDLE
                for p in c.text_frame.paragraphs:
                    for r in p.runs: r.font.size=Pt(16 if len(R)<7 else 14); r.font.bold=i==0 or j==0; r.font.color.theme_color=A1 if i==0 else T1
        pic(s,F[0],8.2,1.6,4.53,5.1)
    else:
        s=new(t,.6,.55,4.75,1.75,28)
        tl=1.75 if len(t)>56 else 1.35
        text(s,tp,.6,.55+tl+.2,4.75,2.9,18,gap=9,bullet=True)
        hl=d.get('destaque'); eq=d.get('equacao')
        if hl:
            text(s,hl['valor'],.6,5.3,4.75,.9,48,A1,True); text(s,hl['rotulo'],.6,6.2,4.75,.6,15,T2)
        elif eq:
            b=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,I(.6),I(5.6),I(4.75),I(.95)); b.fill.solid(); b.fill.fore_color.theme_color=B2; b.line.fill.background(); b.shadow.inherit=False; b.name='Equação'
            tf=b.text_frame; tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE; math(tf.paragraphs[0],eq,20 if len(eq)<34 else 16); tf.paragraphs[0].alignment=PP_ALIGN.CENTER
        if len(F)==1: pic(s,F[0],5.75,.5,6.98,6.4)
        else:
            h=6.4/len(F)
            for i,f in enumerate(F): pic(s,f,5.75,.5+i*h,6.98,h-.1)
    foot(s,m,n); notes(s,d['notas'])
n+=1
F=A['final']
s=new(F['titulo'],.6,.6,6.3,1.7,32 if len(F['titulo'])<70 else 27); pic(s,A['final_fig'],7.2,0,6.133,7.5,True); front(s,0)
text(s,F['topicos'],.6,2.6,6.2,3.4,20,gap=12,bullet=True)
foot(s,0,n); notes(s,F['notas'])
P.core_properties.title=TIT; P.core_properties.author='Space Today'
OUT=S+'Aula_'+A['arquivo']+'.pptx'
P.save(OUT); print(OUT,n,'slides; figs usadas',len({f for d in slides for f in d['figs']}),'sem uso',set(cat)-{f for d in slides for f in d['figs']})
