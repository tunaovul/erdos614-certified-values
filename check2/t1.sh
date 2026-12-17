#!/bin/bash
# full-mode class counts with F vacuous (m=20): expect 11 34 156 1044 12346 274668
for n in 4 5 6 7 8 9; do U=""; for j in $(seq 1 $((n-1))); do U="$U $((j*(j-1)/2))"; done; ./gen $n 20 0 $U 1 | grep TOTAL; done
