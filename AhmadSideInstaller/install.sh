#!/bin/sh
set -e
DIR="$HOME/Documents/AhmadSideInstaller"
mkdir -p "$DIR"
curl -fsSL "https://raw.githubusercontent.com/ahmadalfhami/AhmadSideInstaller/main/Sideinstaller.py" -o "$DIR/Sideinstaller.py"
curl -fsSL "https://raw.githubusercontent.com/ahmadalfhami/AhmadSideInstaller/main/Map.html" -o "$DIR/Map.html"
chmod +x "$DIR/Sideinstaller.py"
echo "alias ahmadstore='python3 $DIR/Sideinstaller.py'" >> "$HOME/.profile"
echo "Installed! Restart a-Shell mini and type: ahmadstore"
