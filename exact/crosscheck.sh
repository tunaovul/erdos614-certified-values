#!/bin/bash
# crosscheck.sh SCRATCH n m [n m ...] : exact (full mode, no pruning: E=0, U_j=C(j,2)) vs labelled brute force
X=$1; shift
while [ $# -ge 2 ]; do n=$1; m=$2; shift 2
  U=""; for j in $(seq 1 $n); do U="$U $((j*(j-1)/2))"; done
  DUMP=$X/d_${n}_$m.txt ./exact $((n+1)) $m 0 $U > $X/full_${n}_$m.log
  ./brute orbits $n < $X/d_${n}_$m.txt > $X/o_${n}_$m.txt; ./brute labelled $n $m > $X/l_${n}_$m.txt
  if cmp -s $X/o_${n}_$m.txt $X/l_${n}_$m.txt; then echo "n=$n m=$m AGREE: $(awk '{s+=$2} END{print s}' $X/l_${n}_$m.txt) labelled F_m-free graphs, max edges $(tail -1 $X/l_${n}_$m.txt | cut -d' ' -f1), unlabelled $(grep -c "^$n " $X/d_${n}_$m.txt)"
  else echo "n=$n m=$m DIFFER"; fi
done
