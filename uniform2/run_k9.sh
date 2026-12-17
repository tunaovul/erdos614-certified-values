#!/bin/bash
# run_k9.sh <scratch> : certify BAND(11,7) (n=18) and BDRY(11) (n=19), i.e. k = 9, via the two-blob profile check.
# ~3 min, < 1 GB. Also reruns the same pipeline on m = 10 (known) and the Python cross/soundness checks.
set -e; D=$1; HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$D"; cd "$D"
cc -O2 -o gen "$HERE/gen.c" 2>/dev/null; cc -O2 -o blob "$HERE/blob.c" 2>/dev/null
ALL="11 12 0 0 1 3 6 10 15 21 28 36 45"
DUMP=all7.txt DUMPFROM=2 STOPAT=8 ./gen $ALL > /dev/null      # all graphs on 2..8 vertices
DUMP=all9.txt DUMPFROM=8 STOPAT=9 ./gen $ALL > /dev/null      # ... on 8, 9 vertices
DUMP=all10.txt DUMPFROM=10 STOPAT=10 ./gen $ALL | grep "level 9 -> 10" | sed -E 's/by edges.*;/;/'
echo "== m=10 (regression; known true)"; ./blob S 10 9 s9.bin < all9.txt; ./blob U 10 7 1 u7.bin < all7.txt; ./blob U 10 8 2 u8b.bin < all9.txt
echo -n "BAND(10,6): "; ./blob C s9.bin u7.bin 44 | tail -1; echo -n "BDRY(10): "; ./blob C s9.bin u8b.bin 46 | tail -1
echo "== m=11 (k=9, new)"; ./blob S 11 10 s10.bin < all10.txt; ./blob U 11 8 1 u8.bin < all9.txt; ./blob U 11 9 2 u9.bin < all9.txt
echo -n "BAND(11,7): "; ./blob C s10.bin u8.bin 54 | tail -1; echo -n "BDRY(11): "; ./blob C s10.bin u9.bin 56 | tail -1
echo "== C tables vs pure Python"; for cfg in "8 7 5 1" "8 7 6 2" "7 6 5 0" "9 7 6 1"; do set -- $cfg
  ./blob S $1 $2 s.bin < all7.txt > /dev/null; ./blob U $1 $3 $4 u.bin < all7.txt > /dev/null; python3 "$HERE/crosscheck.py" all7.txt $1 $2 $3 $4 s.bin u.bin; done
echo "== soundness on real F_m-free graphs"
for nm in "10 6 7 10 3" "11 7 9 11 40" "11 8 10 11 150"; do set -- $nm; U=""; for j in $(seq 1 $1); do U="$U $((j*(j-1)/2))"; done
  DUMP=dump_m$2.txt ./gen $(($1+1)) $2 0 $U > /dev/null; python3 "$HERE/soundcheck.py" dump_m$2.txt $2 $3 $4 $5; done
python3 "$HERE/../exact/verify.py" "$HERE"/certs/*.txt
