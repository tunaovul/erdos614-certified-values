> Report of a separate AI referee session on REPORT2.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report B on `REPORT2.md` (Erdős #614): sections 4, 5, 6, 8

Reviewer: independent session (Claude Fable 5.2), did not write the proof. Date 2026-12-18.
Scope: §4 (bridge, theta, K_4 subdivision, small k), §5 (settings T, W, D; §5.1, §5.2, §5.3), §6 (T and
Theorem 2, D and Δ, §6.3), §8 (X(20,9) ≤ 43). Theorem 1 (§3), the band theorem (3), the exact tables and
the §2 tools were taken as inputs; where they are used I checked the hypotheses at the point of use, and I
re-derived or brute-forced the parts of §2 that my sections lean on most (§2.4, the rule `gir`, formula (4)).

## Verdict

**No fatal or substantive gap found in §§4, 5, 6, 8.** Every inequality I checked by hand holds, the
verifier implements what §5.2 and §8 describe and its pruning rules are sound, and every claim I could
brute-force independently came out as stated. The issues below are all cosmetic. The result remains
conditional on (3), the two-solver tables, Theorem 1 and the §2.3 rank bounds (5) with their two refinements,
which were outside my scope.

## Issues

No FATAL issues. No FIXABLE issues (nothing that needs a new argument).

COSMETIC

1. §5.3, notation. The letter `h` is used for three different things (h_0 = ⌈k/2⌉, ⌈0.68m⌉ in the sparse
   case, ⌊(R+2)/2⌋ in the dense case) and `a` for two. Fix: rename the sparse-case pair to (a_1, h_1) and
   the dense-case one to h_R.
2. §5.3, zero-slack constants. `(3m)^{3/2}/2 ≤ 0.15 m^2` holds with equality exactly at m = 300, and
   `b ≥ 0.245 m^2` holds at m = 300 with a margin of 0.75 (before the +1.5 that was dropped). Both are
   correct and the downstream comparisons (0.241, 0.24, 0.33) have real slack, but a reader will stumble.
   Fix: say "with equality at m = 300" or start the tail at a rounder cutoff.
3. §5.3, sparse case, x > 0. The displayed bound uses "+3", which is u − (r−1) + 3 = u − r + 4 with
   r = m − x. That is the right worst case over (3), (1), (2) (it is (2) at u = 3r−7), but the text does not
   say which of the three formulas is being bounded. Add one sentence.
4. §6.2, d = 1. "If equality in the bound is possible ..." reads as if W were only applicable at equality.
   The W argument at parameter m−2 works whenever U has no (m−2)-core and u ≥ m−1 (it needs only
   b ≥ C(m−3) + u − m + 3, the band value). The logic is right; the wording is not.
5. §8 uses the parity argument of §7.2 (forward reference) for the rank-4 bound "at least 14 vertices at
   girth 7". I re-derived it: for a fixed pair of rows of the K_{3,3} weight matrix the three 2×2 sums
   add to an even number, so each row pair needs total ≥ 22, hence 4W ≥ 66, W ≥ 17, v ≥ 14. Correct, but
   §8 should carry the two-line argument itself since §7 is a separate claim.
6. §8, first screening. For d ≥ 3 the disjoint-neighbourhood argument gives 3|T_U| ≤ u (the neighbours are
   unattached); the text and code use the weaker 2|T_U| ≤ u. Sound, just not sharp.
7. §2.5 / verifier `P`. Rule 3 applies (2) only for r ≥ 10 although (2) is also available at r = 8 (table)
   and r = 9 (after §8). Conservative, hence sound.
8. Reproduction. The verifier must be run with the working directory set to the folder containing
   `materials/exact_1.md`. [Fixed in this repository: the scripts find the table themselves.] Runtime here was 144 s, not ~100 s.

## Line-by-line checks (by hand)

§4. Bridge lemma: a mixed core needs ≥ 3 clique vertices and its outside part contains a cycle (forest
argument, only the bridge endpoint may have inside degree 1), so order ≥ k+3. Also correct when the core
does not use the bridge. Theta: J(m) vertices, J(m)+1 edges, cycle lengths k, k or k+1; whole order equals
k+2 only for k = 5, 6. K_4 subdivision: 2k−2 vertices, 2k edges; core orders k, 2(k−x), 2k−1−x, 2k−2 over
x ∈ {x,y,z}; the excluded values x = k/2−1 and x = k−3 are avoided by both parameter families for k ≥ 7.
Small k: recomputed the savings from `materials/exact_1.md`: (1,1,2,3), (1,3), (1,2,2,3), (1,1,2,2,3), (1,1,2,2,3) for
k = 2..6 from q = k, so first saving 3 at q = 5, 4, 7, 9, 10; for k = 7 the table gives 1,1,1,2,2 for
q = 7..11. All table cells quoted in §1 agree with the file.

§5 opening. E − (2n−4) identity and positivity; existence of an (m−1)-core in W via (3) for N ≤ m−4 and
(1) at m−1 for N = m−3 (needs m−1 ≥ 6 and m−2 ≤ J(m−1), both true for m ≥ 7); the two m = 6 cases
(X(7,5) = 10 < 12; the N = 3 argument with the closed 4-core and 12 − C(l) + l). Formula (8).

§5.1. Independence for d ≥ 2. Rule (9) for d = 1: a non-removable vertex is adjacent to a degree-2 vertex,
each degree-2 vertex covers two vertices, so at least ⌈(t−2)/2⌉ = j degree-2 vertices and
s ≤ C(t−j) + 2j. b ≥ 2l and b ≥ 6u/5 in D. The four bullets: W (rank ≤ 1 on ≤ g vertices, p ≤ h_0 − 1 ≤ t−3,
forest with a leaf outside); D (u+1 < 2g−2, at most u+2 edges versus 3u/2); T, d = 2 (peel ≤ 3 vertices,
2g+4 < 3g); T, d = 1 (N = 2g−3: 2g−2 < A_4, p = 0, rank-3 refinement; N = 2g−2: only g = 8, equality
structure, every vertex on an 8-cycle). In each bullet the hypotheses of §2.4 (t ≥ 5, closed, p ≤ 2t−7, and
p ≤ t−3 for the strengthened form) hold.

§5.2. Compared the text with `gir`, `impossible`, `test`, `third`, `stability` line by line.
- `gir`: the three comparisons are exactly v < A_2, A_3, A_4; the fallbacks (v²/4, v√(v−1)/2 via `isqrt`,
  P(v,4), 2 + gir(v−1,g) when v < M(g)) are valid upper bounds; `M` is the cubic Moore bound.
- `impossible`: tests each maximal forbidden run [a, g−1] with a = 3 or 2(a−1) < g against
  gir(v,g) + C(a−2); this is (4). Skipping runs that fail the hypothesis only loses rejections.
- `test`: rule 1 uses girth ≥ d+1 of the contraction (needs maximal order, which holds for d ≥ 3); rule 2:
  L is the largest l with C(u) − C(l) + l ≥ E − hi, found by a downward scan, which is right even though
  l − C(l) is not monotone; (9) is tested at `lo`, the lower end, as it must be; b is bounded using `hi`,
  s using `lo`; the `delta` and `small` extras are applied only inside the independence branch; rule 3
  uses R = m for d ≤ 2 (no maximality) and R = t+1 for d ≥ 3.
- Intervals in `third`, `stability`, `base9` match the table in §5.2, d runs to m−3, both endpoints N for
  T, every N for D, N = m−3 for W.
- Leaf padding for W: adding leaves on S keeps s, closure, avoidance and σ; the padded test uses no
  minimum-degree bound (the 6u/5 rule is `delta` only); rule (9) is applied to the padded graph, where its
  proof still holds. The steps that need minimum degree (existence of the (m−1)-core is degree-free; the
  §5.1 W bullet) are run on the original graph. Sound.

§5.3 (m ≥ 300). Rechecked every constant: s > 0.33m², t > 0.8m for d ≥ 4; b ≥ (m²−6m+3)/4 ≥ 0.245m²;
r²/2 + 2m + 3 < 0.241m² for r ≤ 0.68m+1; X(3r−7,r) = C(r−1)+2r−3 ≤ 1.012r²/2 for r ≥ 90; averaging gives
< 0.2382m²; 2(m−1−h) ≤ m−a; girth ≥ 0.7m gives rank ≤ 1 on t < m vertices; the algebra
t + C(x−1) + C(m−1−x) + u − m + x + 4 = C(m−1) − x(m−1−x) + u + 5 − d; x(m−1−x) ≥ 3(m−4) > u + 4 − λ.
Dense case: orders 3..h in S including the d = 2, m even exception; [R−h, m−3] absent in U; (10); the
identity b − C(x) ≥ x(m−2−x) + λ for d = 1, 2 and the step t−x−2 ≥ 2 against +2 for d ≥ 3; d ≥ 4:
3m−12+λ > u+3; W: p ≤ m−3+h_0 ≤ 2t−7; D: 6u/5 > u+2 and (9) from s ≥ C(t) − 2m; T d = 3: two unattached
vertices; T d = 2: p ≤ m−3 ≤ 2t−7; T d = 1: p ≤ 2m−8, then (9) and one unattached vertex give p ≤ 2m−9.
Every use of (2) is at an order r < m, r ≥ 10.

§6. Start: every (m−2)-core is closed and has m−2 edges. §6.1: A = C(m−2)+2+η; tail value of
P_3(u,m−2) is (1) at m−2 (u ≤ 2m−5 ≤ D(m−2) for m ≥ 9); d = 1: b ≤ m−2 + C(u−m+3) ≤ C(m−2)+1 < A;
d = 2: matching between S and K, endpoints in S independent (§5.1 applied to K), independent set in a
2-regular graph ≤ t/2, 2l − C(l) ≤ 3, gap 2m−8−⌊(m−2)/2⌋ > 0 using w ≤ m−3 at both endpoints. §6.2:
band value C(m−2)+u−2m+6, J(m) ≤ 2m−4−h_0 with equality for odd m; W at m' = m−2 ≥ 8 with outside size
u−m+3 ∈ [2, m−5], and W was proved before and independently of D; "at least three unattached" from
A > 2u−3; the exception (11,13,3): u = 15, A = 33, X(15,9) = 36, b = 36, three unattached, ≥ 33 crossing
edges, nine vertices complete to the triple, K_{3,8} is an 11-core. §6.3: step count, 2k vertices after
h_0 steps, the C(k)−k comparison; the conclusion (≤ h_0−2 missing edges) is slightly stronger than the
blind attempt's NC. G_weak and Δ as proved coincide with the statements in our second attempt ("blind attempt", not shipped).

§8. Minimum degree 3 from X(19,9) = 41; core below 9 exists; d = 1 contraction (13 vertices, rank ≥ 4,
needs ≥ 14); d = 2 contraction (≤ 18 < 23 edges); the two extra lower bounds of mode `small`;
`profiles` records exactly the mark pairs defined in §8; conditions 1–3; final step 29 > X(12,8) = 26 and
b ≤ 9 + C(5) = 19; the s = t cases (24 > X(12,7) = 22, b ≤ 7 + C(6) = 22; 25 > X(13,7) = 24, matching
bound 35 < 44).

## What I brute-forced (scripts in `thresholds/referees/report2_B/`, all written here, no shared code unless stated)

1. **Verifier rerun** (`verify_rerun.log`): "All integer checks passed", counts identical to §9
   (30/8; 140,046/1; 5,682; 6,017,934; leaf counts 129, 1795, 2479, 3025, 2931, 199, 205, 199).
2. **K_4 subdivision, k = 7..14** (`k4sub.c`): built B_0, enumerated all 2^(2k−2) vertex subsets (no
   "whole paths" shortcut), and for each of the 2k−2 possible bridge endpoints decided exactly whether
   K_{k+1} + bridge + B_0 has a (k+2)-core. Result: girth k, 2k−2 vertices, 2k edges, core orders exactly
   as in §4 (e.g. k = 8: 8, 11, 12, 13, 14), no (k+2)-core for any bridge endpoint, saving 3, for every
   k = 7..14. Same program on the theta graphs, k = 7..14: saving 2, no (k+2)-core. Negative controls:
   k = 6 with (1,2,3) and (2,2,2), k = 5 with (2,2,1), k = 4 with (2,1,1) all contain a (k+2)-core, as §4 says.
3. **Small k**: thresholds 5, 4, 7, 9 (k = 2..5) and 10 (k = 6) recomputed from `materials/exact_1.md`; saving there is 3.
4. **Singleton (10,14,1,12)** (`single.c`): all 30,240 labelled graphs on 9 vertices with 12 edges and girth
   ≥ 5 (all have minimum degree ≥ 2); every one contains a 6-core. Zero survivors.
5. **§8 enumeration** (`sig8.c`, `sec8.py`): enumerated all labelled graphs with sorted degree sequence,
   minimum degree ≥ 2, for the eight (t,s) pairs (6,890 / 26,297 / 55,557 / 62,990 / 70,457 / 1,902 / 2,193
   / 1,865 graphs), computed core orders and mark coverage with my own code, and applied conditions 1–3 twice:
   once with the verifier's `P`/`impossible`, once with my own bounds (raw table cells and known girth-5
   extremal numbers). Both times the only survivors are t = 8, s = 9, core orders {6, 8}, l ≤ 6, b ≥ 29.
   The set of signatures (core orders, full6, full7) produced by the verifier's `graphs` generator equals
   mine for all eight pairs, so the prefix-class generator loses nothing that matters.
6. **Growth lemma §2.4** (`grow.c`): all cores on t = 5, 6, 7, 8 vertices with at most 2t−7 missing edges
   (156 / 4,608 / 193,246 / 11,608,895 labelled graphs), all mark pairs, all r in the stated ranges
   (from r = 3 when p ≤ t−3), plus cores of every order 3..t. No failure.
7. **G_weak, exhaustive** (`gweak.c`): maximum edges of a core without an m-core over all labelled graphs:
   (n,m) = (7,6): 9; (8,6): 11; (8,7): 12, i.e. σ = −3, −2 (k = 4) and −5 (k = 5, N = 2), within the bound
   1 − ⌈k/2⌉ and equal to the blind attempt's data.
8. **Soundness of the rejection rules on real graphs** (`fuzz2.py`, `fuzz.py`, `impchk.py`, `girchk.py`):
   a copy of the `test` rules with E := e(H) was run on every closed core of order m−1, m−2 or maximum order
   in each of the lab's extremal certificates with m ≥ 6 (244 closed cores; for 11 of them the rules do reject
   E+1, so the test is not vacuous): no true configuration is rejected. Same on ~5,700 closed cores of random
   edge-maximal m-core-free graphs (weak test, far from the thresholds). `impossible` and `P` never contradict
   a real graph over all graphs on ≤ 6 vertices, 30,000 random graphs on 7–11 vertices and Petersen/cycle
   variants. `gir(v,5)`, `gir(v,6)` dominate the known extremal numbers and the cubic cages up to girth 12.

Not independently redone: the 6.16 million interval boxes themselves (I audited the code and its bounds, I
did not write a second implementation); the §2.3 rank bounds (5), the rank-3 designated-vertex refinement
and the g = 8, v = 15 equality statement (I checked them only for plausibility and against known extremal
numbers for girth 5 and 6); Theorem 1; the tables.

## Confidence

Given the inputs (band theorem (3), tables, Theorem 1, §2.3):
- Theorem 2 (third threshold for all k, with exact saving 3): 90%.
- G_weak for k ≥ 4: 90%.
- Δ for k ≥ 8 (and the NC consequence): 87%.

The residual doubt is mostly (a) the single unreplicated implementation of the interval test over m < 300,
and (b) the §2.3 refinements used in the T, d = 1 bullets, which this review did not re-prove.
