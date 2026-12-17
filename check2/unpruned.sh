#!/bin/bash
# no feasibility pruning (E=0, U_j=C(j,2)), full listing mode: max edges and class counts
for pair in "$@"; do n=${pair%,*}; m=${pair#*,}
  U=""; for j in $(seq 1 $((n-1))); do U="$U $((j*(j-1)/2))"; done
  r=$(timeout 600 ./gen $n $m 0 $U 1 | egrep 'TOTAL|RESULT' | paste -sd' ' -); echo "n=$n m=$m $r"
done
