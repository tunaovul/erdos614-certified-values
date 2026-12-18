> Report of a separate AI referee session on q7/PROOF.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report on q7/PROOF.md (Erdős #614, seventh threshold)

Date 2026-12-18. Reviewed: `q7/PROOF.md` and `thresholds/q7/` (`q7/ep2/` ignored). Reviewer: fresh session, did not write the note. No network, no installs. All referee code and outputs are in `thresholds/referees/q7/`; nothing else was modified.

## Verdict

**ACCEPT with corrections. No FATAL issue.** Two FIXABLE points, seven COSMETIC ones.

- Section 1 (kernels, order formula for all g, designated vertex, rank 8): confirmed, and in fact stronger than the note says. Every lower bound in 1.2 to 1.4 now has an exact integer certificate on my side; none of them rests on a floating-point MILP optimum.
- Section 2 (constructions): confirmed for every k in the claimed set up to k = 80 by whole-graph core counts, plus the progression test for all larger k, plus literal brute force at k = 7, 8, 9, 10. The negative results at k = 7, 8, 10, 14 were reproduced with a different MILP formulation.
- Section 3.1 and 3.2 (upper bound for k >= 656): every changed constant re-derived; the argument goes through. It stays CONDITIONAL on REPORT2/REPORT3, but REPORT3 section 5 was in fact refereed (review E, accept), so the status is better than the note states.
- Section 4, first bullet (structure of extremal graphs forced up to H_7): not established as written (F1).

Confidence:
- (a) Q_7 <= H_7 for k = 9, 11, 12, 13 and all k >= 15: **97%**.
- (b) minimum order of rank 7 and girth >= g equals H_7(g) for all g >= 7: **96%**.
- (c) Q_7 = H_7 (and saving 6 on [H_6, H_7)) for k >= 656: **85%**. Given REPORT2 and REPORT3 as correct: 95%. The gap is the unrefereed-by-Lean chain REPORT2 -> REPORT3 stages 4 to 6, not anything new in q7/PROOF.md.

## Issues

### FATAL
None.

### FIXABLE

**F1. Section 4, bullet 1, and the status-table row "clique-plus-sparse forced up to H_7 for m >= 658".** Section 3.2 is run on a hypothetical counterexample: one edge more than the claimed maximum, and minimum degree 2 (3 at the jump) on the vertices attached to S. The step l <= u/2 uses that degree condition. An extremal graph has one edge fewer and may have leaves, including leaves attached directly to S. Then only l <= u is available, the right side of the y-inequality becomes about 10m/3 instead of 5m/3, and it no longer fails at y = 2 (2m - 8 against 10m/3). So d >= 3 is not excluded for extremal graphs by the text as written. The statement is probably true after stripping leaves and trees (pass to the 2-core and induct down the plateau), but that argument is not in the note. Fix: either write the leaf-stripping induction or relabel the row HEURISTIC. This does not affect Q_7 = H_7.

**F2. Attainment of T(g) for all g is not covered by the references given in 1.3.** The note points to section 2 and `step2a.out`. Section 2 has W = T + 1 for the residues 2 and 4 mod 6 (identification rows), and `step2a.out` stops at g = 70. So for g > 70 with g = 2, 4 mod 6 nothing cited gives W = T(g). The fix is one line, which I checked: every cycle of kernel 0 has w-length >= 6 (histogram 6:20, 8:13, 10:44, 12:24, 14:8 confirmed), so adding w to a valid solution for g gives a valid solution for g + 6 with W + 20, and T(g + 6) = T(g) + 20. Integer solutions with W = T(g) exist on kernel 0 for g = 7..12 (found and checked exactly: 25, 27, 31, 34, 38, 40). Hence attainment for all g >= 7.

### COSMETIC

**C1. The designated-vertex bound (1.4) needs no ILP.** REPORT3 section 3 ("shorten one incident unit edge to zero") gives it directly from the unrooted bound: after shortening, the weight is W - 1, all cycles are still >= g, so W - 1 >= T(g). The unrooted bound allows zero lengths, so this applies. The row "designated minimum >= H_7(g) + 1: COMPUTED (no hand certificate)" can be upgraded to "PROVED from the unrooted bound". The computed values 1, 6, 8, 12, 15, 19 agree with T + 1.

**C2. "Lower bounds are not independently certified except in 1.2 and r = 3, 5" (caveats).** They now are; see rerun R3 and R4. In particular r = 1 on kernel 0, which the note leaves to HiGHS, has an exact lattice proof. Also the range "g <= 70, all kernels with ceil(ratio g) <= T + 1" is much more than needed: with the exact packing counts, only two (kernel, g) pairs outside kernel 0 are not already excluded by the real bound, namely kernel 1 at g = 7 and g = 13.

**C3. Section 3.2, y-inequality.** The note has y(m-y-2) <= 5m/3 + 2.5y - lambda. With N <= 10m/3 - 11 the derivation gives 5m/3 + 2.5y + 1/2 - lambda at the jump when k = 1 mod 6 (N/2 <= 5m/3 - 5.5, constant 6 from the rank-7 bound). The stated form is exact before the jump. The inequality still fails at y = 2 for m >= 17 and the gap grows up to m/4, so nothing changes.

**C4. n <= 13m/3 - 11.** The exact bound is 13m/3 - 12 (N <= 10m/3 - 11). Harmless.

**C5. "Section 5 has not been refereed on our side."** `referees/report3_E/review.md` covers REPORT3 sections 5 to 8 and accepts them. The summary and the status table should say so.

**C6. Threshold m >= 658.** Correct for the union bound n D rho^(D-1) used in `step6.py`. The argument actually gives m D rho^(D-1) (a vertex is in the sample with probability m/v), which lowers the threshold to m >= 558 with the same constants; with D_1 = floor(0.078m), D_2 = floor(0.028m) about m >= 500. Optional; it would shorten the open finite range.

**C7. Reproducibility.** `q7/brute` is a binary without source in `q7/` (the source is presumably `referees/report3_D/brute.c`). [In this repository the source is shipped as `q7/brute.c` and no binary.] `step5.py` tests h + a Delta != 2 only for a = 0, 1, 2; that is sufficient because Delta is even (h + a Delta = 2 forces h = 2, or h = 0 and Delta = 2, a = 1), but the reason should be stated.

## What was checked, item by item

### 1. Kernel facts

- **Enumeration.** Own generator (`gen.py`), different method from `cubgen`: edge insertion from the previous level (subdivide two edge slots and join, or subdivide one edge and hang a looped vertex), exact isomorphism test. Level counts 2, 5, 17, 71, 388, 2592 for 2..12 vertices, matching the known sequence. Completeness argument: a graph with a loop reduces by removing the looped vertex; a loopless one has a non-bridge edge whose removal and suppression leaves a connected cubic multigraph.
- **Packing certificates** (`kern.py`, checked in integer arithmetic on my list): kernel 0 has 20 cycles at capacity 6 with every edge load exactly 6; it is the only kernel with fewer than 81 cycles at capacity 24 (it has 80). Counts at capacity 24: 80 (1 kernel), 81 (1), 84 (18), then 85 and up. LP ratios 10/3 (1), 27/8 (1), 7/2 (18), next 3.5625. Kernel 0 of the note is in my list (index 1176) and its w-subdivision is isomorphic to Heawood minus an edge (14 vertices, 20 edges, girth 6).
- **Kernel 0, all g, exact** (`k0.py`, `k0b.py`). There is a rational weighting y > 0 on all 20 tight cycles with every edge load 6 and total 20 (found by LP, verified with fractions). So 6 sum(d) = 20r + sum y_C s_C with slacks s_C >= 0. For each residue I enumerated every slack vector compatible with sum(d) <= target - 1 and tested integer solvability of the 20 x 18 system (rank 18) by an integer column-echelon reduction: r = 1: 29,610 vectors, 0 solvable; r = 3: 1 vector, 0; r = 5: 548 vectors, 0; r = 0, 2, 4 follow from 10r/3. Hence min W >= 20a + (0, 5, 7, 11, 14, 18), which is T(g), for every g = 6a + r. The "for all g" step is sound: it drops non-tight cycles and nonnegativity, both relaxations, and the bound does not depend on a.
- **Other kernels, exact** (`others.py`, `k1.py`, `k1b.py`). With W >= n_24 g / 24 the only pairs with ceil < T(g) are kernel 1 (27/8) at g = 7 and g = 13. Kernel 1 has a packing of 27 cycles at capacity 8, all loads 8, support 18 cycles of rank 18. So 8W = 27g + sum y s; W = T - 1 leaves sum y s = 3 (g = 7, 246 slack vectors) or 1 (g = 13, 9 vectors); none has an integer solution. HiGHS agrees on both (minimum = T, tie with kernel 0).
- **Parity certificate (step9).** Not re-run as such; superseded by the lattice check above, which covers r = 1, 3, 5.

Conclusion: min W = T(g) and min order = H_7(g) for all g >= 7, given the enumeration and the REPORT3 section 3 reduction to cubic kernels (refereed by D).

### 2. Rank 8

A bridgeless rank-8 kernel has at most 21 edges; deleting a longest path leaves connected rank 7 with the same girth, so 20 W_8 / 21 >= T(g) and order >= ceil(21 T / 20) - 7 with T = H_7 + 6. The condition ">= H_7 + 2" is T >= 41, i.e. exactly g >= 13 (g = 12: 35 against 36; g = 13: 41 against 41; g = 28: 92 against 90). Checked to g = 200,000. Stage 7 needs only "> H_7 + 1" at the jump and "> H_7" in section 5. Correct.

### 3. Constructions

- Rows rebuilt from the table (`cons.py`). W equals T(k_0) for bridge rows and T(k_0) + 1 for identification rows; N = H_7(k) and edge count C(k+1, 2) + N + 7 asserted for every graph.
- **Whole-graph core counts** (`run_cons2.py`): for every k in {9, 11, 12, 13, 15, ..., 80} I built K_{k+1} plus the attachment and counted cores of orders k, k+1, k+2, k+3 exactly. Bridge rows: the bridge was tried at every vertex of the subdivision. Identification rows: every internal vertex of the marked path. 70 values of k, 0 cores of order k + 2 in every case. The counter uses only two facts (a degree-2 vertex in a core forces both neighbours; the k other clique vertices are interchangeable) and does not use the REPORT3 mixed-core argument.
- **Counter against literal brute force** (`brute.c`, my own): identical counts at k = 9 for orders 3, 5, 9, 10, 11, 12 (four bridge positions, 417,225,900 subsets at order 11, 0 cores), and on deliberately bad graphs (same subdivision on K_8, K_9: 13 and 9 cores of order k + 2; two identification controls).
- **Progression test** with my own cycle list (109 cycles): passes for all six rows, so the constructions hold for all k in each progression.
- **The author's graph files** `g_k7_*`, `g_k8_*`, `g_k9_*`, `g_k10_ident_e1`: simple, contain K_{k+1}, saving 7, and my brute force finds 0 cores of order k + 2 in each (k = 10: 5,586,853,480 subsets).
- **k = 7, 8, 10, 14 need H_7 + 1** (`neg.py`): one MILP per kernel and marked edge with a binary per cycle for "length <= k+1 or >= k+3" (no lazy branching), over all kernels whose exact packing bound allows W <= T (bridge) or T + 1 (identification, relaxed as in step10). No attachment at N = H_7 for k = 7, 8, 10, 14. The same code finds attachments at k = 9, 11, 12, 13, 16, 20 (k = 20: identification only; k = 16: also a bridge on kernel 1), as the note says. At H_7 + 1: own witnesses on kernel 0 for k = 7, 10, 14 verified by the counter (k = 7 also by brute force); for k = 8 the author's files verified by brute force (kernel 0 with all lengths >= 1 has no witness at k = 8; the author's graph uses a zero-length edge). These negative results depend on HiGHS infeasibility reports and are statements about rank-7 bridge or identification attachments only, as the note says.

### 4. Upper-bound tail, k >= 656

Re-derived from REPORT3 sections 4 and 5 with N <= H_7 <= 10m/3 - 11.

- Sampling: rho = (n-m)/(n-1) < 10/13; at most n - 2m <= 7m/3 - 12 deletions in phase 1; loss <= (7/3)(0.070) m^2 + 0.040 m^2 = 0.2034 m^2; s >= C(m-1) - loss - (m-1) > 0.290 m^2 needs m > 378; the probability bound n D_1 rho^(D_1 - 1) is 0.928 at m = 658 and 1.19 at m = 657. Confirmed; m = 658 is the true threshold for these constants.
- Everything between "s > 0.290 m^2" and "U misses [m/4, m-3]" uses only S (order at most m) and formula (3) on S; no dependence on N.
- b <= C(x) + N + 6 + 2(d-1): needs u < M(k) (trivial) and "girth >= k on N <= H_7 vertices implies rank <= 7", i.e. the rank-8 bound > H_7. Holds.
- l <= u/2, s <= C(m-1-y) + y + 1 - d: unchanged.
- y-inequality: see C3; fails for all 2 <= y < m/4. So d <= 2 and x = 0.
- p <= 6 + 2(d-1) + (N+d-1)/2 - lambda <= 5m/3 + 1 <= 2t - 7 for m >= 36. Then section 4.3: d = 1 needs the rank-8 bound >= H_7 + 2 and the designated bound H_7 + 1; d = 2 needs rank <= 6 on H_7 - 1 vertices and the edge count, which I rechecked for k = 28..200,000.

**What uses N <= 3m?** Nothing in section 5 uses it structurally. N enters only through (i) rho, (ii) the rank bound for U at order N, (iii) N/2 in the y-inequality and in p <= 2t - 7, both of which need N/2 comfortably below 2m, i.e. N < 4m - O(1). The N <= 3m dependence is in the finite verifier of REPORT3 section 6, not in the tail; the note's 3.3 says the same.

Also checked: the left endpoint is stage 6 of REPORT3 (k >= 28); the minimal-counterexample degree conditions (2 before the jump, 3 at it) carry over verbatim.

### 5. Saving 6 on [H_6, H_7)

This is (14) at j = 7 before the jump: lower bound from stage 6 plus leaves, upper bound from the padded pre-jump test at N = H_7 - 1 in sections 3.1 and 3.2. It holds exactly where Q_7 >= H_7 is proved, i.e. k >= 656, CONDITIONAL in the same way. For 28 <= k < 656 it is open, as stated.

## Reruns (all in `thresholds/referees/q7/`)

| # | script | result |
|---|---|---|
| R1 | `gen.py` | 2592 connected cubic multigraphs on 12 vertices (own generator) |
| R2 | `kern.py` | packing counts at capacity 24: one kernel at 80, one at 81, eighteen at 84; kernel 0: 20 cycles at capacity 6 |
| R3 | `k0.py`, `k0b.py` | kernel 0: exact lattice proof of the six residue minima, including r = 1 |
| R4 | `others.py`, `k1.py`, `k1b.py` | only kernel 1 at g = 7, 13 needs an integer argument; exact proof for both |
| R5 | `misc.py` | progression test, attainment g = 7..12, rank-8 arithmetic, d = 2 count, sampling threshold 658 (558 with the sharper bound) |
| R6 | `run_cons.py`, `brute.c` | structured core counter equals brute force; k = 9: 0 cores of order 11 |
| R7 | `run_cons2.py 80` (`cons80.out`) | k = 9..80 in the claimed set: 0 cores of order k + 2, all attachment positions |
| R8 | `neg.py` | no attachment at H_7 for k = 7, 8, 10, 14; controls positive |
| R9 | `pos.py`, brute on `q7/g_*.txt` | saving 7 at H_7 + 1 for k = 7, 8, 10, 14 |

Not done: `verify7.py` and section 3.3 (declared open by the author; not re-run); the exact rank-8 minimum; REPORT2/REPORT3 themselves beyond the lines used; Lean.
