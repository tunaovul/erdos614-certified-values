# Erdős #614 — the cell X(21,9)

> File names were adapted to this repository. Referee report: [x21_9](../referees/x21_9/review.md).

## Summary

1. Answer: **X(21,9) = 44.** No graph on 21 vertices with 45 edges avoids a core of order 9.
2. Status: **PROVED, computer-assisted; refereed (ACCEPT, `referees/x21_9/review.md`).** It rests on the refereed inputs of REPORT2 (a few table cells, X(20,9) = 43, the contraction lemma) and on the existing exhaustive generator `exact.c`.
3. Method: the §8 split on a closed core of order 7 or 8 shows that such cores are sparse (at most 9 and 11 edges). That property is hereditary, and an exhaustive search over all graphs with it finds at most 34 edges on 21 vertices.
4. A second route with much weaker caps (16 and 18 edges), which needs only the near-complete-core argument and no table bound in stage 1, also ends in "none".
5. Consequence for the fourth threshold at k = 7: the saving at q = 13 is 3, so the first saving of 4 is at q = H_4 = 14. No construction search was needed; none was run.

Reproduction (about 7 minutes, no network, needs a C compiler and python3):

```sh
bash thresholds/x21_9/run.sh        # ends with: ALL CHECKS PASSED: X(21,9) <= 44
bash thresholds/x21_9/run.sh full   # also reruns the second route (5 more minutes)
```

Notation follows `REPORT2.md`: m = 9, N = 13, E = C(8) + 13 + 4 = 45, a core is a nonempty set inducing minimum degree at least 2, a core S is closed if every outside vertex has at most one neighbour in S, U is the outside of S, s = e(S), b = e(U), l = number of outside vertices with a neighbour in S, t = |S|, u = 21 − t.

## 1. Lower bound — PROVED (known)

X(21,9) ≥ X(20,9) + 1 = 44: add a leaf to an extremal graph on 20 vertices. A leaf is in no core.

## 2. Upper bound — PROVED (computer-assisted)

Suppose H has 21 vertices, no 9-core and at least 45 edges. Delete edges until there are exactly 45. This keeps avoidance.

**Minimum degree.** Deleting a vertex of degree at most 1 leaves at least 44 > X(20,9) = 43 edges, so the minimum degree is at least 2. A vertex of degree exactly 2 is *not* a contradiction (it leaves 43 = X(20,9)), so unlike §8 we do not get minimum degree 3. The proof below uses only minimum degree 2, and uses it in one place (b ≥ l in 2.2).

### 2.1. Near-complete closed cores (s ≥ C(t) − (2t − 7))

Let S be a closed core of order t = 8 or 7 with p = C(t) − s ≤ 2t − 7 missing edges. By §2.4 of REPORT2 the contraction of S has girth at least 7, and if t = 8 and p ≤ 5 every cycle through the contracted vertex z has length at least 8. `stage1.py` re-verifies the growth lemma behind this for every one of the 812 + 136 graphs concerned (cores of all orders 3..t, all mark pairs at sizes 4..t−1, and at size 3 when p ≤ t − 3), so only the short lifting argument of §2.4 is taken from the report.

* t = 8: the contraction is a simple graph on 14 vertices with 45 − s = 17 + p edges. Exhaustive generation (`girth14.log`) shows that a graph of girth at least 7 on 14 vertices has at most 17 edges, and that in each 17-edge one every vertex lies on a 7-cycle. So p = 0, and then z lies on a 7-cycle, contradicting length at least 8. (This agrees with the hand argument: rank 5 is impossible, rank 4 forces a spanning subdivision of K_{3,3} of total length 17, and the parity count of §7.2 needs length 18 once one path is on no 7-cycle.)
* t = 7: the contraction has 15 vertices and at least 45 − 21 = 24 edges, but girth at least 7 on 15 vertices allows at most 18 (`girth15.log`).

The two girth runs are exhaustive only if the cutoffs U_j passed to the generator are true upper bounds for girth at least 7 on j vertices. They are U_1..U_13 = 0 1 2 3 4 5 7 8 9 11 12 14 16 and U_14 = 17 (second run), justified as follows with the rank bounds (5) of REPORT2: j ≤ 6 is a forest; j = 7..9 has rank at most 1 because 9 < A_2 = 10; j = 10, 11 has rank at most 2 because 11 < A_3 = 12; j = 12 has rank at most 3 because 12 < A_4 = 13; j = 13 by deleting a vertex of degree at most 2 (13 < M(7) = 22), giving 14 + 2; and U_14 = 17 is the output of the first run. The referee's cutoff-free enumeration gives the true maxima 7, 8, 9, 11, 12, 14, 15, 17, 18 for j = 7..15, so every U_j is valid (U_13 = 16 is not tight). A self-contained chain that needs no rank bound (each run uses only maxima found by earlier runs) is in `thresholds/x22_25_9/run.sh` and gives the same values.

So every 8-core has at most 18 edges (every 8-core is closed, since adding a vertex would give a 9-core) and every closed 7-core has at most 13.

### 2.2. Sparse closed cores

Take every graph S on t = 8 or 7 vertices with minimum degree at least 2 and p > 2t − 7 (6647 and 374 isomorphism types, from a complete list of the 12346 and 1044 graphs on 8 and 7 vertices), and every l in 0..u, with b = 45 − s − l. The following are necessary:

1. For each core order i of S, U has no core of order 9 − i ≥ 3, so b ≤ P(u, 9 − i) (table bounds of REPORT2 §2.5, here only orders 3..6 at u = 13, 14) and the interval test of §5.2 must not reject (u, b) with these orders and 9 forbidden.
2. If every pair of marks is supported by a 7-set of S (always true for t = 7, where the 7-set is S), no two attached vertices are adjacent. Then each attached vertex has a neighbour among the unattached ones (minimum degree 2), so l ≤ b ≤ C(u) − C(l).
3. If in addition every pair of marks is supported by a 6-set, no two attached vertices have a common neighbour in U, so 2l ≤ u.

Result (`stage1.py`): survivors exist only for (t, s) = (8, 8..11) and (7, 7..9). Hence every 8-core has at most 11 edges and every closed 7-core at most 9. A 7-core that is not closed extends to an 8-core with at least 2 more edges, so it also has at most 9.

**Property F.** In H every 8-core has at most 11 edges and every 7-core at most 9 edges, and there is no 9-core.

### 2.3. Exhaustive search in the class F

F is inherited by induced subgraphs. `class.c` is `exact.c` (vertex extension by a minimum-degree vertex, canonical forms, feasibility table) with one extra rejection rule: a child is dropped if a 7- or 8-set containing the new vertex induces a core with more than 9 or 11 edges. **Why the search is exhaustive.** (i) The rule rejects a child only after exhibiting a set containing the new vertex, of size 7 or 8, with all induced degrees at least 2 and more than 9 or 11 edges (function `capviol`), so every rejected graph is certainly outside F; a rule that missed violations would only enlarge the searched class and could not make the upper bound wrong. (ii) The generator removes isomorphic copies by comparing stored canonical keys, not by canonical augmentation, so the only property it needs of the class is that G − v is in the class whenever G is. F is defined by conditions on induced subgraphs on fixed vertex sets, so this holds. Every graph with property F on n vertices therefore arises from one on n − 1 vertices by adding back a vertex of minimum degree, which is the extension the generator performs. (iii) The feasibility table is sound whenever each cutoff U_j is a true upper bound for the class on j vertices: in the chain U_j = g(j) from earlier runs, in the direct runs U_j = X(j,9), valid because the class is 9-core-free.

Let g(n) be the maximum number of edges of a graph on n vertices with property F. The chain `cchain.py` computes g from scratch, each run using only the values proved by the earlier runs:

| n | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| g(n) | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 23 | 24 | 25 | 27 | 28 | 30 | 31 | 33 | 34 |

Since g(21) = 34 < 45, H does not exist. The margin is large: already g(20) = 33 < 41 ≤ e(H − v) for a vertex v of minimum degree (at most 4). A separate single run with the weaker bounds U_j = X(j,9) (`direct21.log`, 0.2 s) also reports no graph with property F on 21 vertices and at least 45 edges.

### 2.4. Second route, independent of 2.2

With caps 16 (7-cores) and 18 (8-cores) the property follows from 2.1 alone: an 8-core has at most 18 edges, a closed 7-core at most 13, and a non-closed 7-core with at least 17 edges would give an 8-core with at least 19. The run `CAP7=16 CAP8=18 ./class 21 9 45 U_1..U_20` with U_j = X(j,9) (table values for j ≤ 19 and 43 at j = 20) ends with "NONE" after 258 s (`direct21_16_18.log`). This route uses no table bound and none of conditions 1–3 in stage 1 (it does use the mark coverage of dense cores through the growth lemma); it uses the X(j,9) table as search cutoffs. It does not need X(20,9) = 43: it never uses minimum degree, and the referee reran it with U_20 = 45 (which follows from X(19,9) = 41 by averaging) with the same outcome.

## 3. What was checked about the tools

* `class.c` with the cap rule switched off reproduces X(15,9) = 36.
* Every one of the 4346 children rejected by the cap rule in the n = 15 run was re-checked in Python to contain a violating core (`chk_bad.py`), so the rule does not remove graphs with property F there.
* g(2..8) agree with a direct filter over the complete list of graphs on at most 8 vertices (`chk_small.py`).
* Positive control for the stage-1 conditions (`control.py`): the known 46-edge graph on 22 vertices (K_8, a bridge, K_{3,3} subdivided with path lengths 1,2,2 / 2,2,2 / 2,2,2) was checked to have no 9-core over all C(22,9) = 497,420 subsets, and none of its 9 closed sparse 7- and 8-cores is rejected by conditions 1–3 run at (22, 46).
* The complete list of small graphs has the known counts 1044 and 12346.

## 4. Dependencies and limits

* Inputs taken as given: REPORT2 §2.4 (lifting step), §2.5 table bounds P(13..14, 4..6) and the interval test of §5.2, X(20,9) = 43 (for minimum degree 2, and as a cutoff in the direct runs), and the soundness of `exact.c` (documented in `materials/exact_1.md`).
* The self-contained chain of 2.3 does not use the X table; the second route does not use 2.2. The two share 2.1 and the generator.
* Not done: a heuristic construction search (item 3 of the task). The exhaustive result made it unnecessary, and the only searches run are exhaustive.
* Refereed by a fresh session: `referees/x21_9/review.md` (ACCEPT; its text fixes F1, F2 and remarks C1, C3 are incorporated above).

## 5. Files

`thresholds/x21_9/`: `run.sh` (everything), `stage1.py`, `stage1_lib.py`, `control.py`, `class.c`, `cchain.py`, `chk_bad.py`, `chk_small.py`, `av2.py` (copy of `verify2.py` with the table path changed and its main disabled), logs `clogs/n2..n21.log`, `direct21.log`, `direct21_16_18.log`, `girth14.log`, `girth15.log`, `run.out`. `screen.py` and `small.py` are the exploratory first passes (the §8 interval screening at (21,45): no maximum core of order below 7 survives) and are not part of the proof.
