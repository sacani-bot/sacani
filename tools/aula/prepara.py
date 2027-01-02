"""Prepara o vídeo de uma aula. Não executa nada do material baixado.
  prepara.py video <pasta> <video.mp4>             miniaturas a cada 2 s, folhas gerais e folha de candidatos (quadros sem palco)
  prepara.py transcricao <pasta> <arquivo.txt|->   limpa a transcrição; "-" busca a maior transcrição colada na conversa desta sessão
  prepara.py quadros <pasta> <t1> <t2> ...         grava raw/fNNNN.png (1 quadro por instante, em segundos), conferido contra a miniatura
"""
import glob, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

def ff(*a, **k): return subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True, **k)

def folhas(itens, nome, larg, alt, col, lin):
    from PIL import Image, ImageDraw
    for p in range(0, len(itens), col * lin):
        im = Image.new('RGB', (col * larg, lin * alt)); d = ImageDraw.Draw(im)
        for k, (f, t) in enumerate(itens[p:p + col * lin]):
            x, y = (k % col) * larg, (k // col) * alt
            im.paste(Image.open(f).convert('RGB').resize((larg, alt)), (x, y))
            d.rectangle([x, y, x + 40, y + 12], fill='white'); d.text((x + 2, y), str(t), fill='red')
        im.save(f'{nome}{p // (col * lin)}.jpg', quality=75); print(f'{nome}{p // (col * lin)}.jpg')

def video(v):
    import numpy as np
    from PIL import Image
    for d in ('thumb', 'raw', 'fig', 'out/cat', 'out/sl', 'out/cap', 'out/prof'): os.makedirs(d, exist_ok=True)
    if os.path.lexists('v.mp4'): os.unlink('v.mp4')
    os.symlink(os.path.abspath(v), 'v.mp4')
    for f in glob.glob('thumb/*.jpg'): os.unlink(f)
    ff('-skip_frame', 'nokey', '-i', 'v.mp4', '-vf', 'fps=1/2,scale=384:-2', '-q:v', '4', 'thumb/t%05d.jpg')
    fs = sorted(glob.glob('thumb/*.jpg')); print(len(fs), 'miniaturas; segundo do vídeo = 2 x índice (a partir de 0)')
    A = [np.asarray(Image.open(f).convert('RGB').resize((96, 54))).astype(int) for f in fs]
    passo = max(1, len(fs) // 250)
    folhas([(f, 2 * i) for i, f in enumerate(fs)][::passo], 'geral', 240, 135, 8, 8)
    # candidatos: um quadro por trecho parado, sem separar palco de slide (quem separa é você, olhando a folha)
    tr = []; ult = None
    for i, a in enumerate(A):
        if ult is not None and abs(a - A[ult]).mean() < 9: tr[-1][1] = i; continue
        vis = [k for k, r in enumerate(tr) if abs(a - A[(r[0] + r[1]) // 2]).mean() < 9]
        if vis: ult = None; continue      # volta a uma cena já vista
        tr.append([i, i]); ult = i
    folhas([(fs[(a + b) // 2], a + b - (a + b) % 2) for a, b in tr], 'cand', 240, 135, 8, 6)

def transcricao(arq):
    if arq == '-':
        melhor = ''
        def anda(o):
            nonlocal melhor
            if isinstance(o, str):
                if len(o) > len(melhor) and len(re.findall(r'\d+:\d\d', o)) > 40: melhor = o
            elif isinstance(o, dict): [anda(x) for x in o.values()]
            elif isinstance(o, list): [anda(x) for x in o]
        for p in glob.glob(os.path.expanduser('~/.claude/projects/**/*.jsonl'), recursive=True):
            for l in open(p, errors='ignore'):
                try: d = json.loads(l)
                except ValueError: continue
                if d.get('type') == 'user': anda(d.get('message'))
        t = melhor
        if not t: sys.exit('nenhuma transcrição com marcas de tempo na conversa; passe um arquivo')
    else: t = open(arq, encoding='utf-8', errors='replace').read()
    u = r'(?:\d+ (?:hours?|minutes?|seconds?|horas?|minutos?|segundos?)(?:, | e )?)*'
    t = re.sub(r'(?m)^((?:\d+:)?\d+:\d\d)' + u + r'[ \t]*', r'[\1] ', t)
    open('transcricao.txt', 'w').write(t); print(len(t), 'caracteres;', len(re.findall(r'(?m)^\[', t)), 'marcas de tempo'); print(t[:500])

def quadros(ts):
    import numpy as np
    from PIL import Image
    def um(t):
        fs = f'thumb/t{t // 2 + 1:05d}.jpg'; ini = max(0, t - 8); W, H = 96, 54
        alvo = np.asarray(Image.open(fs).convert('RGB').resize((W, H))).astype(int)
        r = ff('-ss', str(ini), '-t', '17', '-i', 'v.mp4', '-vf', f'fps=2,scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-', stdout=subprocess.PIPE).stdout
        q = np.frombuffer(r, np.uint8); q = q[:len(q) // (W * H * 3) * W * H * 3].reshape(-1, H, W, 3).astype(int)
        dif = [abs(x - alvo).mean() for x in q]; k = min(range(len(dif)), key=lambda i: (round(dif[i], 1), abs(ini + i / 2 - t)))
        real = ini + k / 2; ff('-ss', str(real), '-i', 'v.mp4', '-frames:v', '1', f'raw/f{t:04d}.png'); return t, real, round(dif[k], 1)
    with ThreadPoolExecutor(4) as ex:
        for t, real, d in ex.map(um, ts): print(f'f{t:04d} em {int(real) // 60:02d}:{int(real) % 60:02d}' + ('  ATENÇÃO: difere da miniatura' if d > 12 else ''))

if __name__ == '__main__':
    if len(sys.argv) < 4: sys.exit(__doc__)
    cmd, pasta, *r = sys.argv[1:]
    r = [os.path.abspath(r[0])] if cmd == 'video' or (cmd == 'transcricao' and r[0] != '-') else r
    os.makedirs(pasta, exist_ok=True); os.chdir(pasta)
    {'video': lambda: video(r[0]), 'transcricao': lambda: transcricao(r[0]), 'quadros': lambda: quadros([int(x) for x in r])}[cmd]()
