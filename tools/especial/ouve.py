#!/usr/bin/env python3
"""Acha em que minuto de um áudio (em inglês) uma frase é dita, para o editor não procurar a fala no meio de uma hora de gravação.

Uso: ouve.py arquivo.mp3 "from another planet" ["outra frase" …] [--de 780] [--ate 960]
Use dois ou três pedaços curtos (três ou quatro palavras) e vizinhos da mesma fala: quando os minutos concordam, é ali. Tempo de índice ou de nome de arquivo não serve de prova.
Precisa do ffmpeg e do pocketsphinx (python3 -m pip install -q pocketsphinx).
"""
import argparse, re, subprocess, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("arquivo"); ap.add_argument("frases", nargs="+"); ap.add_argument("--de", type=float, default=0); ap.add_argument("--ate", type=float, default=0); a = ap.parse_args()
try: from pocketsphinx import Decoder
except ImportError: sys.exit("falta o pocketsphinx: python3 -m pip install -q pocketsphinx")
som = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a.de), *(["-t", str(a.ate - a.de)] if a.ate else []), "-i", a.arquivo, "-ac", "1", "-ar", "16000", "-af", "highpass=f=200,lowpass=f=3800,dynaudnorm", "-f", "s16le", "-"], check=True, capture_output=True).stdout
print(f"{len(som) / 32000:.0f} segundos de som a partir de {a.de:.0f} s")
dic = Decoder(samprate=16000, loglevel="FATAL", lm=None)
for bruta in a.frases:
    f = " ".join(re.findall(r"[a-z']+", bruta.lower().replace("’", "'")))
    fora = [w for w in f.split() if not dic.lookup_word(w)]
    if fora or re.search(r"\d", bruta): print(f'"{bruta}": não dá para procurar com {", ".join(fora) or "algarismo"} (fora do dicionário; escreva número por extenso ou use outra parte da fala)'); continue
    d = Decoder(samprate=16000, loglevel="FATAL", lm=None, keyphrase=f.lower(), kws_threshold=1e-40); d.start_utt(); d.process_raw(som, full_utt=True); d.end_utt()
    l = sorted(((s.prob, a.de + s.start_frame / 100) for s in d.seg() or []), reverse=True)[:5]
    print(f'"{f}":', "; ".join(f"{int(t // 60)}min{int(t % 60):02d} ({t:.1f} s)" for _, t in l) or "não achei")
