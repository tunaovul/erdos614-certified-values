# Erdős #614 — fifth and sixth thresholds at k = 7 (m = 9)

> Written on 2026-12-18 before the referee sessions; only file names were adapted to this repository. Words like "unreviewed" describe the state at that time. Referee report: [x22_25_9](../referees/x22_25_9/review.md). It accepted the result and re-proved the four cells with its own code. `girth19.log` and `girth20.log` (about 4 MB each) are not shipped; `run.sh` regenerates them.

## Summary

1. **X(22,9) = 46, X(23,9) = 47, X(24,9) = 49, X(25,9) = 50**, so the savings at N = 14, 15, 16, 17 are 4, 4, 5, 5. Status: PROVED, computer-assisted, not yet refereed.
2. **Q_5(7) = 16 = H_5(7).** Saving 5 is impossible at N = 15 (no 48-edge graph on 23 vertices) and attained at N = 16.
3. **Q_6(7) = 18, not 3k − 5 = 16.** Saving 6 is impossible at N = 16 and N = 17 and attained at N = 18 (REPORT3 §8.2; an explicit 52-edge graph on 26 vertices is re-verified here over all 9-subsets). This is a certified failure of the formula H_6 = 3k − 5 at k = 7.
4. Method: the same split as for X(21,9). A complete or near-complete 8-core is handled by enumerating girth-7 contractions; all other 7- and 8-cores are shown to be sparse; the resulting hereditary class is searched exhaustively. New ingredient: exact maxima X_F(u) for the outside part replace the table and interval bounds.
5. Open: whether the saving at N = 18 is exactly 6 (X(26,9) = 52 or 53). The extra run for that cell was stopped unfinished (section 5). Q_6(7) = 18 does not depend on it.

Reproduction (5.5 minutes, run once end to end from a clean copy; no network):

```sh
bash thresholds/x22_25_9/run.sh     # ends with: ALL CHECKS PASSED
```

Notation as in `x21_9/PROOF.md`: N = v − 8, a core S of order t is closed if every outside vertex has at most one neighbour in S, U is the outside, u = v − t, s = e(S), b = e(U), l = number of attached outside vertices, p = C(t) − s.

## 1. Inputs

* X(j,9) for j ≤ 19 (table of `materials/exact_1.md`), X(20,9) = 43 (REPORT2 §8), X(21,9) = 44 (`x21_9/PROOF.md`, refereed). They are used for minimum degree 2 and as cutoffs of the class searches. Each later cell uses the cells proved before it.
* The lifting step of REPORT2 §2.4 (a short cycle in the contraction of a closed core with the growth property gives a 9-core). The growth property itself is re-verified for all 948 graphs concerned (`chk_inputs.py`).
* The generator `exact.c` and its extension `class.c` (soundness argument in `x21_9/PROOF.md` §2.3; the cap rule now covers orders 3..8, with cap −1 meaning "no core of this order").
* Not used: the rank bounds of REPORT3 §3, the table bounds P for orders below 9, the interval test.

## 2. Computed tables — COMPUTED (exhaustive, self-contained chains)

**Girth at least 7.** ex7(n) = maximum number of edges. Each run uses only maxima from earlier runs (n ≤ 6 is a forest) and E = previous maximum + 1, which a leaf attains.

| n | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ex7(n) | 7 | 8 | 9 | 11 | 12 | 14 | 15 | 17 | 18 | 20 | 22 | 23 | 25 | 27 |

**X_F(n)** = maximum number of edges on n vertices with no core of order in F ∪ {9}, for the 15 nonempty F ⊆ {3,4,5,6}, n ≤ 19 (`xf/F*.txt`). For n ≤ 8 all values agree with a direct filter over the complete list of graphs (`chk_inputs.py`). Example: X_{3,4,5}(15) = 19 (the old interval bound gave 28).

## 3. Upper bound for one cell (v, E) — PROVED (computer-assisted)

Suppose H has v vertices, no 9-core and at least E edges, where E − 1 > X(v − 1, 9). Delete edges down to exactly E. Minimum degree is at least 2, since deleting a vertex of degree at most 1 leaves more than X(v − 1, 9) edges.

**Step 1: an 8-core with s ≥ 19 (p ≤ 9).** It is closed. Its contraction is a simple graph on v − 7 vertices with E − 28 + p edges and girth at least 7; if p ≤ 5 every cycle through the contracted vertex z has length at least 8. If E − 28 > ex7(v − 7) this is impossible. If E − 28 = ex7(v − 7), then p = 0, S = K_8, and the contraction is one of the listed extremal graphs with z on no 7-cycle. H is then determined by this graph, z, and the assignment of the neighbours of z to clique vertices. All such H are built (`buildK8.py`, all set partitions) and tested over all 9-subsets (`verify9.c`).

**Step 2: a closed 7-core with s ≥ 14 (p ≤ 7).** Its contraction has v − 6 vertices, girth at least 7 and at least E − 21 edges, more than ex7(v − 6).

**Step 3: sparse closed cores.** For every graph S with minimum degree 2 on t = 8 or 7 vertices with p > 2t − 7 and every l, with b = E − s − l:
1. b ≤ X_F(u), F = {9 − i : i a core order of S, 9 − i ≥ 3} (for F empty, X(u,9));
2. if every mark pair has a supporting 7-set: l ≤ b ≤ C(u) − C(l);
3. if also every mark pair has a supporting 6-set: 2l ≤ u.
Let c8 and c7 be the largest surviving s. If steps 1 and 2 exclude dense cores, every 8-core has at most c8 edges and every 7-core at most max(c7, c8 − 2) (a non-closed 7-core extends to an 8-core with 2 more edges).

**Step 4.** Exhaustive search of the hereditary class "no 9-core, 7-cores ≤ CAP7 edges, 8-cores ≤ CAP8 edges" on v vertices with at least E edges, cutoffs U_j = X(j,9).

| cell (v, E) | step 1 | step 2 | surviving (t, s) | caps (7, 8) | step 4 | result |
|---|---|---|---|---|---|---|
| (22, 47) | needs 19 > ex7(15) = 18 | 26 > 20 | (7,7), (8,8) | 7, 8 | none | X(22,9) ≤ 46 |
| (23, 48) | 20 = ex7(16); none of the 86 labelled extremal graphs has a vertex on no 7-cycle | 27 > 22 | (7,7), (8,8), (8,9) | 7, 9 | none | X(23,9) ≤ 47 |
| (24, 50) | 22 = ex7(17); none of 13 has such a vertex | 29 > 23 | (7,7), (8,8..10) | 8, 10 | none | X(24,9) ≤ 49 |
| (25, 51) | 23 = ex7(18); 211 of 1237 have such a vertex; all 598 graphs K_8 + G contain a 9-core | 30 > 25 | (7,7..8), (8,8..10) | 8, 10 | none | X(25,9) ≤ 50 |

Logs: `class_<v>_<E>.log`, `girth<n>.log`. X(22,9) ≤ 46 was already in REPORT3 §7.1; it is re-proved here as a check of the method.

Positive controls of step 1: the same routine run one edge lower finds real graphs, 43 of 538 candidates at (22, 46), 1476 of 16411 at (23, 47) and 100 of 3958 at (24, 49), all confirmed over all 9-subsets.

## 4. Lower bounds — PROVED (explicit graphs, all 9-subsets checked)

`certs.txt` holds graphs with (v, e) = (22, 46), (23, 47), (24, 49), (26, 52); `verify9.c` checks all C(v,9) subsets (up to 3,124,550). X(25,9) ≥ 50 by a leaf on the 49-edge graph. Savings are monotone in N (leaf), so:

| N | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|
| v | 21 | 22 | 23 | 24 | 25 | 26 |
| X(v,9) | 44 | 46 | 47 | 49 | 50 | ≥ 52 |
| saving | 3 | 4 | 4 | 5 | 5 | ≥ 6 |

Hence Q_4(7) = 14, Q_5(7) = 16, Q_6(7) = 18.

## 5. Extra cell (26, 53)

UNDECIDED. Whether the saving at N = 18 is exactly 6, that is whether X(26,9) = 52 or 53.

* Steps 1 and 2 pass at (26, 53): step 1 needs 25 = ex7(19) edges and none of the 346 labelled extremal graphs has a vertex on no 7-cycle; step 2 needs 32 > ex7(20) = 27.
* Step 3 leaves (t, s) = (7, 7..8) and (8, 8..10, 12, 14), so the caps are only 12 and 14.
* The step-4 search with these caps did not finish in 12 minutes and was stopped. Nothing is claimed for this cell. `bash run.sh extra` reruns it.

## 6. Limits

* Not refereed. A referee should look first at: step 1 when E − 28 = ex7(v − 7) (that p = 0 is forced and that the list of final graphs in `girth<n>.log` contains every extremal graph); the exact bound X_F in condition 1 (cap −1 in `capviol`); the order of the cells (each uses the previous value for minimum degree 2).
* The step-4 runs use X(j,9) cutoffs from the table and from the earlier cells; no self-contained chain was run for these classes.
* Only k = 7 is treated. The method needs complete lists of graphs on k and k + 1 vertices, so it does not extend as is beyond k = 8 or 9.

## 7. Files

`thresholds/x22_25_9/`: `run.sh`, `cell.py` (one cell), `gstage1.py` (step 3), `buildK8.py`, `zcheck.py`, `verify9.c` (independent 9-subset check), `xf.py` (X_F chains), `chk_inputs.py`, `class.c`, `stage1_lib.py`, `av2.py`, `certs.txt`, logs.
