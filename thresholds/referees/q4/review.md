> Report of a separate AI referee session on q4/PROOF.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report: Erdős #614, fourth threshold, finite verifier (q4/PROOF.md)

Reviewed: report `q4/PROOF.md`, code `thresholds/q4/q4.py`, `residual.py`, `run_10_500.log`. Files in `q4/ep2/` and `q4/ep2/PROOF.md` were ignored. I did not write any of the reviewed material. Scratch code for this review is in `thresholds/referees/q4/` (nothing else was modified).

**Verdict: no FATAL issue found. The certificate for F- (saving at most 3 at N = H_4 - 1), hence Q_4 = H_4, stands for k in {10, 12, 16, 18, 20} and 22 <= k <= 497, conditional on the inputs of REPORT2 (band theorem (3), Theorems 1 and 2, (11), section 2.4, tables up to 20 vertices, X(20,9) = 43). Four FIXABLE points (statement wording and exposition, none needs a new idea) and some COSMETIC ones.**

One correction to the claim as it was put to me: "saving exactly 4 at N = H_4" is certified only for k = 20 and 22 <= k <= 497 (setting F+). For k in {10, 12, 16, 18} the verifier does not certify F+, so there only "saving at least 4 at H_4, at most 3 below" (which is all that Q_4 = H_4 needs) is established. See issue 1.

## 1. What I checked by hand

### Lemma R (rank increments): correct

Statement: girth >= g, rank beta >= 4, 2(beta - 1) < M(g) imply v >= base(g) + beta - 4.

I re-derived the proof. Deleting cycle edges down to rank beta, then bridges, then isolated vertices, does not raise v, does not lower girth, and leaves minimum degree >= 2 with every edge on a cycle. A degree-2 vertex x in such a graph has both edges on one common cycle, so removing x keeps the component count, removes one vertex and two edges, and the rank drops by exactly one; the side condition is monotone in beta, so induction applies. If there is no degree-2 vertex, 2e >= 3v and e = v + beta - c give v <= 2(beta - c) <= 2(beta - 1) < M(g), against the breadth-first bound. No gap.

The base value: for g >= 7 the code uses base = H_4(g), which is stronger than A_4 of REPORT2 (5) when g = 3 mod 4. This is not stated as a lemma in REPORT2, only implied by the proof of (11). I checked that proof without the designated vertex: disconnected cases give at least 3g - 2, the planar case ceil(5g/2) - 3, the K_{3,3} case W - 3 with W >= ceil(9g/4) + [g = 3 mod 4]; all are >= H_4(g) for g >= 7. See issue 2.

Use in `gir(v,g)` (lines 63-65): with bmax = 4 + v - base, rank bmax + 1 would need v + 1 vertices provided 2*bmax < M(g); this is exactly the lemma at beta = bmax + 1. The edge bound v - 1 + bmax follows from e = v - c + rank. Correct, and only applied for g >= 5.

Lemma R' (designated vertex, rank 5): proof checked by hand, correct (the case split isolated z / another degree-2 vertex / all others of degree >= 3 is exhaustive; in the last case v <= 9 and suppression of z leaves minimum degree 3 and girth >= 6 on at most 8 vertices). Not checked by enumeration.

Near-complete cores (d = 1, 2, p <= 2t - 7): checked. d = 1, F-: contraction has H_4 vertices and rank >= 4 + p; rank >= 5 contradicts R (8 < M(k)), so p = 0 and (11) applies since p <= t - 3. d = 1, F+: rank >= 6 contradicts R, rank 5 contradicts R'. d = 2: rank >= k + 3 and R needs 2(k + 2) < M(k), true for all k >= 7. Closure of S for d = 2 comes from Z(1), which is proved first.

### Fat-core induction Z(d): correct, no circularity

Z(d) uses, for a fat core S of order t = m - d:
- closure: a vertex with two neighbours gives a fat core of order t + 1, excluded by Z(d - 1), or an m-core if d = 1;
- independence of T_U for d >= 2: Z(d - 2) or m-core;
- no core of order j in U for 3 <= j <= d: Z(d - j) or m-core (the union contains S, hence is fat);
- contraction girth >= d + 1 for d >= 4: same unions with j <= d;
- TU rule with q <= 0: Z(d - j), j = 2, 3, or m-core.

Every reference is to Z(d') with d' < d or to m-core-freeness. Nothing in Z(d) uses the chain, the maximum-order step, or Z of a larger index. "A core containing a fat core is fat" is right (a vertex of degree >= 3 keeps it). In the code, `run` proves d = 1, ..., D0 in order and stops at the first survivor (lines 213-219).

The step "every core of order in [m - D0, m - 1] is 2-regular, closed, and (order <= m - 2) has an independent attached set" follows the same way. Existence of a first core: line 209 asserts 2n - 4 < E and n < M(m + 1), so a core below m exists; either a specific order is forced by E > P(n, r1) (`ok`), or the maximum order is taken, d > D0 is excluded for every d up to m - 3 with s from t to C(t) in maximum-order mode, and every r1 in the range must give a chain (`ok*`, `finish_all`). Both branches are sound.

### Lemma DL and the TU rule: correct

DL: a low vertex (degree <= q + 1) misses >= t - q - 2 edges, so nu low vertices miss >= f(nu) = nu(t - q - 2) - C(nu). The report's proof says only "so the number of low vertices is at most nu"; this needs the remark that f is concave, f(nu + 1) > p and f(t) = t(t - 2q - 3)/2 > p, hence f > p on all of [nu + 1, t]. The code checks exactly these conditions (lines 89-92) and returns False when the increasing branch of f ends first. The exclusion count nu(q + 2) + 2 is right (closed neighbourhood of a low vertex has at most q + 2 vertices, plus two marks). After deletion low vertices keep everything, others keep >= 2. See issue 3 for the missing sentence.

Attached-path rule: for a path on j outside vertices with both ends attached, q = j - d. q >= 1: S minus q unmarked vertices plus the path has order t - q + j = m and is a core (ends get the mark and a path neighbour; the middle vertex has two path neighbours). q <= 0: S plus the path has order t + j <= m and contains S. The code calls `nopath` with q = 2 - d and 3 - d and pmax = C(t) - lo, which covers every s in the box. In maximum-order mode the q <= 0 case is forbidden by maximality instead of Z. Correct.

TU inequality: T_U independent and every vertex of U has at most one neighbour in T_U give e(U) <= w + e(W), W = U - T_U inherits the forbidden orders of U as an induced subgraph, and e(U) >= E - s - l >= base + w. So a real configuration needs some w with base <= cap(w, fu) and base + w <= cap(u, fu). The code rejects exactly when no w qualifies (line 128). Correct.

### Chain (section 3.4, `finish`): correct

Checked each term. b1: E - r1 - l with l <= u1, improved by independence when d1 >= 2 (the scan for the largest feasible L is valid although l - C(l) is not monotone at l = 0, because it takes the largest feasible value). K2, K3 are cores of H, so the Z-structure applies to them. Cross edges between two closed cores form a matching; if one core has order <= m - 2, its attached vertices inside the other are independent in a 2-regular graph, giving floor(r/2). b2 = E - r1 - r2 - m12 - 2 u2 is valid (each vertex of U2 has at most one neighbour in each closed core). Final count: e(W) <= C(w) - C(l) for l the largest attached set among the cores of order <= m - 2, those cores contribute at most c2*l, cores of order m - 1 at most w each. All valid.

Hand recomputation of one chain, m = 26, F-, (24, 23, 23): n = 75, E = 354; P(75, 24) = 347 (from saving 4 at n = 70 and four averaging steps), L = 45, b1 = 285 > P(51, 23) = 261; m12 = 11, b2 = 240 > P(28, 23) = 237; total 119 < 354. Agrees with the code. The tight steps are the forcing steps (margin 3 at the third core here), not the final count.

## 2. Audit of q4.py

Every rejection rule is a valid upper bound as far as I can see:
- `P`: rules (3), Theorem 1 (r >= 6), Theorem 2 (r >= 10), stage-4 rules, table, C4 bound, averaging; index arithmetic checked (n = r - 1 + N in each rule; J and D match REPORT2). Table cells are guarded by `n<=20` (line 45); the log lists 51 cells, largest (20, r). X(21,9) is not used.
- Induction inputs: the stage-4 rule fires only for r in `ok4m` / `ok4p`, which are filled after an order is fully certified (lines 237-238), so only for r < m, never for a residual order. `P(u, m)` can be called at r = m in the fixpoint rule (m is in `fu`), but then only (3), Theorems 1, 2 and averaging apply, which hold at order m itself. No use of F at the order in progress.
- `gir`: thresholds match A_2, A_3 and the rank-4 base; triangle-free, C4-free and girth-5 bounds; peeling below M(g).
- `cap`: maximal forbidden runs, girth bound for a = 3, interval lemma (4) for a >= 4 with 2(a - 1) < g, run reaching v closed at v + 1 (forest). Correct.
- `test`: rule 1 only for d >= 4; attachment bound; (9) for d = 1; mandatory orders; forbidden sets in both modes; TU; fixpoint. The fixpoint rule is sound (it only adds orders that every graph with the given edge count must contain) and never fired for 24 <= m < 130 in my trace.
- No vacuous checks: I traced every box at m = 40 and counted rule firings for 24 <= m < 130 (about 32000 rejections: contraction girth 11900, cap on S 8800, cap on U 5900, mandatory-versus-forbidden 3200, TU 2250, fixpoint 0). Each certified m runs 40 to 130 boxes covering the whole interval; none is empty. I recomputed the first box at m = 40 by hand (cap(39, {3..34, 36}) = 39 < 40, with the forced orders in U from Theorem 1 and the table).

## 3. Issues

1. FIXABLE (statement). F+ is certified only for m = 22 and 24 <= m <= 499. So "(13) in full" and "saving exactly 4 at N = H_4" hold for k = 20 and 22 <= k <= 497 (plus k >= 498 from REPORT2), not for k in {10, 12, 16, 18}. The report's section 4 says this correctly; any downstream summary should say "Q_4 = H_4" for those four k and reserve "exact value at H_4" for the F+ range. Fix: wording only.

2. FIXABLE (exposition, section 2, Lemma R). The base H_4(g) for g >= 7 without a designated vertex is used as if it were a stated result of REPORT2. It is not; (5) gives only A_4, and (11) is the designated-vertex version. Fix: state "girth >= g >= 7 and rank >= 4 imply v >= H_4(g)" as a lemma and give the three lines (disconnected >= 3g - 2, planar >= ceil(5g/2) - 3, K_{3,3} via the weight inequality in the proof of (11)). I confirmed the value by my own enumeration for g = 7..16 (below).

3. FIXABLE (exposition, Lemma DL). The proof needs the concavity sentence: f(nu) = nu(t - q - 2) - C(nu) is concave, so f(nu + 1) > p and f(t) > p exclude every count in [nu + 1, t]. The code implements this; the text does not say it. Also state that `nopath` returns False whenever nu reaches t - q - 2 (line 90), which is conservative.

4. FIXABLE (dependency bookkeeping, section 4). "The large orders do not depend on the small ones" is true only from about m = 130 (I reran 130..199 standalone: all certified). Below that the certificates are a genuine induction through the stage-4 rule in `P`: a standalone run starting at m = 24 fails F+ at m = 25, which passes in the full run. The first-core forcing E > P(n, r1) typically rests on F+ at order r1 (for example m = 26 uses saving 4 at order 24). So an error at one small certified order (12, 14, 18, 20, 22) would propagate upward to roughly m = 130. This is legitimate strong induction, but the report should say so, and it raises the value of an independent check of the five smallest orders.

5. COSMETIC. `P` and `gir` are memoised while `ok4m` / `ok4p` grow. Values cached before an order is certified stay at the weaker bound, so results depend on call order. This is sound (weaker bounds only) but makes runs with different starting m not comparable line by line.

6. COSMETIC. `residual.py` line 27 adds m to `ok4m` when Z(1..3) are clean, without a chain. For the orders it lists this coincides with the certified set, but the tool is not a certificate and should not be reused as one.

7. COSMETIC. Line 81 contains dead code (`if False`). The docstring lists three arguments, the program takes five. The table path is absolute. The report header says "20 run cycles, about 90 minutes"; the log footer shows 5 min 10 s for the run itself, which is consistent with section 4 but reads oddly.

8. COSMETIC (scope). Lemma R' and the F+ part of the near-complete argument are needed only for F+. They are correct by my reading but were checked by hand only.

## 4. What I reran and added

No network, no installs.

- `python3 -B q4.py 10 500 6 0 1` from the q4 folder: 5 min 19 s, output identical to `run_10_500.log` apart from the timing line (diff empty). Not certified F-: 11, 13, 15, 16, 17, 19, 21, 23. Not certified F+: 10..21, 23.
- `python3 -B q4.py 130 200 6 0 1`: all certified standalone.
- Negative control extended beyond the author's range: `python3 -B q4.py 130 500 6 -1 1`. All 370 orders fail at Z(1) in both settings, nothing certified; survivors at m = 130 are exactly s = C(t) - 140, ..., C(t).

Independent checks written for this review (`thresholds/referees/q4/`):

- `kernels.py`, Lemma R by exhaustive enumeration. All connected cubic multigraphs with loops and parallel edges on 2(b - 1) vertices for rank b = 2..7 (2, 5, 17, 71, 388, 2592 isomorphism classes, matching the known counts), edge lengths as non-negative integers (length 0 contracts an edge, which produces every kernel of minimum degree >= 3), all cycles >= g, minimum total length by integer programming, then the minimum over partitions of the rank into components. Result for g = 5..14 (g = 15, 16 up to rank 5): the minimum order for rank 4 equals H_4(g) for every g >= 7 (9 and 11 for g = 5, 6), and Lemma R holds in every case where its side condition holds (rank 5, 6, 7). The side condition is needed: at g = 5, rank 6, the minimum is 10 (Petersen) against 11. Lemma R is far from tight for larger g (for example g = 14: 34, 37, 41 for rank 5, 6, 7 against 30, 31, 32), so there is room, not risk.
- `checks.py` (a): `gir(v,g)` against the exact extremal numbers that follow from that table: 279 cells, no violation, 205 tight. (b): `gir` against the (3,g)-cages for g = 5..12 and the known values of ex(n; C3, C4) for n <= 32: no violation. (c): brute force over all graphs on at most 7 vertices: `P(v,r)`, the table cells in range, `gir`, and `cap(v,F)` for every forbidden set F: no violation. (d): Lemma DL by brute force: every core on t <= 8 vertices within the range where `nopath` is true (about 4.8 million cores at t = 8), all mark pairs, q = 1, 2, plus t = 9, 10 for few missing edges: a deletable set always exists; `nopath` is monotone in p.
- `fuzz.py`, end-to-end test on real graphs. About 45000 random saturated m-core-free graphs (5 <= m <= 9, up to 11 vertices); for every real core S satisfying the hypothesis of a mode, `test` is called at E = e(H), lo = hi = e(S), and must not reject. 120000 calls, no rejection. Sensitivity (`sens.py`): with E raised by one, 37% of the same calls are rejected, and deliberate mutations (nopath always true, cap - 1, P - 1, gir - 1) are all caught. The same for `finish` on 45000 graphs with the Z-structure: no chain found on a real graph. This last test has low power (a chain is found only when E is raised by about 4), so for the chain I rely on the hand check and on the next item.
- `chain_ref.py`: my own implementation of section 3.4 written from the text, compared with `finish` for every 10 <= m < 500, both settings, D0 = 1..6, direct and with each first order: 26460 comparisons, no difference.
- `trace.py` / `q4t.py`: a traced copy of `test` (only logging added) for the rule counts and the m = 40 walk-through.

Not done: an independent re-implementation of the whole box test; an enumeration check of R'; any exact computation of X near H_4 for a certified k (out of reach: the smallest certified case is 31 vertices).

## 5. Checklist requested by the author

1. Rank-increment lemma: proved by hand, confirmed by enumeration for g = 5..14, rank up to 7.
2. Fat-core induction: each Z(d) uses only Z(d') with d' < d and m-core-freeness. Confirmed in text and code.
3. Deletion lemma and attached-vertex rule: correct; brute-force confirmed for t <= 8; one missing sentence (issue 3).
4. Chain search: correct; reimplemented, identical results.
5. Maximum-order fallback: covers every d in (D0, m - 3] with s from t to C(t). Confirmed.

## 6. Confidence

- Lemma R as stated: 98%. Lemma DL: 97%. Z-induction logic and chain accounting: 93%.
- q4.py implements the stated rules without an unsound shortcut: 92%.
- F- certified range (Q_4 = H_4 for k in {10, 12, 16, 18, 20} and 22 <= k <= 497), conditional on REPORT2's inputs being correct: 90%. Unconditional (inputs are three-referee but not formalised, tables are computer results): about 80%.
- F+ range (exact saving 4 at H_4 for k = 20 and 22 <= k <= 497), conditional: 87%.

The result remains computer-assisted and unformalised; no Lean statement or proof is involved: a refereed certificate, not a formal proof.
