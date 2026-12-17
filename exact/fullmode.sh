#!/bin/bash
# fullmode.sh n m : enumerate ALL F_m-free graphs on <= n vertices (E=0, U_j=C(j,2): no feasibility pruning)
# and print the maximum edge count at each level; must equal the chain values ex*(j,m).
n=$1; m=$2; U=""; for j in $(seq 1 $n); do U="$U $((j*(j-1)/2))"; done
./exact $((n+1)) $m 0 $U | grep "distinct" | sed -E 's/# level [0-9]+ -> ([0-9]+) : .*distinct=([0-9]+).* ([0-9]+):[0-9]+ ; t=.*/full mode m='$m': n=\1 graphs=\2 max_edges=\3/'
