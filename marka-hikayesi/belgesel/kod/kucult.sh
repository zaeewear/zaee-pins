cd /tmp/claude-0/s/221426258431/scratchpad/b1; m=$1; o=$2
F="-vf hqdn3d=1.2:1:2.5:2.5 -c:v libx264 -preset medium -threads 2 -b:v 4150k -maxrate 9M -bufsize 14M -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -v error -y -i $m.mp4 $F -pass 1 -passlogfile g$m -an -f null - && ffmpeg -v error -y -i $m.mp4 $F -pass 2 -passlogfile g$m -c:a aac -b:a 224k -movflags +faststart $o.tmp.mp4 && mv $o.tmp.mp4 $o.mp4; ls -la $o.mp4
