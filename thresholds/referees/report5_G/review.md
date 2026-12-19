> Report of a separate AI referee session on REPORT5.md (small cells: §§7, 8, 10). File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report G on REPORT5.md (Sections 7, 8, 10; 4 and 5.1 as used by the small cells)

Date 2026-12-18. Fresh session, did not write the text. No network, no installs. Scratch and code: a folder outside this repository, cleared at session end.

## Outcome on item F1 of referee F (wrong inequality in Section 4.3, line 194)

**(a) The programs use the WRONG form.** "2x - x(t-x)" stands at three places: `verify5.py` lines 204 (`box`) and 253 (`split`),
`thirteen5.py` line 54 (`refine`). `twelve5.py`, `sparse5.py`, `bounds5.py`, `eight5.py` inherit it by importing `solve`.
The error is on the unsafe side: it makes independence of the attachments easier to conclude.

**(b) No cell changes.** Two reasons.
- *Proof.* The rule is applied only if the test holds for ALL x with floor((t-1)/2) <= x <= t. The wrong term is positive only for
  x = t-1 and x = t. At x = t-2 both forms agree and demand s > 2t-2-floor((t-1)/2). This already implies the correct demands at
  x = t-1 (s > 2t-2-floor(t/2)) and at x = t (s > t). So the two tests give the same verdict for every t >= 3 and every s.
- *Rerun.* I replaced the term by x - x(t-x)/2 (rounded up) in a scratch copy and reran `bounds5`, `twelve5`, `thirteen5`, `sparse5`,
  `verify5`: output identical line by line (all survivor lists, masks, caps). In the cells below between 0 and 342 single terms per
  cell change their value; no verdict does. So Q_6(6), Q_7(7..14), Q_6(10), Q_6(14) are unaffected.

Verdict: FIXABLE (one-line correction in the text and at three places in the code), no effect on any result.

## Verdict per cell

| cell | value | upper bound | lower bound: what I did | verdict | confidence |
|---|---:|---|---|---|---:|
| Q_6(6) | 16 | certain | direct search with my generator, no lemma | ACCEPT | 99.5% |
| Q_7(7) | 20 | certain | direct search with my generator, no lemma | ACCEPT | 99.5% |
| Q_7(8) | 22 | certain | complete own proof of the last cell (items 2-7 below) | ACCEPT | 99% |
| Q_7(9) | 25 | certain | same | ACCEPT | 98% |
| Q_7(10) | 29 | certain | same | ACCEPT | 98% |
| Q_7(11) | 32 | certain | same | ACCEPT | 98% |
| Q_7(12) | 34 | certain | same | ACCEPT | 98% |
| Q_7(13) | 39 | certain | same | ACCEPT | 98% |
| Q_6(10) | 26 | certain | same | ACCEPT | 98% |
| Q_6(14) | 38 | certain | clique and near-clique lists mine; the rest is the report's `solve`, read and tested | ACCEPT | 95% |
| Q_7(14) | 42 | certain | same as Q_6(14) | ACCEPT | 94% |

By padding with leaves, excluding the last cell before the claimed value excludes all earlier ones, so each value is exact.

## 1. Upper bounds

All eleven witnesses were rebuilt from `witness5.txt` as full graphs (subdivision, bridge or identification, K_{k+1}) with my own code
(`up/build.py`) and tested with my own search for a core of order exactly k+2 (`up/core.cpp`, validated on 1,350 random graphs against
brute force). Simple, correct orders and edge counts, saving exactly 6 or 7. None has a core of order k+2.
*Equivalence used:* for a (k+2)-set W and v in W the degrees of v in G[W] and in the complement H[W] add to k+1. So G[W] has maximum
degree at least k iff some v has degree at most 1 in H[W], iff H[W] does not have minimum degree at least 2.
For Q_6(6), Q_7(7), ..., Q_7(11) and Q_6(10) I also tested the defining property itself, on G, over every (k+2)-set (up to
51,915,526,432 sets). The upper bounds are certain.

## 2. Lower bounds: what I redid with my own code

**Generator** (`gen/ear2.cpp`, `gen/ear64.cpp`). It lists graphs of minimum degree at least 2 by adding cycles, ears, or a vertex of minimum
degree at least 3; the report's `fast5` adds one vertex of minimum degree at a time, so the two methods differ. Validation: 1, 3, 11, 62, 510,
7459, 197867 graphs on 3..9 vertices; 49 cells of the lab's exact tables (found at X, empty at X+1).

1. **k = 6 and 7 directly, no structural lemma, no table.** (22,42) for m = 8 and (27,54) for m = 9 are empty (1 s, 63 s). These two
   cells do not need Sections 4, 7, 8 at all. Extra: (24,45) for m = 8 is empty and (25,46) has 189 graphs, so the cell Q_7(6), open in
   the report, is 18.
2. **Section 8.3.** All six classes are empty at the stated (r, B). Also empty: cap 10 for m = 10, cap 5 for m = 12 and 13, and the classes
   m = 14, 15 (cap 5) and m = 16 (cap 4), which the report does not use. `fast5` and my
   generator agree on the exact maximum in 14 random classes (found at the maximum, excluded one above).
3. **Section 8.4.** Own implementation (knapsack over degree lists): the same caps at every order, final values 40, 52, 63, 71, 89, 98.
4. **Clique case** (Section 3.2, `roots5.py`). I listed all graphs with the required order, rank and girth, and tried every contracted vertex.
   Graphs at order N / N+1, none admissible: k=8 N=21: 2/114; k=10 N=25 (stage 6): 2/28; k=10 N=28: 10/487; k=14 N=37: 3/54; k=14 N=41:
   1/154; k=7 N=19: 48/3387. Also none at the last cell for k = 9, 11, 12, 13. No packing certificate is used.
5. **K_{k+1} minus 1 to k-2 edges.** Same lists at one rank higher: at most 2 graphs exist (k = 8, 10) and no contracted vertex is admissible.
6. **Core tables.** `profiles5`, `more5`, `extra5`, `dense5` (104 rows): my signature sets are equal in every row. The 20 filtered rows
   for k = 11: equal. The 8 rows for k = 12 and 37 rows for k = 13: no graph at all, as claimed.
7. **Own outer exclusion** (`gen/outer0.py`, `gen/outer2.py`) in place of `solve`: girth of the contraction, then a case split on the core orders of
   S, where every question "is there a graph on v vertices with e edges avoiding these orders" is answered by my generator. It has to
   exclude every (t,s) with s-t > h0, where h0 is the cap for which I searched the class of item 2. Result:

   | cell | pairs to exclude | h0 | left | class and growth used for s-t <= h0 |
   |---|---:|---:|---|---|
   | k=8, N=21 | 23 | 3 | clique only | (m,h,r,B) = (10,3,20,34), cap 63 < 64 |
   | k=9, N=24 | 36 | 3 | none | (11,3,20,32), 71 < 76 |
   | k=10, N=28 | 55 | 4 | clique only | (12,4,20,32), 89 < 90 |
   | k=10, N=25, stage 6 | 53 | 4 | clique only | (12,4,20,34), 85 < 86 |
   | k=11, N=31 | 71 | 5 | none | (13,5,20,31), 98 < 104 |
   | k=12, N=33 | 91 | 5 | none | (14,5,20,32), 117 < 118 |
   | k=13, N=38 | 117 | 5 | none | (15,5,20,31), 134 < 136 |

   The clique is excluded by item 4. So for these cells neither `solve` nor `third` nor the terminal-set tables are needed.
   For k = 14 the same run was started but not finished (stage 6: [the count is missing in the original here] of 129 pairs excluded, none open except the clique).

## 3. The report's argument read line by line

- *8.1 (excess cap).* `solve` enumerates every (t,s), 3 <= t <= m-1, t <= s <= C(t), and returns the pairs it cannot refute. I re-derived each
  rule of `box`, `recurse`, `branch`, `split`, `small`, `ccap`, `acap`, `third`, `refine` (contraction girth, the shrink count with its new
  ceil(x/2) term, forced orders, common-neighbour counts, the star contraction with girth ceil(g'/2), the interval bound of 7.3(2), the
  minimum-degree-three alternative with the seven-vertex core). All are correct except F1. Unresolved branches are kept, never dropped.
- *8.2.* `densecheck5` enumerates contractions by degree list; pruning by distances and by 2D or 2D+1 vertices is correct. Redundant now, by item 1.
- *8.3.* `fast5`: the envelopes L_i, U_i, the tie rule, the twin rule, the test `bad` and the degree-deficit bound are proved in the text and
  implemented as stated. Equal keys mean equal labelled graphs, so nothing is lost by hashing.
- *8.4.* Correct: the star count, the incidence inequality and the stop rule.
- *7.2, 7.3.* Recording leaves is sound: both branches of each split are searched, and a graph avoiding more orders also avoids fewer, so
  minimal masks suffice.
- *10.* `audit5` and `controls5` pass (the latter needs Python 3.10 or newer, as the text says). `witness5.txt` is reproduced byte for byte.
- All programs rerun from a clean copy: every printed number agrees with the text.

**Pruning rules tested on real graphs.** Edge caps against exact maxima for every set F at orders 3..9, with and without the profile tables:
508 sets, 0 violations. At orders 10..19: 105 random tests of `general`, 105 of `third`, 105 of `cb`, 35 of `bound`: 0 violations. `solve` itself in its three modes
(plain, `hostcap`, leaf recording) on real graphs without a core of order m, m = 7..13: 171 finished runs (63 more hit my time limit), 399 types
(t, s, orders of S) from 3,384 graphs, counted per mode: no real S was ever excluded, while about 4,900 other pairs were. For k = 14 the result of `solve` does not depend on the small-core tables at
stage 6 (the clique is the only survivor with the tables removed); at stage 7 it does, and I have recomputed those tables.

## 4. Cross-check with the exact tables (k <= 8, n <= 23)

I derived every threshold that the tables determine: Q_1..Q_8 for k = 2, 3, 4, 5; Q_1..Q_4 for k = 6; Q_1, Q_2 for k = 7; Q_1 for k = 8. All
equal the status table of the report, and every other claimed value lies beyond the range of the tables. No disagreement.

## 5. Issues

### FATAL
None.

### FIXABLE
- **F1 (referee F).** See the top. Correct the text and the three code lines.

### COSMETIC
- C1. The row Q_7(6) can be closed: the value is 18 (item 1 of Section 2).
- C2. Section 8.2 can be replaced by the two direct searches; the cells k = 6, 7 then need no structural lemma.
- C3. Section 8.1 should say that the last cell is tested with minimum degree two, and that `bounds5.py` uses degree three only at the first N.

## 6. Limits

- For Q_6(14) and Q_7(14) the lower bound still rests on `solve` (read, tested, not reproved) and on the lab's separate small-$k$ computation, which
  agrees but is not refereed.
- My screening uses the refereed order bounds for rank up to 7 and the report's rank 8 formula. For S = K_{k+1} and K_{k+1} minus a few edges my lists
  replace these bounds.
- I did not check the large-k parts, Section 9, or the attainment rows for k outside the cells above.
- I knew the claimed values and had read the report's programs before writing mine. The generator and its method are my own.

## 7. Files (scratch, cleared at session end, not shipped)

`up/` witnesses and core finder. `gen/`: `ear2.cpp`, `ear64.cpp` generator; `sig.cpp`, `prof.py`, `filt.py` core tables; `grow.py` Section 8.4; `clique.py`,
`near.py`; `outer0.py`, `outer2.py` with logs `o*.log`; `class_big.log`. `pkg/` clean rerun, `pkg2/` rerun with F1 corrected, `pkg*/tst_*.py` soundness tests.
`tabcheck.py` Section 4. To keep the second proof, copy `gen/*.cpp`, `gen/*.py` next to the report.
