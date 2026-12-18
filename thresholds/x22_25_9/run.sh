#!/bin/bash
# Reproduces PROOF.md in this folder.  bash run.sh   (about 5 minutes; needs a C compiler and python3; no network)
set -e
cd "$(dirname "$0")"
${CC:-cc} -O2 -o class class.c
${CC:-cc} -O2 -DKW=5 -o class5 class.c
${CC:-cc} -O2 -o exact0 ../../exact/exact.c
${CC:-cc} -O2 -o verify9 verify9.c
DUMP=all8.txt ./exact0 9 30 0 0 1 3 6 10 15 21 28 > all8.log        # every graph on <= 8 vertices
# girth >= 7 maxima ex7(7..20), self-contained chain (forests for n <= 6; E = previous maximum + 1)
U="0 1 2 3 4 5"; prev=5
for n in 7 8 9 10 11 12 13 14 15 16 17 18 19 20; do
  NOCAP=1 GIRTH=7 PRINTALL=1 ./class $n 30 $((prev+1)) $U > girth$n.log
  prev=$(grep -o "max_edges=[0-9]*" girth$n.log | cut -d= -f2); U="$U $prev"
done
echo "ex7(1..20): $U"
# exact maxima X_F(n), n <= 19, for the 15 nonempty F in {3,4,5,6}
rm -rf xf
for F in 3 4 5 6 34 35 36 45 46 56 345 346 356 456 3456; do python3 -B xf.py $F 19 & done; wait
python3 -B chk_inputs.py
X="0 1 3 6 10 15 21 28 29 30 31 32 33 34 36 37 38 40 41 43 44"   # X(1..21,9): table, REPORT2 section 8, ../x21_9/PROOF.md
python3 -B cell.py 22 47 $X
python3 -B cell.py 23 48 $X 46
python3 -B cell.py 24 50 $X 46 47
python3 -B cell.py 25 51 $X 46 47 49
# lower bounds: explicit graphs, all 9-subsets
./verify9 < certs.txt
[ "$(./verify9 < certs.txt | grep -c 'OK no 9-core')" = "4" ]
echo "ALL CHECKS PASSED"
# extra cell, long:  bash run.sh extra
if [ "$1" = "extra" ]; then python3 -B cell.py 26 53 $X 46 47 49 50; fi
