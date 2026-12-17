#!/bin/bash
# compare labelled counts per edge number: brute2 (labelled, naive) vs gen full mode (sum n!/|Aut|)
out=${1:?usage: crosscheck2.sh SCRATCH_DIR n,m [n,m ...]}; shift; mkdir -p "$out"
for pair in "$@"; do n=${pair%,*}; m=${pair#*,}
  U=""; for j in $(seq 1 $((n-1))); do U="$U $((j*(j-1)/2))"; done
  ./gen $n $m 0 $U 1 | grep '^E ' | awk '{print $2,$6}' > $out/g_${n}_${m}.txt
  ./brute2 $n $m | awk '{print $2,$4}' > $out/b_${n}_${m}.txt
  if cmp -s $out/g_${n}_${m}.txt $out/b_${n}_${m}.txt; then echo "n=$n m=$m AGREE ($(awk '{s+=$2}END{printf "%.0f",s}' $out/b_${n}_${m}.txt) labelled graphs, max e $(tail -1 $out/b_${n}_${m}.txt | cut -d' ' -f1))"; else echo "n=$n m=$m DISAGREE"; fi
done
