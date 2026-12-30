# seri.sh d:ad ... : arkada sırayla çizer
cd /home/user/zaee-pins/logo-seri/ornek; L=/tmp/claude-0/s/162512435947/scratchpad/kos.log; :>$L
for x in "$@"; do s=$(date +%s); CIK=/tmp/claude-0/s/162512435947/scratchpad/n timeout 400 python3 ${x%%:*}.py ${x#*:} 2>&1 | grep -iE "error|tas " >>$L; echo "${x#*:} $(( $(date +%s)-s ))sn" >>$L; done; echo BITTI >>$L
