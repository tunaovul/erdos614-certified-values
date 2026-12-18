# Erdős #614 — fourth threshold, residual orders (part 2)

> Written on 2026-12-18 before the referee sessions; only file names were adapted to this repository. Words like "unreviewed" describe the state at that time. Referee report: [q4_ep2](../../referees/q4_ep2/review.md). "Episode 1" is [../PROOF.md](../PROOF.md), "episode 2" is this file.

## Summary

- CONDITIONAL result (unreviewed): all eight residual orders of episode 1, m = 11, 13, 15, 16, 17, 19, 21, 23 (k = 9, 11, 13, 14, 15, 17, 19, 21), are now certified for F- (saving at most 3 at N = H_4 - 1). With episode 1, Theorem 2 (k = 8) and REPORT2 §7.3 (k >= 498) this gives **Q_4 = H_4 for every k >= 8**.
- **k still open in this line of work: only k = 7** (m = 9, the cell X(21,9)), which is handled separately and was not touched here.
- No enumeration of small cores was needed. The orders fell to three new ingredients: (i) a recursive "host" exclusion that takes a maximum-order core inside the remainder U and repeats the box test there; (ii) "knowledge" sets: the edge counts that any core of a given order in H can have, taken from the episode-1 fat-mode test and extended to dense cores of smaller orders; (iii) two sharper edge bounds (minimum-degree Moore recursion for girth, and a borderline case of the interval lemma).
- Two independent routes agree at m = 16, 19, 21, 23: the direct recursion, and the episode-1 chain with D0 = 2 where the next core is forced by the host exclusion instead of a single P bound.
- Controls: with lambda lowered by one (extremal graphs exist) the recursion certifies nothing at all 11 orders tried; the host exclusion never excludes an existing host on 106 exact table cells and 22 brute-forced small hosts.
- Everything is conditional on the same inputs as episode 1 (band theorem (3), Theorems 1–2, (11), table cells with at most 20 vertices, X(20,9) = 43) and on the episode-1 lemmas and code, which are under review. The new lemmas and code here are unreviewed.
- F+ (exact saving 4 at H_4) for m <= 21 and m = 23 was not attempted in this episode.
- Code: `thresholds/q4/ep2/` (`excl.py`, `chain2.py`, `control.py`, log `run_ep2.log`). `q4.py`, `residual.py` and the episode-1 logs are unchanged; `excl.py` imports `q4` and replaces `q4.gir` at run time by a pointwise smaller valid bound (see §2.1).

## 1. Setting

As in `q4/PROOF.md`: H has no m-core, n = m - 1 + N vertices, N = H_4 - 1, e(H) >= E = C(m-1) + N + 4. A *host* is an induced subgraph of H given by (v vertices, at least e edges, a set F of core orders it avoids, m in F). All cores of a host are cores of H with the same edge count.

## 2. New ingredients

### 2.1. Two edge bounds — PROVED (unreviewed)

**Minimum-degree Moore recursion.** For girth >= g >= 4 and v >= g let dl be the largest integer with n0(dl, g) <= v, where n0(dl, 2i+1) = 1 + dl·sum_{j<i} (dl-1)^j and n0(dl, 2i) = 2·sum_{j<i} (dl-1)^j is the breadth-first lower bound for minimum degree dl (the argument of REPORT2 §2.3 with dl in place of 3). A graph of girth >= g on v vertices has a vertex of degree at most dl, so gir(v,g) <= dl + gir(v-1,g). This generalises the "2 + gir(v-1,g) if v < M(g)" rule and is tight for the Heawood graph (gir(14,6) = 21).

**Borderline interval lemma.** Suppose a graph on v vertices has no core order in [a, g-1], with a >= 4 and 2a - 3 < g (REPORT2 needs 2(a-1) < g; the new case is g = 2a - 2). Two intersecting cores of order below a have a union of order at most 2a - 3 < g, which is a core, hence of order below a. So the maximal cores of order below a are pairwise disjoint. Every cycle shorter than g spans a core of order below a and so lies inside one of them. Keeping a spanning forest inside each maximal small core Q_i removes at most C(|Q_i| - 1) edges each and leaves girth >= g. Hence e <= gir(v,g) + max sum C(x_i - 1) over block sizes 3 <= x_i <= a - 1 with total at most v (`packmax`, a small knapsack). Example: a 10-vertex graph with no core of order 4 or 5 has at most gir(10,6) + 3 = 15 edges.

### 2.2. Knowledge sets — PROVED given the episode-1 fat-mode test (unreviewed)

ALLOWED[t] is a set containing the edge count of every core of order t = m - d of H. It is built for d = 1, 2, ... in turn (`chain2.knowledge`):

- Let smin(d) = max(t + 1, max over e < d of (max ALLOWED[m-e] - (d - e) + 1)).
- Claim: a core S of order t with s >= smin(d) edges lies in no core of order in [t+1, m]. Proof: a core C containing S of order t' = m - e has at least s + (t' - t) edges (the edges inside S, plus at least t' - t edges at the t' - t outside vertices, each of which has degree >= 2 in C), which exceeds max ALLOWED[t']; order m is forbidden.
- That is exactly the hypothesis of the episode-1 fat-mode box test (`q4.test(..., maxorder=False)`), which is run on [smin, C(t)] (for d <= 2 on [smin, C(t) - (2t-7) - 1]; the near-complete range is excluded analytically as in episode 1, since such S is closed). ALLOWED[t] = {t, ..., smin - 1} together with the surviving singletons.

When Z(1), Z(2) are clean this reproduces episode 1 (ALLOWED = {t}) and continues below the first failing Z: for m = 19, ALLOWED[16] = {16, 50, 51} and ALLOWED[15] = {15..50}. When Z(1) fails it still gives, for m = 11, ALLOWED[10] = {10, 15, 16}, ALLOWED[9] = {9..15, 18}, ALLOWED[8] = {8..17}. So dense cores of every order near m are excluded even where the episode-1 induction on d broke down.

### 2.3. Host exclusion `excl(v, e, m, F)` — PROVED as an algorithm (unreviewed)

Claim returned: no host on v vertices with at least e edges avoids every order in F. Steps:

1. If e exceeds an edge bound for graphs avoiding F (interval lemma, borderline lemma, P bounds), done.
2. If e > gir(v, m+1) the host has a core of order below m. Let S' be one of maximum order t (t not in F). Then the host has no core of order in F together with [t+1, m].
3. For every t, every edge count s' of S' in [t, C(t)] (intersected with ALLOWED[t]) must be excluded by the box test. The box test is the maximum-order mode of episode 1 with two generalisations: the forbidden sums use every forbidden host order j (an i-core in S' and a (j-i)-core in the rest give a j-core), and the TU rule is applied for every d (for d >= 3 no deletion is needed).
4. A singleton (t, s') that survives the box test is passed down: the rest U' = host - S' is a host with v - t vertices, at least e - s' - L edges and the forbidden set computed by the box test; `excl` is called on it (depth at most 6, memoised).

At the top level (the host is H, F = {m}) the range for d <= 2 stops at C(t) - (2t-7) - 1 by the analytic near-complete exclusion, valid because a maximum-order core is closed.

## 3. Results

All CONDITIONAL on the inputs and episode-1 lemmas named in the summary. Log: `ep2/run_ep2.log`.

| m | k | N | direct recursion `excl(n, E, m, {m})` | chain with D0 = 2 |
|---|---|---|---|---|
| 11 | 9 | 17 | certified | not applicable (Z(1) fails) |
| 13 | 11 | 22 | certified | not applicable |
| 15 | 13 | 26 | certified | not applicable |
| 16 | 14 | 28 | certified | certified |
| 17 | 15 | 31 | certified | not applicable |
| 19 | 17 | 35 | certified | certified |
| 21 | 19 | 40 | certified | certified |
| 23 | 21 | 44 | certified | certified |

- The direct recursion also returns True when the stage-4 P rule is restricted to r = 10 only (Theorem 2), so these eight orders do not depend on the episode-1 certificates at m = 12, 14, 18, 20, 22. They do depend on the episode-1 box test and lemmas (R, DL, TU, near-complete exclusion).
- The direct recursion also certifies m = 12, 14, 18, 20, 22, 24, 25 (agreement with episode 1 by a different endgame).
- Chain with D0 = 2 (m = 16, 19, 21, 23): the first core K1 (order m-1 or m-2, 2-regular, closed) exists by the episode-1 maximum-order test for d >= 3, which is re-run and asserted. The host U1 = H - K1 cannot avoid {m-2, m-1, m} (`excl`), so K2 exists; likewise K3; the final count is the episode-1 one. Example m = 23, r1 = 22: a host on 44 vertices with >= 213 edges avoiding 21, 22, 23 is excluded. As an abstract graph such a host exists (K_20 plus a forest); it is excluded because ALLOWED[20] = {20, 72, 73, 74} forbids the dense 20-core. This is the "avoid m-2, m-1, m together" tool named in episode 1, obtained from knowledge about H rather than from a new extremal theorem.
- m = 11 in words (from the `LOG` output, `python3 -B chain2.py 11 0 0 1`): a maximum-order core is a 10-core with 10 or 15 edges or a 9-core with 9 edges (s = 16 dies by the borderline lemma, the rest by the box test). In each case the rest has 17 or 18 vertices and at least 39, 34 or 42 edges, and no maximum-order core of the rest is compatible with ALLOWED and the box test; one branch goes one level deeper (a second 2-regular 9-core, leaving 9 vertices with >= 29 edges, which is impossible given the knowledge sets).

Consequence — CONDITIONAL: saving exactly 3 on 2k - 2 <= q < H_4 and at least 4 at H_4, i.e. Q_4 = H_4, for every k >= 8. For k = 7 see the separate work on X(21,9).

## 4. Controls

- PROVED as computations. Negative control: `chain2.py m -1 0` (lambda = 3, where graphs exist; knowledge built without the analytic near-complete exclusion) returns False for m = 10, 11, 12, 13, 14, 15, 16, 17, 19, 21, 23. With lambda = 3 the chain route reports Z(1..2) not clean, as it must.
- `control.py`: for each of the 106 exact cells (v, r) with r >= 4, the host (v, X(v,r), F = {r}) exists and is not excluded. For all graphs on 4 to 6 vertices and every set F of core orders with maximum m >= 4 (22 cases), the true maximum e* is not excluded and e* + 1 is excluded in all 22.
- Limits of the controls: they exercise `excl` without knowledge sets and only on small or single-order hosts. The knowledge argument (§2.2) and its interaction with the fat-mode test are checked only by the proof above and by the lambda = 3 control.

## 5. What a referee should check first

1. §2.2: the inequality "a core containing S of order t' has at least s + (t' - t) edges", and that the fat-mode test needs nothing beyond "no core containing S has order in [t+1, m]". This is the step that removes the dependence on Z(3) and on Z(1).
2. §2.3 step 3: the generalised forbidden sums (every forbidden host order j, not only [t+1, m]) and the use of ALLOWED for cores of a sub-host (they are induced, so they are cores of H).
3. The borderline interval lemma (it alone kills the 16-edge 10-vertex core at m = 11) and the Moore recursion.
4. `excl.py` replaces `q4.gir` globally; the fat-mode test in `knowledge` therefore runs with the sharper bound. This only strengthens valid bounds but means the knowledge sets are not literally the episode-1 survivor lists (they coincide on the cases printed).
5. Not done: an independent re-implementation, brute-force controls on 7 or more vertices, F+ at the small orders, Lean.

## 6. Reproduction

```sh
cd thresholds/q4/ep2
python3 -B chain2.py 11 0 0        # direct recursion at m = 11 (args: m, lambda offset, D0 = 0)
python3 -B chain2.py 11 0 0 1      # same, with the proof tree
python3 -B chain2.py 23            # chain with D0 = 2
python3 -B chain2.py 23 -1 0       # negative control
python3 -B control.py              # soundness controls for excl
```

Each run takes well under a second; `run_ep2.log` holds the output of all of them.
