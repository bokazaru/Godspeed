#!/bin/bash
echo "Установка GodSpeed OSINT Toolkit..."
pkg update -y && pkg upgrade -y
pkg install -y python python-pip git curl wget tor
pip install requests beautifulsoup4 selenium colorama
mkdir -p tools local_dbs reports
git clone https://github.com/sherlock-project/sherlock.git tools/sherlock
echo "Установка завершена!"
