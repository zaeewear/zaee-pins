# Pinterest yukleme siniri icin ~7 MB, iki gecis
# kullanim: kucult.sh giris cikis
for p in 1 2; do
  if [ $p = 1 ]; then o="-an -f null /dev/null"; else o="-c:a aac -b:a 96k -movflags +faststart $2"; fi
  ffmpeg -v error -y -i "$1" -c:v libx264 -preset medium -b:v 1120k -maxrate 2500k -bufsize 4M -pix_fmt yuv420p -pass $p -passlogfile /tmp/claude-0/s/221426258431/scratchpad/pl $o
done
