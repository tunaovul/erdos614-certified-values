# Erdős #614 — the seventh threshold (part 1)

> Written on 2026-12-18 before the referee sessions; only file names were adapted to this repository. Words like "unreviewed" describe the state at that time. Referee report: [q7](../referees/q7/review.md).
>
> Read it with these corrections:
> - The real constants used in Sections 1.1, 1.2 and 1.5 (10/3 for rank 7 with the Heawood graph minus an edge as the extremal kernel, 27/8 for the second kernel, 7/2 for rank 8) were already known: Kennard, Wiemeler and Wilking, *Positive curvature, torus symmetry, and matroids* (JEMS 2025, arXiv:2212.08152), Theorem 2.1 and Lemma 2.7. The same theorem gives exactly 4 for rank 9, which Section 4 leaves between 84/23 and 4. We found this only after writing the file. The integer statement of Section 1.3 is what we need beyond it.
> - The finite range left open in Section 3.3 is closed in [ep2/PROOF.md](ep2/PROOF.md).
> - Section 1.5 treats bridgeless kernels only. If the kernel has a bridge, the graph splits into ranks a + b = 8 and the total length is at least W_a + W_b; with the values in THRESHOLDS.md Section 4.1 this is at least 13g/3, more than the bound claimed.
> - The referee found that the first bullet of Section 4 and the matching row of the status table (structure of all extremal graphs) are not established as written. They are not used and not claimed.
> - For attainment of T(g) at every g, add the weights w to a solution for g to get one for g + 6 (referee, F2).

Date 2026-12-18. Code and outputs: `thresholds/q7/`.

## Summary

- H_7(k) = ceil(10k/3) - 6 + [k odd]. The extremal kernel is the **Heawood graph minus one edge** (20 unit edges, girth 6, rank 7, ratio 20/6 = 10/3). It is the only one of the 2592 cubic rank-7 kernels with real ratio below 27/8.
- Minimum order of rank 7 and girth >= g equals H_7(g) for **every** g >= 7, and the designated-vertex minimum is >= H_7(g)+1 for every g >= 7. PROVED up to finite computations (exact integer packing certificates for the real bounds; ILPs for g <= 70 and six residue ILPs on the Heawood kernel).
- Construction (PROVED, verified by explicit graphs to k = 150 plus a progression test, whole-graph brute force at k = 7, 8, 9, 10): saving 7 at N = H_7(k) for k = 9, 11, 12, 13 and all k >= 15. For k = 7, 8, 10, 14 rank-7 attachments first work at H_7+1 (COMPUTED). So Q_7 <= H_7 for k >= 15.
- Rank 8: order >= ceil(21(H_7+6)/20) - 7, real ratio 7/2 (sharp, Heawood). This is >= H_7+2 for all k >= 13, which is what stage 7 needs. PROVED from the rank-7 bound.
- Upper bound, large k: REPORT3 sections 4.3 and 5 go through at stage 7 for m >= 658 (k >= 656) after re-deriving the constants. So Q_7 = H_7 and saving = 6 on H_6 <= N < H_7 for k >= 656. CONDITIONAL on REPORT2/REPORT3 machinery (section 5 has not been refereed on our side) and on this unrefereed re-derivation.
- Finite range 28 <= k < 656: NOT closed. A stage-7 copy of astra's interval verifier leaves a systematic unresolved band: pre-jump endpoint N = H_7 - 1, d = 2, p = C(t) - s just above the near-complete cutoff 2t-7, of width about m/3 = N - 3m. This is the first place the REPORT3 finite method strains: it appears exactly when N exceeds 3m.
- Regime: for m >= 658 the argument forces the clique-plus-sparse structure (core of order >= m-2 missing at most 2t-7 edges, girth-k remainder) for all N <= H_7. The same skeleton keeps working while N < 4m - O(1) (given rank bounds); at N about 4m the inequality that kills d >= 3 fails. HEURISTIC beyond H_7.

## 1. The rank-7 kernel and the order formula

Setup as in REPORT3 section 3: a connected rank-7 kernel is a cubic multigraph on 12 vertices, 18 edges, with nonnegative integer lengths; W = v + 6.

**1.1 Kernels (COMPUTED, `step1.py`).** 2592 connected cubic multigraphs on 12 vertices (regenerated with referee D's `cubgen`, count matches the known value). Real LP ratios min W/g: one kernel at 10/3, one at 27/8, eighteen at 7/2, all others larger.

Kernel 0 (ratio 10/3), edge list
`(0,1),(0,2),(0,3),(1,4),(1,5),(2,6),(2,7),(3,8),(3,9),(4,6),(4,8),(5,7),(5,9),(6,10),(7,11),(8,11),(9,10),(10,11)`
with weights w = 2 on edges (0,1) and (10,11) and 1 elsewhere is the Heawood graph minus an edge with its two degree-2 vertices suppressed (isomorphism checked, `step3.py`). At g = 6 this is the unique optimum (W = 20). Its cycles have w-length 6 (20 cycles), 8 (13), 10 (44), 12 (24), 14 (8).

**1.2 Real bounds with exact certificates (PROVED given the kernel list, `step8.py`).** For kernel 0 there is a multiset of 20 cycles using every kernel edge at most 6 times, so 6W >= 20g. For each of the other 2591 kernels there is a multiset of at least 81 cycles using every edge at most 24 times, so W >= 27g/8. The multisets are found by MILP but checked in exact integer arithmetic.

**1.3 Integer formula for all g (PROVED up to finite computation).** Claim: min order = H_7(g), i.e. min W = T(g) := ceil(10g/3) + [g odd], for every g >= 7.
- Other kernels: 27g/8 > T(g) + 1 for g >= 65, so they are irrelevant there. For 7 <= g <= 70 every kernel with ceil(ratio * g) <= T+1 was solved by ILP (`step2a.py`, output `step2a.out`): minimum W = T(g) in every case, 0 mismatches. Kernel 1 ties kernel 0 only at g = 7, 8, 10, 13, 16; at g = 7 eight kernels tie.
- Kernel 0, all g: write g = 6a + r, length = a*w + d with d a free integer vector. Every cycle of w-length 6 gives d(C) >= r, independent of a, and W = 20a + sum d. So min W >= 20a + min{sum d : d(C) >= r on the 20 tight cycles}. These six ILPs (`step3.py`) give 0, 5, 7, 11, 14, 18 for r = 0..5, which is T(g) - 20a in each residue. COMPUTED (HiGHS, free integer variables).
- Hand-checkable part (`step9.py`): r = 0, 2, 4 follow from the LP value 10r/3. For odd g there are 16 triples of tight cycles (the thetas of the Heawood graph: three paths of length 3 between antipodal vertices) whose sum covers every edge an even number of times, so their total length is even and at least 3g+1. Adding these rows, an exact rational dual gives sum d >= 32/3 (r = 3) and 52/3 (r = 5), hence 11 and 18. For r = 1 the parity LP only gives 4, and the last unit (5) rests on the ILP.
- Attainment of T(g) for g >= 7: section 2 below and `step2a.out`.

**1.4 Designated vertex (PROVED up to finite computation).** Relaxation as in review D: some kernel edge e has all cycles through it >= g+1. Minimum order >= H_7(g)+1 for g = 7..70 over all relevant kernels (`step2a.out`), and for kernel 0 in every residue by the same tight-cycle ILPs (values 1, 6, 8, 12, 15, 19, `step3.py`). For g >= 65 other kernels are out by 27g/8 > T+1. COMPUTED; no hand certificate.

**1.5 Rank 8 (PROVED from 1.2-1.3).** A bridgeless rank-8 kernel has at most 21 paths; deleting a longest one leaves a connected rank-7 graph. So W_8 >= (21/20) T(g), real ratio 7/2, attained by the uniformly subdivided Heawood graph when 6 | g. Order >= ceil(21(H_7(g)+6)/20) - 7 >= H_7(g) + 2 for all g >= 13 (`step6.py`, checked to 20000; margin 2 at g = 28). The exact rank-8 minimum (21096 kernels) was not computed; it is not needed for stage 7.

## 2. Construction

Subdivide kernel 0; attach to K_{k+1} by a bridge (order H_7) or by identifying an internal vertex of a marked path with a clique vertex (order H_7 + 1, all cycles through that path >= k+1). Conditions: girth >= k, no (k+2)-cycle. Cores of rank >= 2 have order >= ceil(3k/2) - 1 > k+2 and the mixed-core argument is REPORT3 section 2 verbatim. Both give N = H_7 new vertices and N + 7 new edges.

**Rows (kernel 0, edge order as in 1.1).** For k = k_0 + 6a add a*w to the base lengths (W grows by 20, as H_7 does).

| k mod 6 | k_0 | attachment | base lengths | W |
|---:|---:|---|---|---:|
| 0 | 12 | bridge | 4 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 4 | 40 |
| 1 | 13 | bridge | 2 3 2 3 3 3 3 3 3 2 3 2 3 1 1 1 1 6 | 45 |
| 2 | 20 | identify on edge 5 = (2,6) | 6 3 4 3 4 5 3 4 3 4 3 4 3 3 3 3 3 7 | 68 |
| 3 | 9 | bridge | 3 1 2 1 2 2 1 2 1 2 1 2 2 2 1 2 1 3 | 31 |
| 4 | 16 | identify on edge 0 = (0,1) | 5 2 4 4 2 2 4 2 4 4 2 4 2 2 2 2 2 6 | 55 |
| 5 | 11 | bridge | 2 3 2 2 2 2 2 2 2 2 3 2 3 1 1 1 1 5 | 38 |

**Verification.**
- PROVED (progression test, `step5.py`): for each row and each of the 109 kernel cycles, h = length - k_0 and Delta = w(C) - 6 satisfy h >= 0, h != 2, Delta >= 0, h + a*Delta != 2 for all a, and h >= 1 on the identification path (length >= 2). This covers all k in the progression.
- COMPUTED (`step5.py`): 140 explicit graphs, k up to 150, built without the kernel cycle list; networkx cycle enumeration confirms order, rank, girth >= k, no (k+2)-cycle, least union of two cycles > k+2, identification condition.
- COMPUTED (`step7.py`, C brute force over all (k+2)-subsets of the whole graph, 0 cores each): k = 9 at N = 25 = H_7 (35 vertices, 77 edges, 417,225,900 subsets, two bridge positions); k = 7 at N = 20 (28 vertices, 55 edges; bridge and identification); k = 8 at N = 22 (31 vertices, 65 edges); k = 10 at N = 29 (40 vertices, 91 edges, 5,586,853,480 subsets).
- Small k (COMPUTED, `step4.py A`, `partA.out`, `step10.py`): least N reachable by a rank-7 attachment is H_7 for k = 9, 11, 12, 13 and 15..30, and H_7 + 1 for k = 7, 8, 10, 14 (20, 22, 29, 42). The negative results are exhaustive over all kernels with integer minimum <= T+1, with the identification relaxed to "cycles through e >= k+1, length(e) >= 1"; no node cap was hit. For k = 2 mod 6 only the identification works at H_7 (k = 20, 26 checked); k = 16, 28 also admit a bridge.

**Result.** Saving >= 7 at N = H_7(k) for k = 9, 11, 12, 13 and every k >= 15; at N = H_7 + 1 for k = 7, 8, 10, 14. Whether another structure does better at small k is open.

## 3. Upper bound at stage 7

Target: X(m-1+N, m) = C(m-1) + N + 6 + [N = H_7] for H_6 <= N <= H_7. Left endpoint: REPORT3 stage 6, k >= 28.

**3.1 Section 4.3 (near-complete cores, d = 1, 2) — PROVED relative to REPORT3 section 4 and section 1 above, for k >= 28.**
- d = 1, jump: H/S has H_7 + 1 vertices and rank >= 8; needs rank-8 order bound >= H_7 + 2. Holds (1.5).
- d = 1, before the jump: H_7 vertices, rank >= 7 + p. p >= 1 is excluded as above; p = 0 needs the designated bound H_7 + 1 (1.4).
- d = 2: at most N + 2 vertices, at least N + k + lambda edges; peel to H_7 - 1 vertices (rank <= 6 there by 1.3) at cost 2 each. Count fails for both endpoints, k = 28..20000 (`step6.py`), and trivially beyond.

**3.2 Section 5 (analytic tail) — CONDITIONAL, m >= 658.** Changes against REPORT3:
- n <= 13m/3 - 11 instead of 4m - 12, so rho = 10/13 in the first sampling phase and at most 7m/3 deletions there. Take D_1 = floor(0.070 m), D_2 = floor(0.040 m). Expected number of bad vertices is below 1 and the loss is at most 0.2034 m^2, so s > 0.290 m^2 as in REPORT3, for all m >= 658 (`step6.py`; m = 658 is tight for these constants, the failure probability bound there is 0.93). Everything that only used s > 0.290 m^2 is unchanged.
- After peeling, U has order N <= H_7 and girth >= k, so rank <= 7 (1.5): b <= C(x) + N + 6 + 2(d-1).
- Combined inequality becomes y(m-y-2) <= 5m/3 + 2.5y - lambda. It fails at y = 2 for m > 18 and the gap grows up to y = m/4. Hence d <= 2, x = 0.
- Then C(m-1) - s <= 5m/3 + 1 <= 2t - 7 for m >= 36, and 3.1 gives the contradiction.
Status: each changed line was re-derived here, but not refereed; the unchanged lines are REPORT3 section 5, which our referee D did not cover.

**3.3 Finite range — OPEN, with a located obstruction (COMPUTED, `verify7.py`, `verify7.out`).** I made a stage-7 copy of astra's `verify3.py` (exact rank-7 and rank-8 bounds in `gir`, stage 5/6 values in `P`, level (7, H_7)); the original is untouched. For m = 30..499:
- m = 30..38: unresolved singletons at both endpoints, d = 1, 2, 3 (small-order effects).
- m = 39..499: the jump endpoint N = H_7 is fully resolved, and so is every pre-jump case except d = 2 with p = C(t) - s in a band starting at 2t - 6 of width about m/3 (41,735 singletons in total; e.g. m = 129: p in 248..291).
- Since the jump test assumes the pre-jump result, nothing is proved in this range.
- Reading (HEURISTIC): the screen bounds attachments by l <= u/2, and the near-complete lemma (REPORT2 section 2.4) stops at p <= 2t - 7. The two meet while N <= 3m and separate by N - 3m after that. Stage 6 ends at 3k - 5 < 3m, so the band is new at stage 7. For m >= 658 the dense-core sampling argument closes it (it forces all orders up to 3m/4 in S, hence girth k in U and p <= 2m/3). Closing 28 <= k < 656 needs either a stronger near-complete lemma (p up to about 2t + m/3 at d = 2) or a finite version of the dense-core step. m = 500..657 was not run.

## 4. Where the regime ends

- PROVED relative to the same inputs, m >= 658: any extremal graph for H_6 <= N <= H_7 has a max-excess core of order m-1 or m-2 missing at most 2t-7 edges, and the rest has girth >= k with rank at most 7. So clique-plus-sparse is forced up to H_7; no other structure can take over before H_7 for large k.
- HEURISTIC: the step that kills d >= 3 is y(m-y-2) <= N/2 + O(y) + const at y = 2. It holds automatically only while N < 4m - O(1). So the same proof skeleton can reach N just below 4k (with larger m_0 and rank bounds for ranks 8, 9, ...), and cannot exclude d = 3 structures at N about 4k. Rank thresholds in that window: rank 8 at 7k/2 (Heawood, proved lower bound, sharp for 6 | k), rank 9 real ratio between 84/23 and 4 (not computed). Below H_7 nothing else wins; the first place this method allows a competitor is N near 4k.

## 5. Status table

| Statement | Status |
|---|---|
| Kernel 0 = Heawood minus an edge is the unique kernel with ratio 10/3; all others >= 27/8 | PROVED given the 2592-kernel enumeration (exact packing certificates) |
| min order(rank 7, girth g) = H_7(g), all g >= 7 | PROVED up to finite MILP runs (g <= 70 all kernels; residue ILPs; r = 3, 5 also by parity certificate; r = 1 ILP only) |
| designated minimum >= H_7(g) + 1, all g >= 7 | COMPUTED (same scheme, no hand certificate) |
| rank 8 order >= ceil(21(H_7+6)/20) - 7 >= H_7 + 2 for g >= 13 | PROVED from the line above |
| Q_7 <= H_7 for k = 9, 11, 12, 13 and k >= 15 | PROVED (progression test + explicit graphs to 150 + brute force at k = 9) |
| Q_7 <= H_7 + 1 for k = 7, 8, 10, 14; no rank-7 attachment at H_7 there | COMPUTED (brute force at 7, 8, 10; exhaustive kernel search) |
| Q_7 = H_7 and saving 6 on [H_6, H_7) for k >= 656 | CONDITIONAL on REPORT2/3 (section 5 unrefereed) and on 3.2 |
| same for 28 <= k < 656 | OPEN; obstruction located in 3.3 |
| clique-plus-sparse forced up to H_7 for m >= 658 | CONDITIONAL, same as above |
| skeleton works up to N < 4m, fails near 4m | HEURISTIC |

## 6. Files (`thresholds/q7/`)

`common.py` helpers; `step1.py` kernels and LP ratios; `step2a.py`/`.out` integer minima g = 7..70; `step3.py` Heawood identification and residue ILPs; `step9.py` parity certificate; `step8.py` exact packing certificates; `step4.py` constructions (`partA.out`); `step5.py` explicit-graph and progression verification; `step7.py` + `brute` whole-graph brute force (`g_*.txt` inputs); `step10.py` negative results at k = 7, 8, 10, 14; `step6.py` side conditions and sampling constants; `verify7.py`/`.out` stage-7 copy of the interval verifier (run from the repository root with `python3 -B`). The pickle caches are not shipped: `step1.py`, `step3.py` and `step4.py B` rebuild the ones the other scripts need.

Caveats: MILP results use HiGHS in floating point (integer solutions re-checked where a witness exists; lower bounds are not independently certified except in 1.2 and the r = 3, 5 parity cases). `verify7.py` inherits `verify2.py` and the REPORT2 tables unexamined.
