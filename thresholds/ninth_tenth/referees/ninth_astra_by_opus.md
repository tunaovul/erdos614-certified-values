# Referee report on NINTH_astra.md (Erdős 614: ninth threshold, saving at Q_8 for 17 ≤ k ≤ 23)

Hostile referee. I redid every PROVED step by hand, read every program the claims rely on, and wrote my
own checking code (no imports from the author's programs except where I test the author's own functions). My
scripts run on python3 3.9.

[Referee: Claude Opus 5.5. "RESULT" below is [../NINTH_astra.md](../NINTH_astra.md); its line numbers are unchanged.
The referee's own programs and outputs (`ref*.py`, `ref*.out`) and the author's programs (`free.py`, `check.py`,
`controls.py`, ...) are not in this repository.]

## Verdicts

| claim | verdict | confidence |
|---|---|---|
| 1. Q_9(k) = 4k − 8 for all k ≥ 3200 (saving exactly 9 on [4k−8, 4k]) | **CORRECT** | 93% |
| 2. saving at Q_8(k) is exactly 8 for 17 ≤ k ≤ 23 | **CORRECT WITH REPAIRS** | 82% |

---

## Claim 1: Q_9(k) = 4k − 8 for k ≥ 3200

### What the claim actually needs
It needs four things: (a) σ_9 ≥ 4; (b) the density reduction (RESULT lines 17–29); (c) one explicit rank-9
graph of order 4k−8, girth ≥ k and no (k+2)-cycle; (d) the bridge lemma (line 31). The classification of all
optimal faces (lines 59–83, the table, the triangle and parallel-pair equality cases) is **not used** by the
claim. I checked its logic but did not rely on it.

### (a) σ_9 ≥ 4: verified
* Small-circuit reductions (lines 35–41) redone by hand. A loop costs ≥ 1 and a parallel pair ≥ 1/2 (delete
  the longer member). The triangle-to-star surgery keeps every pairwise corner distance, lowers the rank by
  one and saves ≥ (a+b+c)/2 ≥ 1/2. A new circuit lifts to one simple circuit of the same length: the third
  corner cannot lie on the rest of the circuit, because the centre is already used twice. Every increment
  σ_r − σ_{r−1} in the chain 1, 3/2, 2, 9/4, 8/3, 3, 10/3, 7/2, 4 is ≤ 1/2, so these cases never go below the
  bound. Rank 8 follows from rank 7 by the longest-edge inequality: (21/20)(10/3) = 7/2. Rank 3 (K4 has a
  triangle) and rank 2 are also fine.
* Kernel lists: ref1_kernels.py → ref1_kernels.out. It uses its own DFS circuit enumeration and its
  own validity and isomorphism-invariant code. The g6…g16 lists are connected, cubic, simple and
  triangle-free, and pairwise non-isomorphic (all invariants distinct). Their counts are 1, 2, 6, 22, 110, 792.
  Sub-counts are consistent with the known census: girth ≥ 5 gives 1, 2, 9, 49 at orders 10–16; girth 6 gives
  only Heawood at 14 and one graph at 16. ref3_census.out gives bipartite counts 1, 1, 2, 5, 13, 38.
  **QUOTED (from memory, not checked here):** OEIS A014371 gives 792 connected cubic graphs of girth ≥ 4 on
  16 vertices, and A006823 gives the bipartite counts. With pairwise non-isomorphism this makes the list
  complete. It does not depend on the terse correctness proof of graphs.py (lines 47–49), which I could not
  fully verify.
* LP certificates (p6…p16) re-verified exactly against my own circuit lists. The checks are dual loads ≤ d,
  primal feasibility, and Σa = Σx. The minima are 9/4, 8/3, 3, 10/3 and 4; 23 graphs attain 4, and the next
  value is 73/18.
* σ_9 = 4 also agrees with the value Kennard–Wiemeler–Wilking give, as quoted in THRESHOLDS.md. I could not
  consult that paper.

### (b) Density reduction: every inequality redone
* Deletion step: P(x deficient | x ∈ W) ≤ b(1 − (m−1)/(v−1))^{b−1}, and v ≤ n ≤ 5m − 9 gives a ratio of at
  most 4/5. The bound e^{1/5}(8 ln m + 1)m^{−3/5} is ≈ 0.63 at m = 3202 and decreasing ✓.
* Loss bound. The text's 32 log m + 5 < m/12 is correct but slightly wasteful: the exact loss is
  q(b−2) + m − 1 < 32 m ln m + m. At m = 3202 the margin is 263.3 < 266.8 ✓. From this, t > 0.9m ✓.
* Shrinking with credits: at most m²/(6(i−3)) tight vertices, and their at most m²/(3(i−3)) neighbours are
  fewer than i − 2 once i > 3m/5 and m > 113 ✓. This holds with coincident marks (credit 2) ✓. Cycles with
  ℓ < d or ℓ = d are excluded by maximality ✓.
* Rank < 400: σ_r/r^{1/3} is nondecreasing, because (x/(x−1))³ ≥ (x+3)/x with x = 3r−3; checked. This gives
  σ_400 ≥ 14.17, so the order would exceed 5m ✓.
* d = 1: B − C(t,2) = (d−1)(m−2+t)/2 ✓. With fewer than 400 missing pairs, at least 2401 vertices are
  universal ✓. The size-3 completion with distinct marks works ✓. Rank 10 is impossible because
  (54/13)k − 9 > 4k + 1 for k > 65 ✓. Contracting an edge at z keeps the graph simple (there are no
  triangles) and keeps girth ≥ k ✓.

### (c) Construction: verified independently
* Graph 9 of g16 is the displayed E ✓. It has 399 circuits. The 14 tight circuits have U = 50 and P = 1; every
  other circuit has U ≥ 52, and all U-lengths are even. The ranges are P(C) ∈ [−2, 6] and |P(C) − 1| ≤ 5 ✓.
* Direct check (ref1_kernels.out): for **every k in [1875, 20000]**, aU + bP with k = 50a + b and
  b ∈ [−25, 24] has positive lengths, total 4k, girth ≥ k and no (k+2)-cycle. Beyond 20000 the analytic
  bound 2a − 125 ≥ 3 (a ≥ 64) applies. Subdivision gives 4k − 8 vertices and 4k edges; the bridge gives
  B + q + 9 edges ✓.
* Bridge lemma redone: mixed cores need at least 3 clique vertices plus a cycle on the D side; cores inside D
  are single cycles, since rank 2 needs ⌈3k/2⌉ − 1 > k + 2 vertices for k ≥ 7 ✓.

### A question from the lab: "bound 6450" in check.out
The value comes from check.py line 85: `D*(3+(D//(2*h))*error)+D` = D·(4 + ⌊D/(2h)⌋·M), where M is the larger
of max|P_e| and max|P(C) − h|. It is the **generic** sufficient cutoff for the catalogue's claim "h is
sufficient for large k" (RESULT line 83). It assumes only that non-tight circuits exceed D by at least 1 in
U-length, so it needs a ≥ 3 + 25·5 = 128, i.e. k ≈ 6450. For graph 9, check.py line 88 separately asserts
that non-tight U-lengths are ≥ 52, a gap of **2**. That gives a ≥ 64, i.e. k ≥ 3175 for the construction, and
my direct check shows the construction already works from k = 1875. So 6450 is not the cutoff of the claimed
result. It is a loose bound for a different, unused statement and is consistent with 3200. The binding cutoff
3200 comes from the density reduction (32 ln m + 5 < m/12), not from the certificate.

### Issues (claim 1), all minor
1. RESULT line 9 says files are in `work/`; they were delivered in another folder, and the scripts hard-code `work/`
   paths. This is packaging only.
2. Completeness of the 16-vertex kernel list rests on the orderly-generation argument (lines 47–49, terse) or,
   as I used it, on the quoted census count 792. It should cite the count explicitly.
3. RESULT line 83 ("a sufficient cutoff at most 6450") is easy to misread as the cutoff of the theorem; see
   above.
4. The face table, the triangle case ("requires and suffices that 6 | k", line 41) and "h sufficient for large
   k" are not needed for Q_9 and were not exhaustively rechecked. Their face-dimension logic (check.py
   `checkface`) is sound: the positive weights W force every R-row tight on the whole optimal face.
5. The cutoff 3200 is far from sharp (the construction works from 1875). This is not an error.

---

## Claim 2: saving at Q_8 is exactly 8 for 17 ≤ k ≤ 23

### Framework: checked
* Q_8(k) ≤ q = 55, 56, 62, 65, 68, 72, 76: I rechecked the REPORT8 §1 Heawood rows with my own code
  (ref3_census.out). Heawood has 213 circuits (28, 21, 84, 56, 24 by length). In each case the lengths
  are ≥ 2, the girth is k, there is no (k+2)-cycle and the added edges minus q equal 8. At k = 22 the root
  cycles are ≥ 23. The identification argument (RESULT line 214) is correct: a mixed core needs at least 3
  clique vertices and k further vertices. free.py `data()` uses exactly these q.
* Minimum degree ≥ 3 at q* = Q_8 (delete a vertex of degree ≤ 2 to get saving 8 at q* − 1) ✓. Padding with
  leaves at a vertex outside S changes no cores. The program uses degree ≥ 3 only for attachments: c ≥ 2l,
  3l ≤ u in case 0, and the g ≥ 5 contraction ✓.
* The case split 0/1/2/3 is exhaustive. With i ≤ m − 3 only case 0 occurs. With d ≥ 3 maximality excludes
  adjacency and P3. With d = 2, adjacency would give an m-core ✓. The A/Z branching is exhaustive ✓.
* No statement of THRESHOLDS.md or REPORT8.md is used as an input except the witness arrays, which are
  verified directly. σ_j ≤ 9 comes from claim 1. The Moore bound for average degree (G) is
  Alon–Hoory–Linial; the sketch given is the standard proof ✓.

### Every function of free.py read against its lemma
`star`, `extend`, `hereditary` (including order m), `G` (Moore bound and rank bound), `X`, `shrink`/`sh`
(L(i,x) with the corrected middle term), `interval`/`zcap` (largest core J below the end of a run),
`shift`, `glue` (union growth and forest replacement, lost edges ≤ zcap(j) − j + ⌊j/min L⌋), `sm` (v ∈ Z,
v − 1 ∈ Z degree-two set, J-split, pendant adjustment with w ≥ 3 guaranteed), `second` (two-term cap; the
lim loop is valid because true caps are monotone in order; w = 1 fix), `deep0` (capgap, the C(v) ≤ 3v rule
for v > 7, the J-split with degree sums), `maxcross`, `pairs`, `squares`, `cross_bad`/`core_bad`
(non-backtracking walk counts, multiplicities 3/1 and 2w(w−1), leaf recursion), `patterns`/`drops`
(singletons marked, bad blocks ≤ 2(p − z′) − (y − 2 + z′), distinct bases, star cap j + d − 2), and
`trial`/`search`/`ok`. All are sound **except one**:

**Issue 2.1 (the most serious, harmless): case-3 degree test mis-stated.** free.py line 360,
`elif 2*b-2*z-c>l*cap: return False`, matches RESULT line 208 ("2b − 2z − c ≤ lP"). The justification
"summing the internal degrees of T" gives 2e(T) ≤ lP with e(T) = b − z − c_actual ≥ b − z − c. So the valid
rejection is 2(b − z − c) > lP. The code rejects in more cases than proved, which is an unsound pruning.
Repair: replace c by 2c (ref_free_fix1.py, one-line change). Rerun for k = 17…23
(ref_free_fix1.out): **every count is identical** to the author's (nodes 22771, 8675, 13987, 12503,
11493, 12145, 12639; full and capped counts the same; zero survivors). The conclusion stands once RESULT
line 208 and free.py line 360 are corrected.

### Independent tests (none of them is a proof)
* Positive control, ref_free_control.py → .out: saving 8 (E − 1 edges) on the K_{k+1} branch at k = 17
  and 22, with the rank-9 skip removed. The search keeps the real witness alive (1 survivor each), so it does
  not kill an existing graph.
* Positive control, ref_free_small.py → .out: at k = 2, 3, 4, where the tables give saving 9 at Q_8, the
  search reports survivors, as it must.
* Cap stress test, ref2_stress.py → .out (seeds 614, 7, 8): greedy near-extremal graphs at orders 7–11
  with random forbidden sets never exceed zcap, small, deep, glue, second or hereditary; some reach the caps
  exactly. Greedy girth-g graphs on up to 30 vertices and the known cages stay within G. Bipartite cut tests
  pass, and 2806 random shrink runs never get stuck above sh(t,s).
* drops/patterns test, ref4_drops.py → .out (4 seeds, about 5300 cases): for random tight cores with
  two marks, drops never excludes the real block structure, and its cap is ≥ the cap computed from the real
  blocks.

### Further issues (claim 2), minor
2.2. RESULT line 9 / the scripts: as in claim 1, the paths say `work/`, but the files were delivered in another folder.
2.3. In `sm`, the half-order attachment bound is safe only because w ≥ r − j ≥ 3 (RESULT line 220 says so).
     I confirmed this holds for every call.
2.4. The many lemmas are stated very tersely (e.g. the "glue" increment rule and the pendant adjustment). I
     reconstructed each proof. A human reader would need fuller write-ups.
2.5. The controls in controls.py are weak above order 6 (80 random graphs at density 1/2). My stress
     tests are stronger but still not exhaustive.
2.6. Confidence is limited because roughly 400 lines of intricate pruning code carry the result and I found
     one real slip. A second implementation by another party would raise confidence.
