set -e
./blob3 S 11 10 0 0-45 s10.t < all10.txt
for t in 3 4 5 6 7; do nu=$((t+1)); ./blob3 U 11 $nu 0 1 0-$((nu*(nu-1)/2)) v$nu.t < all9.txt > /dev/null; echo -n "BAND(11,$t) unpruned: "; ./blob3 C 999 s10.t -- v$nu.t | grep RESULT | sed 's/.*pairs = \([0-9-]*\).*/\1/'; done
./blob3 U 11 9 0 2 0-36 v9b.t < all9.txt > /dev/null; echo -n "BDRY(11) unpruned: "; ./blob3 C 999 s10.t -- v9b.t | grep RESULT | sed 's/.*pairs = \([0-9-]*\).*/\1/'
