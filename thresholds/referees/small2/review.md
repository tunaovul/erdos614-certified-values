> Report of a separate AI referee session on the lab's `small2` computation (fifth to seventh thresholds at every small $k$). File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report on the lab's `small2` computation (fifth to seventh thresholds at every small $k$)

Date 2026-12-18. I did not write the text or the code. My code and logs are in a folder outside this repository. Nothing else was
modified. The values in `REPORT5.md` were not used as evidence anywhere below.

## Verdict

**ACCEPT, relative to the refereed inputs. No FATAL issue. One FIXABLE gap, in section 5 only (k = 12), which I closed by
running the missing case. A few COSMETIC points.**

| Cells | Status in the text | Finding | Confidence |
|---|---|---|---|
| Q_5, Q_6, Q_7 for k = 2..5 | exact tables | confirmed by my own direct search, no table used | 99% |
| Q_5(6), Q_6(6), Q_7(6) = 14, 16, 18 | COMPUTED-D | confirmed by my own direct search, both directions | 99% |
| Q_7(7) = 20; X(26,9), X(27,9), X(28,9) = 52, 53, 55 | COMPUTED-D | confirmed the same way | 99% |
| Q_5(8) = 18, Q_6(8) = 19 | COMPUTED-D | confirmed the same way | 99% |
| Q_7(8) = 22 | CONDITIONAL | correct | 95% given the inputs |
| k = 9..13, j = 5, 6, 7 | CONDITIONAL | correct | 94% given the inputs |
| k = 14..23, 25, 27, the new cells | CONDITIONAL | correct | 93% given the inputs |
| the exceptions at (6,7), (6,10), (6,14), (7,7), (7,8), (7,10), (7,14) | section 2 | confirmed, rank 6 by two different methods | 98% |
| saving exactly 7 at Q_7, k = 6, 7 | COMPUTED-D | confirmed | 99% |
| saving exactly 7 at Q_7, the other listed k | CONDITIONAL | correct; k = 12 needs the fix F1 | 92% given the inputs |
| saving at Q_7(13) | open | still open, the text says so | |

"Inputs" are the ones listed in section 4.2 of the text. I did not referee them again.

## 1. The direct searches (focus 1)

**The reduction is complete.** I re-derived it. Write x = e - v.
- Peeling vertices of degree at most 1 does not lower x.
- If no component is a cycle and the minimum degree is 2, deleting a vertex of degree 2 and peeling removes a path with both
  ends attached, or a cycle with a tail; x drops by exactly 1. No vertex of degree 0 is peeled, since that would need a cycle
  component.
- If the minimum degree is d >= 3, deleting such a vertex leaves minimum degree at least d - 1 >= 2, and x drops by d - 1.

**The pruning is proved.** The table `feas` uses only these steps, d*n <= 2e, and the averaging bound for the longest ear:
at most 2x branch vertices and 3x threads, so some thread has at least (n - 2x)/(3x) inner vertices. The test for a forbidden core
looks only at cores that contain the new vertices, which is enough because the parent is already clean. With h = 99 the cap on
e(S) never acts at these orders. Duplicates are removed by comparing full adjacency codes, so two different graphs cannot
be merged.

**My own program** (`mygen.cpp`) uses the same peeling fact, but another core test, another canonical form and no "largest ear" rule.

| m | cells found empty | level counts |
|---|---|---|
| 8 | (21,41), (22,42), (23,44), **(24,45)** | identical to the author's logs |
| 9 | (23,48), (25,51), (26,53), (27,54), (28,56) | identical |
| 10 | (26,58), (27,60) | identical |

("Level counts" = number of graphs for every order and every excess, 106 to 247 numbers per cell; `cmp.py`.)

At the threshold my program finds a graph with 25 vertices, 46 edges and no 8-core, so Q_7(6) = 18 is reproduced in both
directions. The author's 189 graphs also pass my checker. For k = 2..5 and for Q_5(6), Q_6(6) I ran the cell below the threshold
(empty) and the cell at it (graph found): all agree with the table.

## 2. kill.py and the class searches (focus 2)

**Rules, re-derived one by one. All correct.**
- *Rule 1.* My own enumeration and signature code gives the same tables for orders 4 to 9 (197,867 graphs at order 9). Order 10 was not
  recomputed; the count 9,808,968 is the one I know.
- *Rule 2.* Correct. e - floor(2e/v) is nondecreasing in e, so lowering the bound step by step is valid.
- *Rule 3.* Correct. If a core of order below r exists, the largest order t below r makes t+1..r missing, so T is closed. A cycle of
  length c through the contracted vertex gives a core of order t+c-1, a cycle off it one of order t+c. Hence girth at least r-t+1.
- *Rule 4.* Correct. A cycle of length g through the contracted vertex uses g-1 outside vertices and completes a supported set of size
  r-g+1 to a core of order r. A cycle off it is excluded when g <= r-t, g = r, or r-g is a core order of T. The code asks for
  exactly this. The shrink lemma is stated for r-t = 1, 2, but its proof works for every r-t, which is how it is used here.
- *Rule 5.* Correct. Attached vertices are independent, so each edge of a contracted cycle has at most one end at an attached vertex and the
  lift has length at most 2c. Girth at least 5 excludes double edges.
- *Rule 6.* Correct, the case split is exhaustive.
- *Attachment bounds in `lmax`.* Correct. The one for "no common neighbour, not independent" is not in the text (C2).
- *Deletion tests for d = 1, 2.* No exception among the signatures of orders 5 to 10; for larger orders this is REPORT3 section 4.2.

**Tests on real graphs (my builders and my lists). No graph was wrongly excluded.**

| Test | Size | Wrong |
|---|---|---|
| the pair (t,s), and the node with the true core structure: near-extremal and class graphs (m = 9..13), random graphs with gaps | 748 + 261 graphs, 1,574 cores | 0 |
| bounds K and B on their pieces and sub-cores | 12,408 bounds, 3,660 attained | 0 |
| rules 3 and 4 directly: girth, independence, common neighbours, outside edges | 2,218 triples; girth raised in 1,028, claimed girth attained in 412 | 0 |
| the true pair must survive the screening of `cells.py` | 50 types, 43 of them not a clique | 0 |
| the pair of K_(k+1) at thresholds 4 to 7 and the next two N, k = 7..27 | 252 cells | 0 |

Power: I planted 14 errors. Nine were caught by the whole-graph test in runs of 12 to 14 seconds. Five were not: two overstate a girth by 1
(the direct test would show that: the claimed girth is attained in 412 cases, 61 of them without any raise), two forbid one core order too many
in the outside graph, one weakens the d = 1 test (checked exhaustively up to order 10 instead). So the tests alone are not decisive; the
hand proofs carry the rules.

**Coverage.** `cells.py` and `run_kill.sh` rerun in my scratch folder: the survivor lists are byte-identical and the output is the same
as the quoted log. No pair falls between the two stages: at k = 14 and 15, j = 7, the second stage skips h <= 4 without a class
search, but the smallest surviving h there is 5 and 6.

**Class searches.** Repeated with my generator and an excess cap; all empty:
(30,64) h<=7, (34,76) h<=6, (36,86) h<=5, (39,90) h<=5, (43,104) h<=5, (46,118) h<=4, (52,136) h<=4, (27,60) h<=5, and for section 5
(31,66) h<=6, (35,78) h<=5, (40,92) h<=4, (44,106) h<=4.

**A check of kill.py from outside.** Pairs that the text excludes only with `kill.py` can be confirmed by a class search with a larger
cap, which uses none of its rules. All of these classes are empty in my search:

| (j,k) | class | pairs confirmed |
|---|---|---|
| (5,9) | (30,70), h<=8 | 10 of 15 |
| (5,10) | (33,82), h<=7 | 4 of 12 |
| (6,9) | (31,72), h<=8 | 12 of 19 |
| (7,9) | (34,76), h<=7 | 3 of the 23 with h>6 |

*[The original file has an unfilled placeholder after this table.]*

## 3. Constructions (focus 3)

My checker works top-down (delete or keep a vertex, then peel); it agrees with brute force on 589 random graphs.
- All 22 graphs of `witness.txt`: no core of order k+2, right counts.
- All constructions for k = 7..29 and j = 5, 6, 7, rebuilt from the published length rows (68 graphs; (6,7) is in `witness.txt`): right order,
  rank, girth, no (k+2)-cycle, root condition. The 31 whole graphs with at most 64 vertices were also searched: no core of order k+2.
- This includes Q_6(10) <= 26, Q_6(14) <= 38 and the four shifted rank-7 cells.

## 4. Section 2 (focus 4)

The lists are complete.
- My generator in girth mode gives the same numbers: 13/276, 0/3, 148/3942, 2/28, 3/54, 48/3387, 2/114, 10/487, 1/154.
- For rank 6 I used a second method with no ear step: all 388 cubic multigraphs on 10 vertices with integer lengths at least 0, solved by
  linear programming bounds (floating point) and branching. Same numbers: 0, 2, 28 at girth 10; 0, 3, 148 at girth 7; 0, 3, 54 at girth 14.
- The admissibility conditions are necessary. I re-derived them: in K_(k+1) with two marks every set size from 3 up is supported, size 2 only for
  different marks, size 1 only for equal marks. My own test finds no admissible graph at the seven exceptional cells and some at the next N.
- The side runs (smaller order, higher excess, K_(k+1) minus p >= 1 edges) are also confirmed.

## 5. Section 5 (focus 5)

- k = 6: (25,47) is covered by the search for (25,46), whose last level contains only excess 21. k = 7: (28,56) is empty in my run.
- k = 8, 9, 10, 11, 14: the clique lists for saving 8 are confirmed, all impossible.
- **k = 12: gap, see F1.**
- k = 13 is correctly left open.

## 6. Issues

**FATAL:** none.

**FIXABLE**
- **F1 (section 5, k = 12).** `jump7b.out` says "k=12 N=34 ... clique-open True": the rank bounds do not exclude S = K_13 at
  (N, saving) = (34, 8). `clique.py 8 12 34` was never run; `clique_jump.out` has only k = 7, 8, 9, 10, 11, 14. So the claim at k = 12 was not proved
  as written. I ran the case: no graph of girth at least 12 with order at most 33 and e - v >= 7, none with order at most 35 and e - v >= 9;
  at order 34 none, at order 35 exactly one with e - v = 7, and it has no admissible root. So the claim is true. Run
  `clique.py 8 12 34` and add the log. Q_7(12) = 34 is not affected.

**COSMETIC**
- C1. The header of `kill.py` points to section 3 for the proofs; they are in 4.3.
- C2. Section 4.3 omits one rule used in `lmax`: without independence but with no common neighbours, b <= B(u-l) + (u-l) + l/2. It is correct:
  each outside vertex sees at most one attached vertex, and the attached vertices span a matching.
- C3. Section 5 uses Q_7(k) at the same order m (for N <= Q_7 - 1). This is legitimate, but section 4.2 says "only at smaller orders".
- C4. Say that the shrink lemma is used for every r-t, not only 1 and 2 as in its original statement.
- C5. Section 4.2, item 2: say that the pairs left at (7,14) and (7,15) start at h = 5 and 6, so no class search is needed.

## 7. What I did not check

The band theorem, REPORT2, REPORT3, Theorem H, the refereed programs q56 and q7, and the cells marked R. The signature table at order 10.
The comparison with REPORT5 (section 6 of the text) and its small searches. I have no second program for the second stage at k >= 11: there the result
rests on the hand check of the rules, the tests above, and the author's code.
