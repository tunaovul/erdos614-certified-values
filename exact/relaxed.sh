#!/bin/bash
# relaxed.sh : rerun the four targets with weaker (still valid) cutoffs U_j+1 for j >= m and E = value+1.
# Expected: NONE for each.  Exercises different paths of the feasibility table.
relax() { n=$1; m=$2; E=$3; shift 3; U=""; j=1; for u in "$@"; do if [ $j -ge $m ]; then u=$((u+1)); fi; U="$U $u"; j=$((j+1)); done
  ./exact $n $m $E $U > logs/relaxed_m${m}_n${n}_E${E}.log; grep -E "RESULT|ABORT" logs/relaxed_m${m}_n${n}_E${E}.log; grep "total time" logs/relaxed_m${m}_n${n}_E${E}.log; }
relax 14 8 30 0 1 3 6 10 15 21 22 23 24 25 26 28
relax 15 7 28 0 1 3 6 10 15 16 17 18 19 21 22 24 25
relax 15 9 37 0 1 3 6 10 15 21 28 29 30 31 32 33 34
relax 19 6 34 0 1 3 6 10 11 12 13 15 17 18 20 22 24 25 27 29 32
