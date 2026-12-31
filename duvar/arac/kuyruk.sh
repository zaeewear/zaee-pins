# kuyruk.txt satırları: "betik ad [ENV=..]"; sırayla son çekim
touch kuyruk.txt; n=1
while [ ! -f kuyruk.dur ]; do l=$(sed -n "${n}p" kuyruk.txt); if [ -z "$l" ]; then sleep 3; continue; fi
set -- $l; b=$1; a=$2; shift 2; env "$@" python3 $b 1920 2400 40 v4/$a.png >v4/$a.log 2>&1; echo "$a $(date +%H:%M)" >> bitti.txt; n=$((n+1)); done
