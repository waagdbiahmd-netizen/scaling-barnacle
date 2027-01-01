#!/bin/sh
set -e
DIR="$HOME/Documents/ahmad-sideinstaller"
mkdir -p "$DIR"
curl -fsSL "https://raw.githubusercontent.com/ahmadalfhami/AhmadSideInstaller/main/sideinstaller.py" -o "$DIR/sideinstaller.py"
curl -fsSL "https://raw.githubusercontent.com/ahmadalfhami/AhmadSideInstaller/main/map.html" -o "$DIR/map.html"
chmod +x "$DIR/sideinstaller.py"
echo "alias ahmadstore='python3 $DIR/sideinstaller.py'" >> "$HOME/.profile"
echo "Installed! Restart a-Shell mini and type: ahmadstore"
