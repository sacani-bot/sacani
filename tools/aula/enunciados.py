"""Extrai enunciados e gabaritos dos capítulos para o caderno do professor. Uso: enunciados.py <pasta de trabalho>"""
import os,sys,json
import lxml.html as L
from lxml import etree
def inner(e): return (e.text or '')+''.join(etree.tostring(c,encoding='unicode',method='html') for c in e)
os.chdir(sys.argv[1]); os.makedirs('out/prof',exist_ok=True)
NM=len(json.load(open('aula.json'))['modulos']); o={}
for i in range(1,NM+1):
    d=L.fromstring('<div>'+open(f'out/cap/{i:02d}.html').read()+'</div>'); g=L.fromstring('<div>'+open(f'out/cap/g{i:02d}.html').read()+'</div>')
    ex=d.find_class('exerc')[0]; pre=[etree.tostring(p,encoding='unicode',method='html',with_tail=False) for p in ex if p.tag=='p']
    q=[inner(x) for x in ex.find('.//ol')]; r=[inner(x) for x in g.find('.//ol')]
    print(i,len(q),len(r),len(pre)); o[i]={'titulo':d.find('.//h1').text_content(),'intro':''.join(pre),'q':q,'g':r}
    open(f'out/prof/enun{i:02d}.txt','w').write('INTRODUÇÃO (dados comuns): '+''.join(pre)+'\n'+''.join(f'\n### Exercício {k+1}\n{a}\n[gabarito resumido atual] {b}\n' for k,(a,b) in enumerate(zip(q,r))))
json.dump(o,open('out/prof/enun.json','w'),ensure_ascii=False)
