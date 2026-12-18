#!/bin/bash
# Reproduces the proof of X(21,9) <= 44.  Run from this directory:  bash run.sh   (about 7 minutes)
set -e
cd "$(dirname "$0")"
${CC:-cc} -O2 -o class class.c
${CC:-cc} -O2 -o exact0 ../../exact/exact.c
rm -rf clogs; rm -f all8.txt girth14.log girth15.log direct21.log bad15.txt
# inputs of stage 1
DUMP=all8.txt ./exact0 9 30 0 0 1 3 6 10 15 21 28 > all8.log          # every graph on <= 8 vertices
NOCAP=1 GIRTH=7 PRINTALL=1 ./class 14 30 17 0 1 2 3 4 5 7 8 9 11 12 14 16 > girth14.log
NOCAP=1 GIRTH=7 ./class 15 30 18 0 1 2 3 4 5 7 8 9 11 12 14 16 17 > girth15.log
grep -q "max_edges=17" girth14.log; grep -q "max_edges=18" girth15.log
python3 -B stage1.py
python3 -B control.py
# stage 2: class maxima g(2..21), self-contained chain
python3 -B cchain.py 21
grep -q "RESULT n=21 m=9 E=34 : FOUND max_edges=34" clogs/n21.log
# stage 2, second form: one direct run with U_j = X(j,9)
./class 21 9 45 0 1 3 6 10 15 21 28 29 30 31 32 33 34 36 37 38 40 41 43 > direct21.log
grep -q "RESULT n=21 m=9 E=45 : NONE" direct21.log
# checks of the solver
python3 -B chk_small.py
DUMPBAD=bad15.txt ./class 15 9 25 0 1 3 6 10 15 16 17 18 19 20 21 23 24 > /dev/null
python3 -B chk_bad.py bad15.txt
NOCAP=1 ./class 15 9 35 0 1 3 6 10 15 21 28 29 30 31 32 33 34 | grep -q "max_edges=36"
echo "ALL CHECKS PASSED: X(21,9) <= 44"
# optional second route (about 5 more minutes):  bash run.sh full
if [ "$1" = "full" ]; then
  CAP7=16 CAP8=18 ./class 21 9 45 0 1 3 6 10 15 21 28 29 30 31 32 33 34 36 37 38 40 41 43 > direct21_16_18.log
  grep -q "RESULT n=21 m=9 E=45 : NONE" direct21_16_18.log
  echo "SECOND ROUTE PASSED (caps 16/18)"
fi
