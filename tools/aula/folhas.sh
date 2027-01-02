#!/usr/bin/env bash
# Monta o .pptx, gera o PDF dele e folhas de contato para conferência. Uso: bash tools/aula/folhas.sh <pasta de trabalho>
set -euo pipefail
S=$(cd "$1" && pwd); R=$(cd "$(dirname "$0")" && pwd); cd "$S"
python3 "$R/monta_pptx.py" "$S"
P=$(ls -t Aula_*.pptx | head -1)
timeout 240 soffice --headless "-env:UserInstallation=file://$S/.lo" --convert-to pdf "$P" >/dev/null 2>&1
rm -rf pg deck*.jpg; mkdir pg; pdftoppm -r 50 -png "${P%.pptx}.pdf" pg/p
python3 - <<'P'
from PIL import Image
import glob
fs=sorted(glob.glob('pg/*.png'));w,h=640,360
for k in range(0,len(fs),18):
    im=Image.new('RGB',(3*w,6*h))
    for i,f in enumerate(fs[k:k+18]): im.paste(Image.open(f).resize((w,h)),((i%3)*w,(i//3)*h))
    im.save(f'deck{k//18}.jpg',quality=80)
print(len(fs),'páginas no PDF')
P
