#!/bin/zsh
# usage: render.sh NAME WIDTH HEIGHT  -> ../NAME.png (2x) from src/NAME.html
cd "$(dirname $0)/src"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --user-data-dir=/tmp/chrome-nesy --force-device-scale-factor=2 --window-size=$2,$3 --virtual-time-budget=8000 --screenshot=/tmp/nesy_$1.png file://$PWD/$1.html 2>/dev/null
~/miniforge3/bin/python3 - "$1" <<'PY'
import sys; from PIL import Image
n=sys.argv[1]; im=Image.open(f'/tmp/nesy_{n}.png').convert('RGB')
im.save(f'../{n}.png',optimize=True); print(n,im.size)
PY
