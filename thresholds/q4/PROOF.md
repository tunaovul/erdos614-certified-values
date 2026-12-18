# Erdős #614 — fourth threshold, finite verifier (part 1)

> Written on 2026-12-18 before the referee sessions; only file names were adapted to this repository. Words like "unreviewed" describe the state at that time. Referee report: [q4](../referees/q4/review.md). "Episode 1" in later files means this folder; the orders left open here are done in [ep2/PROOF.md](ep2/PROOF.md). The referee asked for three clarifications (the rank-4 base value in Lemma R, the concavity step in Lemma DL, and that certificates below about m = 130 build on smaller certified orders); they are explained in the report and not repeated here.

## Summary

- Goal: show saving at most 3 at N = H_4 - 1 (setting F-: lambda = 4), and as a bonus saving at most 4 at N = H_4 (setting F+: lambda = 5), for 10 <= m < 500 (m = k + 2), to join the m >= 500 proof of REPORT2 §7.3.
- CONDITIONAL result (unreviewed): the new verifier `q4.py` certifies F- for every m in {12, 14, 18, 20, 22} and every m with 24 <= m <= 499; m = 10 is Theorem 2. With §7.1 (attainment) and §7.3 (m >= 500) this gives **Q_4 = H_4 for k in {8, 10, 12, 16, 18, 20} and every k >= 22**.
- F+ (exact saving 4 at H_4, i.e. (13) in full) is certified for m = 22 and 24 <= m <= 499.
- RESIDUAL (not certified): k in {9, 11, 13, 14, 15, 17, 19, 21}, that is m in {11, 13, 15, 16, 17, 19, 21, 23}; plus k = 7 (cell X(21,9), treated separately in `thresholds/x21_9/`). The surviving configurations are listed exactly in §5.
- The asymptotic steps of §7.3 were replaced as follows: the 0.2m/0.6m windows by the box verifier of §5.2 run in a new "fat core" mode; the dense-side endgame (low-degree vertices, b <= l/2 + 3w) by an exact rule (TU) based on a deletion lemma (DL); the rank bound (12) by an exact rank-increment lemma (R); the three-core removal by an exact chain search with matching and independence accounting.
- Three new elementary lemmas (R, DL, fat-core reduction) are proved below. They and the verifier have not been refereed. Conditional inputs are the same as REPORT2: band theorem (3), Theorems 1 and 2, (11), the two-solver tables up to 20 vertices and X(20,9) = 43 (REPORT2 §8).
- Negative control: with lambda lowered by one (where extremal graphs exist) the verifier fails at all 120 tested orders 10 <= m < 130, as it must.

## 1. Setting and what is proved

Notation as in REPORT2: C(v) = v(v-1)/2, m = k + 2, core = vertex set inducing minimum degree >= 2, X(v,r), H_4 = ceil(9k/4) - 3 + [k = 3 mod 4]. H is an m-core-free graph on n = m - 1 + N vertices with e(H) >= E = C(m-1) + N + lambda.

- F-: N = H_4 - 1, lambda = 4. A contradiction proves X(m-1+N, m) <= C(m-1) + N + 3 for N <= H_4 - 1 (padding by leaves), hence Q_4 >= H_4; §7.1 gives Q_4 <= H_4.
- F+: N = H_4, lambda = 5. A contradiction proves saving exactly 4 at H_4.

Call a core *fat* if it has more edges than vertices, i.e. it is not 2-regular. A core containing a fat core is fat (a vertex of degree >= 3 keeps degree >= 3).

**Statement Z(d)** (for a fixed m, N, lambda): H has no fat core of order m - d.

**Scheme.** For some D0 (the verifier finds D0 in {3, 4}):
1. Z(1), ..., Z(D0) hold. Proved in increasing d; Z(d) may use Z(d') for d' < d.
2. Hence every core of order in [m-D0, m-1] is 2-regular and closed in H (a vertex with two neighbours in it would give a fat core of the next order, or an m-core).
3. A core of order in [m-D0, m-1] exists: either E > P(n, r) for some r in the range, or a maximum-order core below m is taken and all orders t = m - d with D0 < d <= m - 3 are excluded by the box verifier in maximum-order mode (the mode of REPORT2 §5.2, R = t + 1).
4. Chain: remove three such cores K1, K2, K3 and count edges (§3.4).

## 2. New lemmas

### Lemma R (rank increments) — PROVED (unreviewed)

Let g >= 5 and let base(g) be a valid lower bound for the order of a graph of girth >= g and cycle rank >= 4 (base = A_4 = ceil(9g/4) - 3 from (5); for g >= 7 the sharper base = H_4(g), which is what the proof of (11) gives when no vertex is designated; referee C confirmed this value by enumeration for g = 7..26). If a graph has girth >= g, cycle rank beta >= 4 and 2(beta - 1) < M(g), then it has at least base(g) + beta - 4 vertices.

Proof. Induction on beta; beta = 4 is the base. Let beta >= 5. Delete cycle edges until the rank is exactly beta, then delete all bridges (rank unchanged), then delete isolated vertices. Every remaining edge lies on a cycle and the minimum degree is >= 2. If some vertex has degree 2, delete it: it lies on a cycle, so the number of components is unchanged, two edges and one vertex disappear, the rank drops to beta - 1, and induction gives v - 1 >= base + beta - 5. Otherwise the minimum degree is >= 3, so 2e >= 3v; with e = v + beta - c this gives v <= 2(beta - c) <= 2(beta - 1) < M(g), contradicting the breadth-first bound of §2.3. ∎

Sanity check of the side condition: the Petersen graph (g = 5, v = 10, rank 6) and the Heawood graph (g = 6, v = 14, rank 8) sit exactly where 2(beta - 1) < M(g) first fails, and with one edge removed (rank 5, resp. 7) they attain the bound of the lemma with equality.

Consequence used in `gir(v,g)`: if v >= base(g), bmax = 4 + v - base(g) and 2·bmax < M(g), then a graph of girth >= g on v vertices has rank <= bmax and at most v - 1 + bmax edges. This replaces (12).

**Lemma R' (designated vertex, rank 5) — PROVED (unreviewed), used only for F+.** Girth >= k >= 7, rank >= 5, all cycles through a vertex z of length >= k + 1 imply v >= H_4 + 2. Proof: reduce as above. If z was deleted as isolated, Lemma R on the rest gives v - 1 >= H_4 + 1. If some vertex other than z has degree 2, delete it and apply (11) to the rank-4 graph, which still contains z: v - 1 >= H_4 + 1. Otherwise all vertices except possibly z have degree >= 3, so 2e >= 3v - 1 and v <= 9; suppressing z if it has degree 2 gives minimum degree 3 and girth >= 6 on at most 8 vertices, impossible as M(6) = 14.

### Near-complete cores (d = 1, 2, p <= 2t - 7) — PROVED given §2.4, (11), R, R'

As in §7.2/§7.3. By §2.4 the contraction of a closed core S of order m - 1 or m - 2 with p <= 2t - 7 missing edges has girth >= k.
- d = 1: N + 1 vertices, rank >= lambda + p. F-: N + 1 = H_4 and rank >= 5 is impossible by R, so p = 0, rank 4, and (11) with the contracted vertex designated gives N + 1 >= H_4 + 1, contradiction. F+: N + 1 = H_4 + 1; rank >= 6 is impossible by R, so p = 0 and rank 5, impossible by R'.
- d = 2: N + 2 vertices and at least N + lambda + k + p edges, so rank >= k + 3; R needs at least H_4 + k - 1 > N + 2 vertices (2(k + 2) < M(k) for k >= 8).
So in Z(1), Z(2) only s in [t + 1, C(t) - (2t - 7) - 1] needs the box verifier. This is valid for every k >= 8, with no asymptotic condition (REPORT2 needed k >= 498 for (12)).

### Lemma DL (deletion) — PROVED (unreviewed)

Let S be a core on t vertices with p missing edges, a, b two marks in S (possibly equal), q >= 1. Let nu be the largest integer with nu(t - q - 2) - C(nu) <= p, and suppose t(t - 2q - 3)/2 > p (so that no larger number of low vertices is possible) and t - nu(q + 2) - 2 >= q. Then there are q vertices of S, none a mark, whose deletion leaves every vertex with at least 2 neighbours.

Proof. Call a vertex low if its degree in S is <= q + 1. Each low vertex misses >= t - q - 2 edges, so the number of low vertices is at most nu. Delete q vertices outside the marks and outside the closed neighbourhoods of the low vertices (at most nu(q + 2) + 2 vertices are excluded). Low vertices keep all their >= 2 neighbours; all others had degree >= q + 2 and lose at most q. ∎

Use: if two outside vertices attached to S (at marks a, b) are joined by an outside path on j vertices (j = 2 or 3, the attached vertices being its ends), then S minus q = j - d vertices plus the path is a core of order m when q >= 1 (DL), and for q <= 0 the union of S and the path is a core of order t + j <= m containing S. Both are forbidden in the modes below. So under the DL conditions for j = 2, 3: the attached set T_U is independent and no vertex of U has two neighbours in T_U.

### Fat-core reduction — PROVED (unreviewed)

Assume Z(d') for all d' < d and let S be a fat core of order t = m - d. Then no core containing S has order in [t + 1, m] (it would be fat of an order already excluded, or an m-core). Consequences, all used by `test(..., maxorder=False)`:
- S is closed; for d >= 2 the attached set T_U is independent;
- U has no core of order j for 3 <= j <= d (union with S);
- the contraction of S has girth >= d + 1 (rule 1 of §5.2);
- for every core order i present in S, U has no core of order m - i, and symmetrically.
Compared with REPORT2 §7.3 (which uses only R = m for d <= 6) this adds the forbidden orders 3..d in U, which is what lets small m through.

## 3. The verifier (`thresholds/q4/q4.py`)

### 3.1. Bounds P and gir — as REPORT2 §2.5 and §5.2 with two additions

`P(n,r)`: same rules as P_3, plus the stage-4 rule X(n,r) <= C(r-1) + n - r + 4 for n <= r - 2 + H_4(r-2) when r was certified for F- earlier in the same run (r < m always when this rule fires), and the analogous F+ rule. Table cells are restricted to n <= 20 (same cells as REPORT2 plus X(20,9) = 43). `gir(v,g)`: as in §5.2, with the rank-4 threshold raised to H_4(g) for g >= 7 and with the Lemma R cap. `cap(v,F)`: the interval lemma (4) over every maximal forbidden run; a run reaching v is closed at v + 1 (no core at all, forest bound).

### 3.2. Box test for a core S of order t = m - d with lo <= e(S) <= hi

Rules 1–3 of §5.2 (contraction girth for d >= 4; attachment bound L under independence; mandatory orders via P; interval lemma on both sides), in fat-core mode or maximum-order mode, plus:

- **TU rule** (d <= 3, when DL holds for j = 2 and j = 3 with p <= C(t) - lo). With l attached vertices and w = u - l others: e(U) <= w + cap(w, fu) and e(U) >= E - hi - u + w and e(U) <= cap(u, fu). The box is rejected if no w in [0, u] satisfies base <= cap(w, fu) and base + w <= cap(u, fu), base = E - hi - u. This is the exact form of the "b <= l/2 + 3w" endgame of §7.3.
- **Fixpoint rule.** An order i is mandatory in U if b exceeds every available bound for graphs avoiding fu together with i (interval lemma and all P(u, r), r in fu + {i}); likewise in S. Forbidden sets are updated until stable. This did not remove any residual box but is sound and kept; it is slow, so it is only run for m < 64 (`FIXMAX`).

Surviving singletons are recorded, not asserted away.

### 3.3. Which steps of §7.3 were only asymptotic, and their replacements

| §7.3 step | why asymptotic | replacement here |
|---|---|---|
| "H_4 + 5 < 27k/11 - 4" (rank <= 4 via (12)) | fails below k about 36 with the +5, and is not strict at k = 11 even without it | Lemma R, valid for all k >= 8 |
| d >= 7 dense via (3.25m)^{3/2} | needs m about 440 | rule 1 with exact `gir`, maximum-order mode for d > D0 |
| sparse side, windows a = 0.2m, h = 0.6m, averaging at 3r - 7 | needs a >= 100 | box verifier with exact P and interval lemma |
| dense side, "at most four vertices of degree <= 3", 18 excluded vertices | needs t large against 2.25m | Lemma DL with exact counts, TU rule |
| removing three cores of order in [m-6, m-1] | needs 0.75m >= 31 and the m^2/2 comparisons | chain search of §3.4 with D0 in {3, 4} |

### 3.4. Chain — PROVED given Z(1..D0)

All cores of order in [m - D0, m - 1] are 2-regular and closed, and for order <= m - 2 their attached sets are independent.
- K1 of order r1: forced by E > P(n, r1), or r1 is the maximum order below m (then every r1 in the range must be handled; this is what the verifier does, marked `ok*`).
- K2 of order r2 in U1 = H - K1: forced when b1 > P(u1, r2), where b1 >= E - r1 - L (L from independence when d1 >= 2, else L = u1).
- Edges between two closed cores form a matching; if one of them has order <= m - 2 its attached vertices in the other are independent, so the matching has at most floor(r/2) edges (2-regular graph).
- K3 of order r3 in U2: forced when b2 = E - r1 - r2 - m12 - 2·u2 > P(u2, r3).
- Final count: e(H) <= r1 + r2 + r3 + m12 + m13 + m23 + C(w) + c1·w + max_l (c2·l - C(l)) < E, where w is the number of remaining vertices, c1 the number of the three cores of order m - 1 and c2 = 3 - c1.

## 4. Results

CONDITIONAL on: band theorem (3); Theorems 1, 2 and (11) of REPORT2 (refereed three times); table cells with at most 20 vertices; correctness of the lemmas of §2 and of `q4.py` (both unreviewed).

| setting | certified m | not certified |
|---|---|---|
| F- (saving <= 3 at H_4 - 1) | 10 (Theorem 2), 12, 14, 18, 20, 22, 24..499 | 11, 13, 15, 16, 17, 19, 21, 23 |
| F+ (saving <= 4 at H_4) | 22, 24..499 | 10..21, 23 |

Full run `python3 -B q4.py 10 500 6 0 1` (log: `thresholds/q4/run_10_500.log`): 5 min 10 s, final lines `not certified F-: [11, 13, 15, 16, 17, 19, 21, 23]` and `not certified F+: [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23]`. Table cells consulted: only cells with at most 20 vertices (listed at the end of the log).

Induction bookkeeping: the stage-4 rule in P is used only for orders r < m already certified in the same run; §7.3 (m >= 500) does not use (13) at smaller orders. A separate run started at m = 130 with no earlier certificates passes 130..199 on its own, so the large orders do not depend on the small ones.

Consequences:
- CONDITIONAL: Q_4(k) = H_4(k) for k in {8, 10, 12, 16, 18, 20} and all k >= 22 (k >= 498 from REPORT2 §7.3; k = 8 from Theorem 2).
- CONDITIONAL: (13) in full, X(m-1+N, m) = C(m-1) + N + 3 + [N = H_4] on 2m - 6 <= N <= H_4, for m = 22 and m >= 24.
- HEURISTIC: Q_4 = H_4 also for the residual k; no evidence against, the obstruction is weak bounds, not a candidate graph.

Negative control (PROVED as a computation): `python3 -B q4.py 10 130 6 -1 1` lowers lambda by one, where extremal graphs exist (saving 3 below H_4, saving 4 at H_4), and tests the full range s <= C(t). Nothing is certified; all 120 orders fail at Z(1) in both settings, and the survivors are exactly cores within about t missing edges of the complete graph, as the true extremal graphs require. This tests the TU rule, Lemma R cap and the fat-core rules against the known extremal family only.

## 5. Residual cases (exact)

Output of `residual.py` for F-. "Z(d): survivors (s, b)" means: a fat core S of order t = m - d with exactly s edges, U = H - S with at least b edges, could not be excluded. Z(4), Z(5), Z(6) pass at every residual m, but they presuppose Z(3).

| m | k | N | Z(1) survivors s | Z(2) survivors s | Z(3) survivors s |
|---|---|---|---|---|---|
| 11 | 9 | 17 | 15, 16 | 18 | 9, 16 |
| 13 | 11 | 22 | 19, 20 | 12, 17, 18 | 11..17, 19, 23, 24 |
| 15 | 13 | 26 | 25 | 24, 33 | 22, 25, 26, 28..32 |
| 16 | 14 | 28 | none | none | 33 |
| 17 | 15 | 31 | 42, 43 | 39..42 | 26, 27, 33..41 |
| 19 | 17 | 35 | none | none | 50, 51 |
| 21 | 19 | 40 | none | none | 57..62 |
| 23 | 21 | 44 | none | none | 72, 73, 74 |

Two different obstructions:

(a) m = 16, 19, 21, 23: Z(1), Z(2) hold and maximum order m - 3 or less is excluded, so a 2-regular closed core of order m - 1 or m - 2 exists. What fails is only Z(3), needed to force the second core (order m - 3) in the chain; with D0 = 2 the second core is missed by 2 or 3 edges (for example m = 23, d1 = 1: b1 >= 213 against X(44, 21) = 215). The Z(3) survivor at m = 23: S on 20 vertices, 72..74 edges, triangle-free, no core of order 13, 17, 19; U on 46 vertices, >= 163 edges, triangle-free, no core of order 11..19. The missing tool is a bound for graphs that are triangle-free and avoid one core order in the band (the single-order band value X(20,13) = 74 is attained only by graphs full of triangles), or equivalently a bound for avoiding the three consecutive orders m - 2, m - 1, m at once in U (the extremal graphs for order m - 2 alone contain cores of order m - 1 and m).

(b) m = 11, 13, 15, 17: Z(1) already fails on a sparse S. Example m = 11: S on 10 vertices with 15 or 16 edges and no core of order 4 or 5; U on 17 vertices with >= 33 edges, no core of order 5, 8, 11, nearly every vertex of U attached to S. By hand: S has no C4 or C5, its triangles are pairwise disjoint, removing one edge per triangle leaves girth >= 6, so s <= gir(10,6) + 3 = 15; s = 16 is impossible and s = 15 forces a subdivided K4 with all faces hexagons plus three disjoint triangles, which looks impossible but was not completed (HEURISTIC). The general form of this step is an interval lemma for the borderline case g = 2a - 2 (maximal small cores are pairwise disjoint; cost sum of C(x_i - 1)); it is not implemented. For these small S (10 to 16 vertices) an enumeration in the style of REPORT2 §8 is the natural tool.

Even orders m = 12, 14, 18, 20, 22 pass with D0 = 3; the residual orders are the odd ones up to 23 and m = 16.

## 6. Reproduction

No network, no installs; pure Python 3 with assertions enabled.

```sh
cd thresholds/q4
python3 -B q4.py 10 500 6 0 1 > run_10_500.log   # full range, prints only failures and the final lists
python3 -B q4.py 10 60 6                          # verbose: one line per m with D0, chains, box counts
python3 -B q4.py 10 130 6 -1 1                    # negative control (must certify nothing)
python3 -B residual.py                            # residual table of §5
```

Arguments: m_lo, m_hi (exclusive), maximal D0, lambda offset, quiet flag. Output line `('ok*', D0, chains, boxes)`: Z(1..D0) clean, maximum-order exclusion clean for d > D0, one chain (r1, r2, r3) per possible first order r1. The table path is `thresholds/materials/exact_1.md`.

## 7. What a referee should check first

1. Lemma R and its use in `gir` (it is the only replacement for (12) and carries the dense side).
2. The fat-core reduction: Z(d) is proved assuming Z(d') for d' < d, and the forbidden set {3..d} in U relies on it.
3. Lemma DL and the TU rule, in particular that the attached path argument needs q = j - d deletions and that W inherits the forbidden orders of U.
4. The chain accounting (matching bound floor(r/2), independence, the term c1·w).
5. The max-order fallback: existence of the first core uses the maximum-order mode for all d in (D0, m - 3].
6. Not done: an independent re-implementation; exact check of X-values near H_4 for any small k; Lean.
