#!/bin/bash
PY=python3; HERE=$(cd "$(dirname "$0")" && pwd)   # run from a scratch dir that holds ./anneal
for r in 4 5 6 7 8 9 10 11 12; do for n in $(seq $((r+1)) 15); do
  tab=$(cd "$HERE/../uniform3" && $PY -c "import dich; print(dich.ex($n,$r))" 2>&1 | tail -1)
  f=$(./anneal $n $r 3 $((n*31+r)))
  flag=""; [ "$f" -gt "$tab" ] 2>/dev/null && flag="TABLE-VIOLATED"; [ "$f" -lt "$tab" ] 2>/dev/null && flag="(search below table)"
  echo "n=$n r=$r table=$tab search=$f $flag"
done; done
