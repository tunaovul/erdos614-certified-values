#!/bin/bash
# re-decide the four targets with E = claimed+1: (a) with this chain's own U_j, PARANOID canon self-check on;
# (b) with every U_j (j >= m) weakened by +1.
run() { n=$1; m=$2; E=$3; shift 3; U="$@"
  PARANOID=1 ./gen $n $m $E $U 0 > logs/target_m${m}_n${n}_E${E}.log; echo "n=$n m=$m E=$E: $(grep RESULT logs/target_m${m}_n${n}_E${E}.log)"
  R=""; j=1; for u in $U; do if [ $j -ge $m ]; then R="$R $((u+1))"; else R="$R $u"; fi; j=$((j+1)); done
  ./gen $n $m $E $R 0 > logs/relaxed_m${m}_n${n}_E${E}.log; echo "  relaxed U+1: $(grep RESULT logs/relaxed_m${m}_n${n}_E${E}.log)"; }
run 14 8 30  0 1 3 6 10 15 21 22 23 24 25 26 28
run 15 7 28  0 1 3 6 10 15 16 17 18 19 21 22 24 25
run 15 9 37  0 1 3 6 10 15 21 28 29 30 31 32 33 34
run 19 6 34  0 1 3 6 10 11 12 13 15 17 18 20 22 24 25 27 29 32
