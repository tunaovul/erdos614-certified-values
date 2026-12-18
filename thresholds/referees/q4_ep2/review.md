> Report of a separate AI referee session on q4/ep2/PROOF.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report: Erdős #614, fourth threshold, residual orders (q4/ep2/PROOF.md)

Reviewed: `q4/ep2/PROOF.md`, `thresholds/q4/ep2/{excl.py, chain2.py, control.py, run_ep2.log}`.
Not reviewed (by instruction): the episode-1 box test and lemmas (R, DL, TU for d <= 3, near-complete exclusion, chain accounting), except where episode 2 uses them in a new way.

**Verdict: no error found in the episode-2 material. Accept as CONDITIONAL, with three documentation fixes (F1–F3). No FATAL issue. The result still stands or falls with the episode-1 review and the REPORT2 inputs.**

Confidence that the episode-2-specific steps (knowledge sets, host recursion, the two edge bounds, the D0 = 2 chain) are correct as coded: about 88%. Confidence in "Q_4 = H_4 for all k >= 8" as a whole is lower and is not mine to give: it also needs episode 1 and REPORT2.

## 1. The points I was asked to check

### 1.1 Knowledge-set inequality — TRUE for every core containing S

Claim: if S is a core with s induced edges and T is any core with S inside T, then e(T) >= s + (|T| - |S|). No single-vertex growth is needed.

Proof. Let O = T \ S, with e_OO edges inside O and e_x edges between O and S. Every vertex of O has at least 2 neighbours in T, so 2 e_OO + e_x >= 2|O|. Hence e(T) - e(S) = e_OO + e_x >= (2 e_OO + e_x)/2 >= |O|. This also covers T = S plus a disjoint core.

Brute force: all graphs on 4 to 8 vertices (one degree-sorted labelling set covering every isomorphism class), every nested pair of cores: 230,588,273 pairs, 0 violations.

Derivation of ALLOWED, not circular: ALLOWED[m-d] is computed for d = 1, 2, ... and uses only ALLOWED[m-e] with e < d. `q4.test` never reads ALLOWED; `X.ALLOWED` is filled only after `knowledge` returns. The only other input is P, whose stage-4 rule uses certificates at orders strictly below m. I reran all eight orders with the certificate list cut to [10] and to the empty list: all eight still return True. So the eight orders do not depend on the episode-1 certificates at 12..22, and not even on the stage-4 rule at r = 10.

The smin formula is right: s >= max ALLOWED[t'] - (t' - t) + 1 gives s + (t' - t) > max ALLOWED[t'] for each t < t' <= m - 1, and order m is absent. Survivors of the test stay in ALLOWED, and they feed the next smin, so the sets are conservative.

### 1.2 Fat-mode test needs only "no core containing S has order in [t+1, m]" — CONFIRMED

I went through every rule of `q4.test(..., maxorder=False)` and listed what it uses:

- closedness of S: a vertex with two neighbours in S gives a core of order t+1 containing S;
- T_U independent for d >= 2: core of order t+2 containing S;
- (9) for d = 1: uses only that H has no m-core;
- U has no core of order 3..d: S plus that core has order t+j <= m and contains S (the inequality of 1.1 covers this disjoint-union case);
- contraction girth >= d+1 for d >= 4: cores of order t+i-1 or t+i containing S;
- sums: an i-core in S plus an (m-i)-core in U is an m-core (uses only that H has no m-core);
- TU rule for d <= 3: an m-core, or a core containing S of order t+j <= m;
- fixpoint rule: same sums.

Nothing uses "fat" beyond lo >= t+1, and smin >= t+1 always. Nothing uses Z(d') directly.

One point the report does not state (F2 below): for d = 2 the analytic near-complete exclusion needs S closed, and when Z(1) fails this closedness comes from s >= smin, not from Z(1). I checked that the near-complete range starts above smin(2) at all eight orders (m = 11: 25 against 16; m = 17: 82 against 43; others have more room), and the code is safe in any case because values below smin are kept in ALLOWED.

### 1.3 Recursive host exclusion — VALID

- The statement `excl` proves is about induced subgraphs of H (when ALLOWED is non-empty), not abstract graphs. Every host that occurs is induced: H, host minus a core, H - K1, H - K1 - K2. So a core of a host is a core of H with the same edge count and ALLOWED applies.
- Choice of a maximum-order core at every level: `_excl` returns False unless e > cap(v, {3..m}) = gir(v, m+1) (or the forest bound if m > v). Past that point the host has a core of order in [3, m]; m is in F, so there is a core of order below m, and one of maximum order t exists. t is not in F, and orders t+1..m are absent. The loop covers every t not in F. This holds at every depth because m stays in every forbidden set passed down (fu contains F2, which contains m).
- Box test at a sub-level: closedness, independence, contraction girth, forbidden sums over every j in F2, TU. I checked each against "host has no core order in F2 = F plus [t+1, m]". The generalised sums are correct (disjoint union of an i-core in S and a (j-i)-core in U is a j-core of the host). The TU rule for d >= 4 is new here and correct: a path on 2 or 3 outside vertices with attached ends, together with S, is a core of order t+2 or t+3 <= m.
- Passing a surviving singleton down: U = host - S has u vertices, at least b edges, avoids fu, and is induced in H. If no such induced subgraph exists the singleton is dead. Valid. Depth cut-off and memoisation only lose strength (a False from the depth limit is conservative).
- Top-level cut hi = C(t) - (2t-7) - 1 for d <= 2: a maximum-order core is closed, so the episode-1 near-complete argument applies. Not even needed: all eight orders also return True with `top=False`.
- Chain with D0 = 2: K2 and K3 exist because the host cannot avoid {m-2, m-1, m}; r2, r3 <= r1 is justified by K1 having maximum order; K2, K3 are 2-regular and closed by Z(1), Z(2); the final count is the episode-1 formula over a superset of cases.

### 1.4 The two edge bounds — BOTH PROVED

Moore recursion. n0(dl, g) is the standard breadth-first bound for minimum degree >= dl and girth >= g (it holds for minimum degree, not only regular graphs). n0 is strictly increasing in dl (checked for g = 4..39, dl = 2..12), n0(2, g) = g and n0(3, g) = M(g). So for v >= g the loop finds the largest dl with n0(dl, g) <= v, minimum degree >= dl+1 is impossible, and deleting a vertex of degree <= dl gives gir(v,g) <= dl + gir(v-1,g). Correct.

Borderline interval lemma (no core order in [a, g-1], a >= 4, g >= 2a-2). Proof checked by hand:
1. Two intersecting cores of order < a have a union of order <= 2a-3 < g; it is a core, so its order is < a.
2. Hence two distinct inclusion-maximal cores of order < a are disjoint (otherwise their union is a larger core of order < a).
3. The vertex set of a cycle of length < g is a core of order < g, hence < a, hence inside one maximal small core Q_i; all its edges are inside G[Q_i].
4. Replace each G[Q_i] by a spanning forest. This deletes at most C(x_i - 1) edges (sum of C(b_j - 1) over components <= C(x_i - 1)). Any cycle of length < g that remained would be a cycle of the original graph, so it would lie inside one Q_i, which is now a forest. So girth >= g.
5. e <= gir(v, g) + max sum C(x_i - 1), block sizes 3..a-1, total <= v. `packmax` computes exactly this.

The lemma is true. `capBL` scans runs the same way as `q4.cap`; a run that reaches v closes at g = v+1 with the forest bound, which is fine.

Brute force: for every v <= 9 and every non-empty set F of orders in [3, v] (246 sets), the true maximum e*(v, F) satisfies e* <= cap, e* <= capBL, e* <= capP. capBL is strictly smaller than cap in 27 of them and never wrong. Separately, a pruned exhaustive search on 10 vertices: no graph with no core of order 4 or 5 has 14 or more edges; the maximum is 13 (59,040 degree-sorted labellings reach it). So the report's example bound 15 is valid and not tight. Also no 10-vertex graph avoiding orders 5, 6, 7 has 16 edges (bound 16).

### 1.5 Monkey-patch of q4.gir — VALID at every (v, g)

The new function is min(old gir, dl + new gir(v-1, g)) for g >= 4, v >= g, and the old value otherwise. The second term is a valid bound for every such (v, g) by 1.4, so validity does not depend on which arguments occur. `_gir0` recurses through the patched global name, which is also valid. No cached value predates the patch (nothing calls gir at import). Checks: equals the exact extremal number for all v <= 9, g <= v+1; is at least the edge count of 18 known cages and incidence graphs (Petersen, Heawood, McGee, Tutte–Coxeter, Hoffman–Singleton, ...); is at least the literature values of ex(n; C3, C4) for n <= 32 and ex(n; C3, C4, C5) for n <= 26 (those two lists are quoted from memory).

### 1.6 Reruns

- All 24 runs behind `run_ep2.log` (8 direct, 4 chain, 11 negative controls, `control.py`) rerun; output is byte-identical to `run_ep2.log`.
- The claims "also certifies m = 12, 14, 18, 20, 22, 24, 25" and "True with the stage-4 rule restricted to r = 10" reproduced.
- Without ALLOWED all eight orders return False. So the knowledge sets carry the result; the check in 1.1–1.2 is the critical one.

## 2. Independent checks I added (scratch in `thresholds/referees/q4_ep2/`)

1. `enum.c` + `check.py`: every graph on 4..9 vertices.
   - A: edge bounds, as in 1.4.
   - B: `excl` without knowledge on 1,500 existing hosts (v <= 9, every F, and m both equal to max F and larger than v, which exercises d >= 4 paths the report's control never reached): 0 wrong exclusions.
   - C: knowledge sets on real graphs. For every 5 <= m <= n <= 9 and every edge threshold E up to X(n, m), I rebuilt ALLOWED with the same recipe (general N, no analytic cut) and compared with the true (order, edge count) pairs of all cores of all m-core-free graphs with at least E edges: 3,758 realised pairs, 0 outside ALLOWED, while ALLOWED rules out 481 edge counts in total (so the test is not vacuous). `excl` with these ALLOWED sets on 228 existing top-level hosts: 0 wrong exclusions.
2. `extremal.py` + `cores.c`: explicit lambda = 3 graphs for m = 11 and m = 13 (K_{m-1} plus a subdivided K4 through one clique vertex, verified m-core-free by complete enumeration of cores). All their cores lie in the lambda = 3 knowledge sets. Weak test: few cores fall in the knowledge range.
3. `subhost.py`: 600 random induced subgraphs of those graphs as hosts, with random forbidden sets, with and without knowledge: 7,200 `excl` runs, 0 wrong exclusions. Also weak (random subsets are sparse).

Limit: none of this reaches the real regime (27 to 66 vertices) exhaustively. Soundness there rests on the proofs above.

## 3. Issues

No FATAL issue.

**F1 (FIXABLE, report §2.2).** The proof of the inequality is one clause and reads as if vertices were added one at a time. Replace by the counting argument in 1.1 and say it holds for every core containing S, including S plus a disjoint core (this is what forbids orders 3..d in U).

**F2 (FIXABLE, report §2.2).** For d = 2 with Z(1) failing, the near-complete exclusion needs S closed; state that this follows from s >= smin, and add an assertion in `chain2.knowledge` that C(t) - (2t-7) >= smin when d = 2 (true at all eight orders; without it the code is still safe, only the text is incomplete).

**F3 (FIXABLE, report §2.3 and `excl` docstring).** State that `excl` with non-empty ALLOWED proves a statement about induced subgraphs of H, not about abstract graphs, and that every host in the recursion and in the chain is induced. The docstring "no graph on v vertices" is true only with ALLOWED empty.

**C1 (COSMETIC, `q4.P` docstring).** "Only called with r below the order m in progress" is no longer true: `capP` calls P(v, m). Harmless: for r = m only the band theorem, Theorems 1–2, table cells and the averaging rule can fire, since m is never in `ok4m` (CERT is filtered to x < m).

**C2 (COSMETIC, `chain2.py`).** The chain route does not assert that a core below m exists (2n-4 < E, n < M(m+1)); episode 1 asserts it in `run`. True at all eight orders (checked).

**C3 (COSMETIC, proof tree).** `LOG` prints only surviving singletons, so "the proof tree" for m = 11 is not a certificate that can be checked without rerunning the code. A dump of every box with the rule that killed it would make an independent re-implementation possible.

**C4 (COSMETIC, report §4).** The controls in `control.py` stop at 6 vertices and never use ALLOWED or m > v. The checks in section 2 above could be added to the repository.

**C5 (COSMETIC, report §2.1).** The borderline bound is not tight (10 vertices, orders 4 and 5 absent: true maximum 13, bound 15). So at m = 11 the entries 15 and 16 in ALLOWED[10] are both impossible for a core avoiding orders 4 and 5. Not an error; worth a remark.

## 4. What remains conditional

- Episode-1 box test and lemmas R, DL, TU (d <= 3), near-complete exclusion, chain accounting: under separate review.
- REPORT2 inputs: band theorem (3), Theorems 1–2, (11), table cells up to 20 vertices, X(20,9) = 43.
- k = 7 is untouched. No Lean.
