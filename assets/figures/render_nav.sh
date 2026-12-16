#!/bin/zsh
# renders nav buttons and section icons with transparent background into ../../nav/
cd "$(dirname $0)/src"
for f in nav-*.html icon-*.html; do
  n=${f%.html}; case $n in nav-*) w=380;h=112;; *) w=56;h=56;; esac
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --default-background-color=00000000 --user-data-dir=/tmp/chrome-nesy --force-device-scale-factor=2 --window-size=$w,$h --virtual-time-budget=6000 --screenshot=../../nav/${n#nav-}.png file://$PWD/$f 2>/dev/null
done
ls ../../nav
