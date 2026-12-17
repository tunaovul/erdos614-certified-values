#!/bin/bash
lane() { for a in "$@"; do m=${a%,*}; N=${a#*,}; timeout 840 python3 chain2.py $m $N > logs/ext/chain_m$m.txt 2>&1; done; }
lane 6,20 4,20 10,18 &
lane 7,20 11,17 &
lane 8,20 9,19 5,21 &
wait
