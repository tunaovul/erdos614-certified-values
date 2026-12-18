# q56: shipped as a dependency only

`../q7/ep2/s7.py` imports `s56.py`, so it has to be here. Run on its own, `s56.py` also prints results about the
fifth threshold for $14 \le k \le 20$ and the sixth for $k = 18$ and $20 \le k \le 27$. **No referee has checked those
results and we do not claim them.** `run56.log` is that output; `control56.py` and `control56.log` are controls which
check that the program does not exclude graphs that exist.

Where this matters: `s7.py` uses these results as input for a few small cells of the seventh threshold. They are
listed as conditional in THRESHOLDS.md (Section 3.9), and `../q7/ep2/s7_inputs.py` runs the same computation without
them.
