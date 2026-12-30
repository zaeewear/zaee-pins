# sira.sh betik cikti [kumas] : tam boy çekim, sırayla (kilitli)
cd /tmp/claude-0/s/147736879047/scratchpad
while pgrep -f "t[12]-[a-z]*.py 2880" >/dev/null || [ ! -s v4/tasci.jpg ]; do sleep 5; done
exec 9>v4/kilit; flock 9
python3 $1 2880 3600 40 v4/$2.png > v4/$2.log 2>&1; python3 birlestir2.py v4/$2.png v4/$2.jpg $3 2>/dev/null; ls -la v4/$2.jpg
if grep -q IKI $1; then FOTO=1 IKI=1 python3 $1 2880 3600 40 v4/$2-iki.png > v4/$2-iki.log 2>&1; python3 iki.py v4/$2.jpg v4/$2-iki.png; ls -la v4/$2.jpg; fi
