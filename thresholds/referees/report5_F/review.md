> Report of a separate AI referee session on REPORT5.md (eighth threshold, rank certificates, large $k$). File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report F on REPORT5.md (#614: eighth threshold, rank certificates, large k, simultaneous theorem)

Date 2026-12-18. **All verdicts are about the final text**, `REPORT5.md` (the frozen copy I was given, 505 lines). I started on the draft and then compared the two versions; line numbers refer to the final one. I had none of the author's scripts and did not open the live worktree. Everything was redone from the text with my own programs in a scratch folder. No network, no installs, nothing else modified.

Covered: sections 1 (theorem, small-k table for k <= 5, errata), 2, 3.1 for stage 8, 3.2 for rank 8, 4, 5 and 9. **Not judged:** sections 7, 8 and 10, the stage-7 rows at k = 7, 8, 10, 14, and the smaller-rank cases of 3.2. They belong to other referees.

## Verdict

**ACCEPT, relative to the inputs below. No FATAL issue, two FIXABLE points, six COSMETIC points. None changes a claimed value.**

| Statement (final text) | Verdict | Given the inputs | Overall (my estimate) |
|---|---|---|---|
| Sec. 2: sigma_7, sigma_8, sigma_9 = 10/3, 7/2, 4; T_7 >= ceil(10g/3) + [g odd] | confirmed | 99% | 98% |
| Sec. 2.2: H_8(g) = 21a + (0,6,8,12,15,20)_r - 7, g >= 4 | confirmed | 98% | 96% |
| Sec. 3.2: the extra unit at k = 2, 4 mod 6 is forced for every such k >= 8, so there is no cutoff | confirmed | 98% | 95% |
| Q_8 = H_8 + [k mod 6 in {2,4}], saving exactly 8 there, all k >= 24 | confirmed | 94% | 83% |
| Sec. 5.1: stages 7 and 8 for 24 <= k <= 699 | confirmed, also run to k = 1400 | 96% | 84% |
| Sec. 5.2: all k > 699 | correct as written | 97% | 85% |
| Sec. 9: Q_8 at k = 8 and k = 15..23 | confirmed | 92% | 81% |
| Sec. 1: simultaneous theorem, positions for k >= k_0(j), savings for k >= 24 | confirmed | 95% | 82% |
| Sec. 1: errata to REPORT3 | correct and complete | 98% | 96% |

"Inputs": the band theorem, the tables through 20 vertices, X(20,9) = 43 and the k = 7 column, REPORT2 Theorems 1 and 2 and section 2.4, REPORT3 sections 3 and 4 and its fourth threshold. The refereed fifth and sixth thresholds are used only in the interval runs for large k. I used none of the report's new small-k values. Limit: my programs follow the same mathematical scheme, so an error in a common lemma would be shared. The last column is mostly my discount for that and for the inputs.

## 1. The eighth threshold

**Order formula.** Re-derived by hand. Deleting a longest of at most 21 positive paths gives W >= ceil(21 T_7/20) = 21a + (0,6,8,12,15,19)_r. For r = 5, total 21a + 19 forces all lengths <= a + 1 with deficit 2, hence the Heawood graph, and any two of its edges lie on a common hexagon (checked), which breaks the girth. An integer program on Heawood returns the claimed T_8 for every g = 4..30. The other 109 triangle-free kernels never go below it for g = 4..12. Kernels with a loop, double edge or triangle need 23g/6.

**The extra unit, step by step.**
1. *Reduction to a metric.* At N = H_8 only S = K_{k+1} is left. The contraction has H_8 + 1 vertices, rank exactly 8, is connected, and cycles through z have length >= k + 1. If z is on no cycle, a vertex is lost and the rest has weight T_8. Otherwise shorten a cycle edge at z by one unit: weight T_8, girth >= k. Padding leaves would contradict minimality. Correct.
2. *Only Heawood.* The other kernels have ratio >= 11/3 (or 23/6), and 11k/3 > 7k/2 + 1 for k > 6. Correct.
3. *All optimum metrics.* I listed every integer solution with total T_8 and all 28 hexagons >= k, **without** the author's parity step (meet in the middle over all slack multisets of sum 8, exact left inverse). There are 21 solutions for r = 2 and 42 for r = 4, entries a or a + 1, as stated. Each has exactly four hexagons of length k + 2 and no other slack, and the four have **no common vertex**.
4. *Conclusion.* A cycle of length k + 2 missing the shortened point lies outside the clique and is a forbidden core. All four cannot pass through one point. How edges attach to the clique plays no role.

The list does not depend on a, so the simple formula fails for **every** k = 2, 4 mod 6 with k >= 8 and never becomes true.

**Constructions for k >= 24.** The arrays B8 and Q8 are not in the text, so I found my own rows: Heawood on 0..13, rim (i, i+1), chords (0,5),(2,7),(4,9),(6,11),(8,13),(1,10),(3,12), lengths a + v, bridge at vertex 0.

| r | total | v (rim (0,1),...,(12,13),(0,13); then the 7 chords) |
|---|---|---|
| 0 | 21a | all 0 |
| 1 | 21a+6 | 1,1,1,1,1,0,-1,1,1,-1,1,1,-1,-1; 1,-1,-1,1,1,0,0 |
| 2 | 21a+9 | 1,1,-1,1,1,1,-1,1,-1,1,1,1,-1,1; -1,1,1,1,1,-1,1 |
| 3 | 21a+12 | 0,1,1,0,1,0,0,0,1,0,1,1,0,1; 1,1,1,1,1,0,0 |
| 4 | 21a+16 | 2,2,0,2,2,0,0,2,0,0,0,2,0,0; 0,0,0,2,2,0,0 |
| 5 | 21a+20 | 1 everywhere except the 12th entry, which is 0 |

For every k = 24..699, so for many k in each residue class, I enumerated all 8,124 core patterns of the subdivision and all 3,000 patterns with one free incidence at the bridge. No core has order k + 2, every mixed core has at least k + 3 vertices, the order is Q_8 and the saving is 8.

## 2. Rank certificates

Own generator for connected cubic triangle-free graphs: 2, 6, 22, 110, 792 classes on 8, 10, 12, 14, 16 vertices, the known counts. For each graph the least total length with all cycles >= 1 is proved by rational primal and dual solutions (0 graphs left inexact).

| rank | kernels | least ratios (number of graphs) |
|---|---:|---|
| 7 | 22 | 10/3 (1), 27/8 (1), 7/2 (12), then larger |
| 8 | 110 | 7/2 (1, Heawood), 11/3 (1), 15/4 (18), then larger |
| 9 | 792 | 4 (23), all others > 4 |

This agrees with the report and with Kennard, Wiemeler and Wilking.
- *Reductions* (loop, double edge, triangle): re-derived, correct. Among all 85 and 509 simple cubic graphs on 12 and 14 vertices, those with a triangle have least ratio exactly 7/2 and 23/6, as predicted.
- *Parity at odd g.* Over all 128 parity classes, exact certificates give W >= 10g/3 + 1 on the 10/3 kernel and 27g/8 + 9/8 on the next. With 7g/2 for the rest this proves the rank-7 bound for every g >= 5.
- *Ranks above 9.* The recursion is correct. Bridges are contracted first, so the gap noted in q7_2 does not occur.
- Not checked: the numbers of rooted codes and the packing rows, which are only in the scripts. They are not needed given the above.

## 3. Large k

**No monotonicity or scaling in k is used.** Every k up to 699 is tested on its own; only the edge count s of the core is handled in intervals. From k = 700 on, section 5.2 is one uniform argument.

**What the part for k > 699 has to show:** for every k >= 700 and j = 7, 8, with m = k + 2,
- X(m-1+N, m) <= C(m-1) + N + j - 1 at N = Q_j - 1, and
- X(m-1+N, m) <= C(m-1) + N + j at N = Q_j.

Leaf padding and the constructions give all N between. Stages 1 to 6 there are in REPORT2 and REPORT3.

**Section 5.2 proves exactly this. I re-derived every line and found no gap**, including the sentences added since the draft.
- Deletion phase: ratios 7/9 and 0.51; failure bounds 0.63 and 0.002 at the starting values 44 and 25, decreasing afterwards; loss <= 0.196 m^2.
- s > 0.300 m^2. At m = 702 the value is 0.3004 m^2, so the cutoff is nearly the least possible for these constants.
- The missing interval [m/4, m-3], the bound on s, the inequality in y, its gap m/4 - 20 + lambda at y = 2 and increment m - 2y - 5.5: all correct.
- The last step uses q + 2 < H_8 (stage 7) or H_9 (stage 8). The single remaining case is section 1 above.
- All inequalities were also evaluated for m = 702..1002 and eight larger m.

**Finite range, own interval verifier** (`big.cpp`, refereed inputs only), both endpoints:

| stage | k | interval nodes | unresolved |
|---|---|---:|---:|
| 7 | 36..699 | 547,828 | 0 |
| 8 | 54..699 | 544,928 | 0 |
| 7 and 8 | 700..1400 (overlap with 5.2) | 3,084,836 | 0 |

For stage 8 it fails from k = 53 down, exactly where the report switches programs.

**Second proof of the upper part.** The argument of 5.2 with the best deletion threshold at each order works for every m = 301..701. So for k >= 299 no interval program is needed.

**Small part, own recursion** (`small2.cpp`): stage 7 for k = 24..60 and stage 8 for k = 24..60, both endpoints, 0 configurations left, with thresholds 1 to 4 as the only threshold inputs. This settles Q_7 at k = 25, 27 and the jumps at 24 and 29, which earlier lab runs left open.

## 4. Section 9: k = 8 and k = 15..23

**Obstruction.** Valid from k = 8, as the text says: 11k/3 > 7k/2 + 1, 4k - 8 > H_8(k) + 1, and all optimum lengths are positive.

**Witnesses.** Own rows for all ten k, with complete core enumeration including mixed cores: order Q_8, saving 8, no core of order k + 2.
- k = 8: all 64,512,240 ten-vertex subsets of the 32-vertex graph were tested, none is a core.
- k = 22: I found no bridge row at this order either (integer program infeasible). Identification works, with rim lengths 4,5,3,3,3,5,3,3,5,5,3,5,5,3 and chords 5,5,3,3,3,3,3, identified on the first rim path. The exception made in the text is therefore necessary on this kernel.

**Upper bounds**, again with thresholds 1 to 4 only:
- *k = 16..23.* My extended recursion (`small6.cpp`: branching on present or absent orders, largest-core splits at every forbidden order) leaves nothing, with the clique removed at 16, 20, 22 by the obstruction.
- *k = 15.* Only 16-vertex cores with 22 to 25 edges remain, in 15 cases of forbidden orders. My own exhaustive search (`avoid.cpp`) finds no such core in any of them. (The report needs only 22 edges. Its mask 9832 also occurs in my list, with the same count of 4,237 candidates and no survivor.)
- *k = 8.* Outside the clique my recursion bounds the excess of small cores by 7 (the report gets 3, with tables I do not have). My hereditary search (`hered.cpp`) shows that no graph with 20 vertices and 33 edges exists **even with excess up to 7** (15.5 million stored graphs). Star deletion, reprogrammed, then gives at most 65 edges on 31 vertices, against the required 66. This does not use Q_7(8) = 22.

**By-products.** The same program confirms the lower bound for Q_7 at k = 15..23 and for Q_6 at k = 12, 13, 15..27. It also finds that the saving at Q_8 is exactly 8 for k = 17..23, which the report does not claim. Treat that last point as unrefereed.

## 5. The simultaneous theorem (section 1)

Correct.
- *Positions.* The starting values (2,3,6,7,7,15,15,15) are right. Q_2(3) = 4 and Q_5(7) = 16 match the formulas. I recomputed all entries of the status table for k = 2..5 and all eight stages from the exact tables; they agree.
- *Savings.* Q_j is by definition the first N with saving at least j, so the saving at N is the number of j with Q_j <= N. "The saving is the number of listed values" therefore needs only: exact positions, strict increase (checked to k = 2999; the displayed inequality holds for k > 16), and the stage-8 jump test, which excludes saving 9 at Q_8. All three hold for k >= 24.
- *Possible strengthening.* The same argument gives the saving for 0 <= N < Q_8 already for every k >= 15. Only the value at N = Q_8 needs the jump test.

## 6. Errata to REPORT3

All three requests of referee E (F1 to F3 in `referees/report3_E/review.md`) are answered, and the answers are right.
1. *Interval use.* Each endpoint choice is on the safe side; my verifier uses the same ones. The node counts match REPORT3.
2. *Order of induction.* Re-checked. At order 11, b >= 34 > 31 and b >= 35 > 33 force orders 6 and 7 from table cells. At order 13, 21 > 18 forces orders 4 to 6 from table cells. Order 9 uses only bounds of order at most 6 and the girth bound.
3. *Counts in section 5.* The bound m D rho^(D-1), the m + 1 deletions and the total 0.204 m^2 are correct.

## 7. Controls on my programs

- With the target saving lowered by one, the clique K_{k+1} survives in every cell tested, as it must. For k >= 24 (stage 8 at 24..32 and 54..300, stage 7 at 24..29 and 36..300) it is the only survivor.
- About 2.9 million random and structured graphs on up to 14 vertices: 0 false exclusions by the caps and the recursion, 0 in 2.4 million top-level splits. With one more edge about 60% are excluded. About 235,000 of these graphs tested the extended recursion.
- The hereditary search reproduces 13 known values of X(n, m) for m = 4..8: found at X, excluded at X + 1.
- Slack for stage 8, k >= 24: the result survives girth bounds +1 and r_0 + 8. With every single-order bound +1, only the jump at k = 25 is lost.
- Refined shrink lemma (new term ceil(x/2)): all labelled graphs on 5, 6, 7 vertices, 30.8 million instances, 0 failures.

## 8. Issues

### FATAL
None.

### FIXABLE
- **F1. Wrong inequality in section 4.3, line 194.** It says the x vertices of degree two in S span at least 2x - x(t-x) edges. The correct count is x - x(t-x)/2, half of that. Counterexample: two triangles sharing a vertex have t = 5, x = 4 and 2 such edges, while the text claims 4. The error does no harm in the test as described: it matters only for x = t-1 and x = t, and x = t-2 always allows at least as many edges. Correct the formula in the text and in the program. The rule is also used for small k, so **the referees of k <= 23 should know**. My programs use the correct form.
- **F2. The report is not self-contained.** B8, Q8, the graph R and the packings exist only in scripts, so the eighth construction cannot be checked from the text. Print them, or use the table in section 1.

### COSMETIC
- C1. Section 1: state the saving for 0 <= N < Q_8 for all k >= 15 (section 5 above).
- C2. Section 1: say that unit jumps follow from the positions plus one jump test at stage 8; the jump tests at stage 7 are not needed.
- C3. Section 5.1: say that each k is tested separately and nothing is inferred from one k to another.
- C4. Section 5.2: the last estimate gives 1.75m - 3; the stated 1.75m + 3 is true but loose.
- C5. Section 3.2 still says "Let k >= 24" for rank eight, while section 9 uses it from k = 8. State it from k = 8 at once.
- C6. Section 9, k = 15: say why the four listed masks suffice, as is done in section 7.2.

The other rules of section 4.3 were re-derived by hand without finding a further error, but I did not run the author's version of them.

## 9. Files (all in my scratch folder, not shipped)

Kernels: `cubic.py`, `lp.py`, `parity.py`, `tri.py`. Heawood: `hea.py`, `t8ilp.py`, `constr.py`, `check8.py`, `c9.py`, `check9.py`, `brute.cpp`. Upper bounds: `bounds.h`, `big.cpp`, `small2.cpp`, `small6.cpp`, `avoid.cpp`, `hered.cpp`, `star.py`. Section 5.2: `tail.py`, `tail2.py`. Tests: `tst.cpp`, `tst4.cpp`, `tst5.cpp`, `hv.sh`, `shr.cpp`, `big_m.cpp`, `small2_m.cpp`, `small_table.py`.
