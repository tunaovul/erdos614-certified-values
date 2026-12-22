# Referee report on EXPLICIT.md (Erdős 614, explicit jumps)

Referee: Claude (Opus), hostile-referee brief of PROMPT.md. All programs were run in a copy
(the scripts open `work/...`), one at a time, with `python3 -I` and assertions on. My own scripts are
`ilp10.py`, `ilp10z.py`, `kern18.py`; their outputs are `ilp10_[abc].out` and are quoted below.

[Referee: Claude Opus 5.5, on [../EXPLICIT.md](../EXPLICIT.md) by GPT-6.3 Astra. PROMPT.md and PROBLEM_PROMPT are the
task files of the two sessions; REGIME.md and KOCH.tex are explained in [../README.md](../README.md). The referee's
own programs and outputs are not in this repository. The repair of Claim 2 proposed below has been applied; see
[../repair/](../repair/SECTION_N_FIXED.md).]

## Verdicts

| Claim | Verdict | Confidence in verdict | Most serious issue |
|---|---|---|---|
| 1. Complete clique regime + switch for k >= 4625; C = 2^48, C' = 11 | **GAP** | 70% | E (no light option forces parity) rests on "finite observations" QUOTED from REGIME.md §§4.3–4.4. That file is unrefereed and is not among the inputs I was given, and E is load-bearing at every m. The 4627 <= m < 55000 chain (H–U) is too compressed to check in full. I found no error in it. |
| 2. Q_9(k) = 4k − 8 for k >= 69 | **CORRECT WITH REPAIRS** | 80% | N, "Minimum degree eight … at least .48 … 1/2 + 5/256": the expected repair cost is 5/128, not 5/256, so the guarantee is 59/128 ≈ .461. The A column survives because every row has T <= 30 (repair below). |
| 3. Q_10(k) = (42k + v_{k mod 10})/10 − 9 for k >= 70 | **CORRECT WITH REPAIRS** | 80% | The metric part checks out independently. The claim inherits the N repair, because it uses N/capfive (and F) for the full-clique regime up to b + Q_10 − 1. |
| 4. Finite formulas for Q_11, Q_12, …; small exact ranges (k = 738 up to n = 124713) | **GAP** (formulas) / correct with repairs (small ranges) | 70% | Q_j = Σ_{x<=D+2j}(1 − A_j(x)) is just the definition evaluated by brute force over all templates. It holds only where Claim 1 holds, it cannot actually be evaluated, and no Q_11 value is produced. The k = 738, n <= 124713 range is short.out row m = 740: it reproduces, with the Claim-2 repair. |

## Claim 1 — explicit regime and switch for k >= 4625

### What I checked and found sound
- **Switch arithmetic (G).** I re-derived it from scratch: P − B − q = ⌊(q − D)/2⌋. Spacing >= 4 between clique jumps (from A with t = 5) makes A_j(D + 2j) monotone in j, so J is well defined. At q* = D + 2J + 1 there is a tie, at q* + 1 parity wins strictly, at q* + 2 there is at most one more tie, and after that parity gains 2 per 4 steps while the clique gains at most 1. The formula for Q_j with j <= J and j > J follows. Correct, given the maximum formula.
- **C' = 11.** Within the proved range the switch n is at most b + D + 2R + 1 <= m² + 10 m log m − 5m + O(1) < m² + 11 m log m. Correct.
- **C = 2^48 (J).** I checked the numerical chain: l > 2^48/50, R > 2^48, 2^41 R < m < R², 1000 g² < m, n > R^300. The Kneser/filling count works: |A| >= R/(64·10^6), d_0 <= 768·10^6, at most 1.536·10^9 summands, and the total cost is well below 2^41 R. The bad-edge induction (bad edges <= m² + 2u) is a valid replacement for Koch's asymptotic step. J follows Koch §"Orders through (log N)^3" faithfully.
- **D surplus lines.** The .166 = .5 − .334 bookkeeping is right. So are the heavy-vertex count (16(.0631N − 2) > 1.008N gives <= 15) and the size inequalities. audit.py reproduces: 54650 < 55000 (D), 16636 < 17000 (H), 18034 < 18500 (I), and 4626 at U.
- **E endgame.** Given the quoted observations, the PROVED parts are fine: surplus > −2, T_0 <= 539 with e(T_0) <= 2|T_0| + 55, the enlargement cost 6(surplus + 2), and the pair classes. The parity conclusion e(H) <= C(|Z|,2) + 1.5(n − |Z|) <= P, with |Z| = 1 + [m odd], is correct.
- **Q, counting charged additions.** The degree sum of S is at most e(U_1) + e(U_2) + #(edges to vertices outside both cores), and disjoint 3-vertex non-reversing paths give <= n/3 of the latter. Correct for r >= 5.
- **T, four-vertex trees.** A failed growth leaves a tree component of order <= 3 in H' − U_1. Orders 1 and 2 are supported additions to U_1. Order 3 has exactly 4 incident edges, and 4 < 3·1.334 contradicts inclusion-minimality. Disjointness gives an addition of size <= 7 < r + 1. Correct; the coefficient .25 + 2·.0044 = .2588 in U follows.
- **M, class argument.** The final m-core built from at most ⌈m/30⌉ classes with >= 2 pairs each is correct.
- **Q, contact method.** Searches are made before deletion. The longest interval between contacts is reserved, and each exposed end is supported by its search's last off-cycle edge. Costs (4 − j)(c − 1) and charge y = w + 1 − ⌊w/(j+1)⌋ match contact.py.
- **Reproducibility.** I re-ran audit.py, contact.py (30 s), pending.py (73 s), arcs.py, fractions.py and intermediate.py. All outputs are identical to the stored .out files. Table rows in K, M, P, Q and R match the outputs, e.g. support 3336 at (U, h, cap, z) = (26, 72, 108, 56). In contact.py, d_0 = min(D, b'(U+2) + …) and the costs 8d_0 − 6 match the text of K/M.

### Issues
1. **(Major, verifiability) REGIME.md is quoted but not available.** The unavailable steps are:
   - E §"QUOTED (REGIME.md §§4.3–4.4)": the relative-peeling observations (existence of a supported exterior subset and an optional vertex; at most five consecutive degree-two vertices on a path; the triangle-plus-pairs structure; the "failed-start" bound n/a).
   - G "row criterion and switch arithmetic" (the arithmetic I re-derived; the A_j test also follows from Koch's Expansion).
   - A's last sentence (two cycles need >= ⌈3k/2⌉ − 1 vertices; this is also in Koch).

   PROBLEM_PROMPT allowed citing REGIME.md, but it is itself an unrefereed proof, and PROMPT.md does not list it as an input. As things stand, the parity half of the theorem depends on an unchecked document at every m >= 4627. Koch's "Small remainder"/"Pair forest" argument is related, but it is asymptotic and does not supply the explicit witness size 16L + 110 used in E, I, K, M, Q and U.
2. **(Minor) Borrowed explicit constants in J.** J's QUOTED block takes explicit constants from Koch's proof text rather than his lemma statements: "at most 1.05v clean edges avoid V", "p >= 1/24", the two-end probability ((pR)² − pR)/(2R²), "a <= t²", "w <= t + da". The brief requires derived constants. They are easy to derive. For example, Moore at girth > R with u <= 2^l gives mean degree <= 1 + 2^{1/32}, hence <= 1.011v. For p, Σ_{V*}(d_x − 2) >= min(|V*|, b/4 − |V*|) >= b/12. Repair by writing these out.
3. **(Minor) Floating point in certified inequalities.** audit.py checks several of them in floating point (B's table, C, D, H, I, Q, and U's surplus .166 − .0631 − 164/1683 − 3/4627 − .0044 > .0003). The margins are large (U: .000407 vs .0003), so nothing changes. The certificate standard, however, asks for exact arithmetic. Repair with `fractions`.
4. **(Minor, wording) C, "Adjoin all exterior vertices with two or more neighbours in X to X itself … Discard these edges when contracting X."**
   - The argument is correct only if **X itself** is contracted and the enlarged set X ∪ Y_multi is used solely to bound e(X) + e(X, Y_multi).
   - If one contracts the enlarged set, as "adjoin … to X itself" suggests, root cycles through Y_multi lift only to cycles 2 longer, and the claim "girth > h" fails by 2.
   - State this explicitly.
5. **(Unverified) Compressed steps.** These I could not fully re-derive in the time available:
   - H's spacing inequality r + 2 <= 3s + 6 + t − 1 and the depth D_a;
   - K's branch-length/bivalent-count depths for b' = 2, 3;
   - P's delayed-activation recursion (the invariant p + t <= h with cap 3h/2);
   - Q's "emergency" forcing (4·550 and the claim that 550 bounds the cost per unit increase);
   - the I/K simultaneous-packing bounds |T_0| <= 139 and <= 135.

   Each is plausible and consistent with the code. Taken together, they are a long chain of one-sentence PROVED claims written by the same model family, with no independent check.

Verdict: **GAP**. I found no mathematical error, but the proof as supplied is not complete and checkable: the quoted REGIME steps cannot be checked, and much of the chain is compressed. I estimate about 60% that the theorem is true exactly as stated.

## Claim 2 — Q_9(k) = 4k − 8 for k >= 69

### Structure (checked)
- **Upper bound.** NINTH_opus Corollary 3 (k >= 40): B_k of order 4k − 8, rank 9, girth k, no (k+2)-cycle, joined to K_{k+1} by a bridge. Quoted correctly.
- **Lower bound.** First, the full-clique formula is exact up to n = 5m − 17 (q = 4k − 8). This comes from N (short.out rows 75 <= m <= 850, all asserted >= 5m − 17), from U/capfive (71 <= m <= 77) and from NINTH_opus Theorem 1 (m >= 740). Second, Koch Lemma 16 (q + j >= kσ_j + 1, whose proof I checked in KOCH.tex) together with σ_9 = 4 gives q >= 4k − 8.
- **Saving exactly 9.** σ_10 >= 54/13 forces k <= 6.5 for a saving of 10 at 4k − 8.
- **Smaller orders.** N's certificate uses n only as an upper bound on the order (Moore terms, deg(z) bound, λ, J). Every inequality is monotone in the order, so smaller orders are covered.

### Code-versus-text audit (smallcap.py, short.py, capfive.py)
- **dense().** It implements B as adapted in N:
  - start x = B − b − ⌈.26m²⌉;
  - largest stuck size from 3i² − 22i <= 8x (I re-derived p >= 3i²/8 − 2.75i);
  - girth > 2h with h = ⌊(m − i − 1)/2⌋;
  - Moore in the form (n + 2y)^h <= n^{h+1};
  - stop at 2x < d_0(m − 7 − d_0), from L >= d(m − 7 − d)/2;
  - the d >= 1 test d(m − 6 − 2d) >= s + d + 1 with s = ⌊n/⌊(m−2−d)/2⌋⌋⌈(d+2)/2⌉ (I re-derived 2L >= d(m − 6 − 2d) and the deg(z) bound);
  - the deletion exponents ⌊(⌊(k−1)/2⌋ − 1)/2⌋ (unrooted) and ⌊(⌊(k−1)/2⌋ − 3)/2⌋ (rooted, sharpened). I checked the sharpening argument: only the marked path can have length 3–4.
- **cap().** It is exactly .26m² + 1 + (m−T−4)/π + n(n^{1/h_0} − 1)/2 < B − b, with π = (T − 2h_0)(T − 2h_0 − 1)/(T(T−1)), tested by integer powers. I re-derived C as used here: |X| >= T + 3, filling by the 2h_0 unused options, and the closure accounting with X contracted.
- **test().** It implements the saturation:
  - W = B − b + 1 − ρ − (A − b·min(ρ,7)) − (ρ − 1)n, with λ = W/(2h − 3);
  - the J recursion ⌊(n + A + C(J,2))/λ⌋, which I re-derived from the closure bound;
  - the BFS growth factors ρ − 1 (one lost contact) and ρ − 2 (two lost contacts);
  - stop cost 2d − 1 per end, segment/rotation sizes as in L, and the minimum future cost h for a trial charge.
- **capfive.** Its edits are justified:
  - n → n − b in the charge numerators: a closed core of size u has <= n − u leaving edges, and e(X) <= A − 7(b − u);
  - 2h − 3 → 5, and increments min(r + 1, 5 − r);
  - the relaxation "total = m suffices" is never used: every passing total is < m (m = 71: 70; m = 72: 70/71; …).
- **Reruns.** capfive.py gives identical output. 14 spot rows of short.out reproduce exactly (m = 60, 71, 74, 75, 76, 100, 150, 300, 449, 450, 600, 739, 740, 850), each maximal (n + 1 fails). Over all 791 rows: total < m everywhere, n >= 5m − 17 for every m >= 75, and max T = 30.

### Issues
1. **(Error, repaired here) N "Small-set bound underlying a row".** The text reads: "Minimum degree eight in a set below m now permits at least .48 times its order in independent removals, … expected final fraction at most 1/2 + 5/256."
   - With permanent probability 1/2 and 8 listed neighbours, every deficient vertex, permanent or not, must be repaired. The expected number of additions per vertex is 2·2^{-8} + 8·2^{-8} = 5/128, not 5/256. The guarantee is 59/128 ≈ .461, so the program's v = ⌊(25T − 1)/12⌋ is not justified as written.
   - Repair: since the number of options is an integer, some outcome has >= ⌈59v'/128⌉ options. So T options are excluded whenever v' > 128(T − 1)/59, i.e. v' <= ⌊128(T − 1)/59⌋.
   - That bound is <= ⌊(25T − 1)/12⌋ for every T <= 30 (checked T = 6..30). It is larger only from T = 31 on.
   - All rows of short.out and capfive have T <= 30, so the A column is a valid upper bound and every certificate stands. The text and the formula in cap() must be corrected.
   - (C's analogous constant (2·.65 + 14·.35)·.65^13 for m >= 450 is correct.)
2. **(Cosmetic) smallcap.dense's doubling search** (`lo = 2*lo + 1` after testing lo + 1) can return an x that is not the true maximum. It is always >= the true bound, so the result is conservative and valid; it is only loose.
3. Claim 2 inherits the quoted dependencies: NINTH_opus (two AI referees), Koch Lemma 16 (unrefereed preprint, short proof checked here) and Koch's Expansion criterion (checked).

Verdict: **CORRECT WITH REPAIRS** (fix 1).

## Claim 3 — closed tenth threshold for k >= 70

### Independent checks (my code, not the author's)
- **Kernel and metric.** `ilp10.py` uses my own circuit enumeration on Z: 771 simple circuits, minimum V-length 10, 36 tight, ΣV = 42, combinatorial girth 6. So σ(Z) <= 21/5.
- **Rooted model.** I wrote it from the rooted tests (lengths >= 1): leaf/bridge root; root inside edge e with equal or different labels (L_e >= 2); root at a cubic vertex with all 5 label patterns. Representatives are taken under Aut(Z) (order 12; 5 edge orbits, 5 vertex orbits). I solved each case with HiGHS MILP and lazy binaries for the "≠ k+2" disjunctions, then re-checked every solution exactly in integers.
- **Result.** For **k = 70..89, 118, 122, 128, 132, 300, 301, 302, 303, 308, 409**, the least q equals the claimed Q_10 exactly, and the instance is infeasible at Q_10 − 1. The minimum is attained by a bridge, or by a root on an edge (edge orbit 5) when r = 8.
- **Zero edges.** `ilp10z.py`: below the threshold, a girth-k metric on Z exists only for r = 2, 8 (W = Q_10 + 8). Every such metric has all edges >= 7 (>= 13 at k = 128, 132), so there are no zero edges and the root has degree <= 3. This matches O's positivity claim (min x >= −3) and makes my case list complete.
- **Completeness of the kernel survey.** `kern18.py`: the author's generator yields 455 connected cubic girth->=5 graphs on 18 vertices, pairwise non-isomorphic (distinct invariants), none bridged. A bridged one needs >= 22 vertices, since each side of a bridge has >= 11 at girth 5. 455 is the known count (OEIS A014372), so the list is complete. An independent float LP gives Z = 4.2, the next 4.25, all others >= 4.2857; this agrees with survey.out.
- **Short-circuit kernels.** Kernels with a loop, a parallel pair, a triangle or a quadrilateral cost >= σ_9 + 1/4 = 17/4, by deleting a longest edge of that circuit. Correct.
- **Consistency.** σ_10 = 21/5 >= 54/13 (NINTH_opus/NINTH_astra). Q_10 = σ_10 k + 1 − 10 + v_r/10 agrees with Koch Lemma 16, with equality exactly at 10 | k, consistent with Koch's denominator criterion. (42r + v_r) ≡ 0 (mod 10) for all r, and Q_10 > Q_9 = 4k − 8.

### Audit of tenth.py
- I re-ran it; the output is identical.
- The relaxation to the 36 tight circuits is a valid lower-bound relaxation.
- HY = 0 is the right image condition, since every non-pivot circuit's coefficients sum to 1 because all tight V-lengths are 10.
- The 1024 chord parities exhaust Y mod 2.
- Packings w are verified (w >= 0, Aᵀw = 10·1, Σw = 42), so wᵀY = v and the search is bounded. The branching ("some later increment must have the opposite sign in a violated row") is complete.
- Integrality is tested via 20·A_P^{-1}.
- r is determined by v and parity.
- **Root test.** These are necessary conditions, which I re-derived for each split type:
  - (1,·): no excess 2;
  - (2,2) on an edge, and (2,3) at a vertex: the edge test (not both excess 0 and excess 1 on circuits through the edge);
  - (3,2), (4,1): the vertex test;
  - (3,1) is dominated.

  All 21 sub-threshold candidates fail it.
- **Constructions.** They are checked at a = 7 and are monotone in a: tight excesses do not depend on a, other circuits gain (V(C) − 10)·a.

### Remaining dependence
- The full-clique regime up to b + Q_10 − 1 is needed:
  - capfive for m = 72..77 (passes at n = b + Q_10);
  - short.out rows m >= 78 (asserted 5n >= 26k − 28 in tenth.py);
  - F for m > 850.
- I re-derived F: peeling degree <= 11, then 2p random options, then lollipop supports with 4p(4p+1) + 2p <= m (430 <= 450, 612 <= 624), then Moore with mean degree > 8 and girth > 2p. Correct, given C.
- The claim therefore inherits the Claim-2 repair.

Verdict: **CORRECT WITH REPAIRS**. The metric/rooted part is the most solid result in the file.

## Claim 4 — later thresholds and small ranges

1. **(Gap/overstatement) G's "finite arithmetic formulas for all thresholds".**
   - Q_j = Σ_{x=0}^{D+2j}(1 − A_j(x)) is the definition of Q_j rewritten. A_j(x) is a search over all multigraph templates with <= 2j kernel vertices, lengths up to k + 3 ≈ 4628 and labels in [b].
   - It is a decision procedure, not an explicit formula; it is infeasible for j = 11 already, and no value of Q_11 or later is given anywhere. (The author concedes "no efficient runtime".)
   - Its validity for k >= 4625 rests entirely on Claim 1, so it inherits Claim 1's gap.
2. **S's second list.**
   - This is Koch's Theorem 13 residue/cone argument, H = (4D)^D, transplanted:
     - beyond Koch's range;
     - without his separation hypothesis (correctly replaced by edge deletion to rank exactly j, which preserves zero charge);
     - with label partitions capped at b classes.
   - Plausible, but only sketched, and it rests on Koch's unrefereed proof. Same evaluability caveat as item 1.
3. **S's explicit comparison 0 <= R_m − E_{m+1} <= 120 log² m and the lower count a <= J.** I did not check these line by line; they are not needed for the other claims.
4. **Small ranges.**
   - "k = 738 up to n = 124713" is exactly short.out row m = 740 (n = 124713, P = 3020, T = 30, total 739 < 740). It reproduces, and it stands with the Claim-2 repair (T = 30 is the last value where the corrected bound is no worse).
   - L/M/R tables reproduce (fractions.py, arcs.py, intermediate.py identical), but I did not referee their proofs in detail.

Verdict: **GAP** for the "exact finite formulas for Q_11, Q_12, …" part (conditional on Claim 1 and not explicit). The quoted small exact range is **correct with the Claim-2 repair**.

## Log of runs (all under 2.5 minutes each)
- Reruns: tenth.py, capfive.py, audit.py, contact.py, arcs.py, fractions.py, pending.py and intermediate.py all reproduce their .out files exactly (timings aside). The short.out row spot check is `spot.py`.
- ilp10.py: k = 70..89 and 9 larger k, all equal to the claimed Q_10, none feasible earlier (`ilp10_a.out`, `ilp10_b.out`, `ilp10_c.out`).
- ilp10z.py: sub-threshold metrics exist only at r = 2, 8, and all are positive.
- kern18.py: 455 distinct kernels; LP minimum 4.2 (Z) unique; second value 4.25.
