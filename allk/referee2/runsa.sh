#!/bin/bash
# N from 7..14, all r in 3..N
for N in 7 8 9 10 11 12 13 14; do for R in $(seq 3 $N); do ./sa $N $R 400000 6 $((N*100+R)) 2; done; done
