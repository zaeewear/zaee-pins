#!/bin/bash
# hepsi.sh W|V isci liste...
cd /tmp/claude-0/s/221426258431/scratchpad; m=$1; p=$2; shift 2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
printf '%s\n' "$@" | xargs -P$p -I{} sh -c "tts/bin/python b1/cek.py $m {} 2>&1 | grep -v 'Broken pipe\|av_inter\|Conversion\|muxing\|Error writing\|Error clos\|^$'"; echo BITTI $m
