# Erdős #614 — the seventh threshold, episode 2: the finite range (part 2)

> Written on 2026-12-18 before the referee sessions; only file names were adapted to this repository. Words like "unreviewed" describe the state at that time. Referee report: [q7_ep2](../../referees/q7_ep2/review.md).
>
> Read it with these corrections:
> - **Inputs of the small cells.** The bound P in `s7.py` uses stage-5 and stage-6 certificates from `thresholds/q56/` (k = 14..20 and k = 18, 20..27), which no referee has checked. With refereed inputs only (`s7_inputs.py`, output in `s7_inputs_24_36.out`) the run still certifies "saving at most 6 at H_7 - 1" for k = 28 and 30..36 and "at most 7 at H_7" for k = 30..36, but no longer k = 24, 26, 29, nor the jump value at k = 28. THRESHOLDS.md separates the two.
> - Section 2 treats bridgeless kernels only. The referee checked the bridged case numerically for all girths below 700, which covers every run here; `verify7b.py` gives the same result without Section 2 (F1 and Section 4 of the report).
> - The shrink lemma is applied in `s7.py` but not needed there: the cells pass with it switched off (F2).

Date 2026-12-18. Code and logs: `thresholds/q7/ep2/`. It builds on [../PROOF.md](../PROOF.md).

## Summary

- The band left open in q7/PROOF.md (N = H_7 - 1, d = 2, p = C(t) - s >= 2t - 6) is closed by a direct argument, the **shrink lemma** (section 1): a closed core of order m-1 or m-2 missing p edges forces girth >= m - r_0(t,p) + 1 in the contraction, with r_0 about sqrt(8p/3). No bound p <= 2t - 7 is needed, so it works for every N. PROVED (short hand proof; brute-force tested).
- With this lemma and rank bounds for every rank >= 8 (path deletion from H_7), the stage-7 copy of astra's interval verifier resolves **every** cell for m = 39..657, both endpoints, zero unresolved singletons (`verify7b.py`).
- m = 30..38 fails there for a different reason (sparse excess-maximal cores, weak local-density cap). The engine of `q56/s56.py` (imported unchanged) with the same two additions certifies them (`s7.py`), except the jump value at k = 29.
- **Certified, all CONDITIONAL on the inputs listed in section 4:**
  - Q_7 = H_7 and the full stage-7 formula (saving 6 on H_6 <= N < H_7, exactly 7 at H_7): k = 28, k = 30..655, and k >= 656 (q7/PROOF.md analytic tail).
  - Q_7 = H_7 with the jump value open (saving >= 7 at H_7, <= 7 not proved): k = 29.
  - Below REPORT3's stage-6 range: Q_7 = H_7 for k = 24 and k = 26 (k = 26 also with saving <= 7 at H_7).
- So **Q_7 = H_7 for k = 24, 26 and every k >= 28**. Open: k = 15..23, 25, 27 (Q_7 <= H_7, engine leaves survivors), k = 9, 11, 12, 13 (Q_7 <= H_7, not attempted), k = 7, 8, 10, 14 (Q_7 <= H_7 + 1).
- Controls: the engine with the additions does not exclude saving 7 at H_7 or saving 6 at H_7 - 1 for k = 28..40 (graphs exist there).

## 1. The shrink lemma — PROVED

**Setting.** S is a core on t vertices missing p = C(t) - e(S) edges. Marks: none, one vertex a (the case a = b), or two distinct vertices a, b. A set X containing the marks is *valid* if every unmarked vertex of X has at least 2 neighbours in X and, for two distinct marks, each mark has at least 1 neighbour in X. A single mark has no condition. S itself is valid.

**Failure count.** Let X be valid of size i >= 4 and suppose no unmarked vertex can be removed keeping validity. A vertex v cannot be removed only if it has a *tight* neighbour: an unmarked vertex with exactly 2 neighbours in X, or (two marks) a mark with exactly 1. Let x be the number of tight unmarked vertices, y <= 2 the number of tight marks (y = 0 unless there are two marks), mu the number of marks. The tight vertices have at most 2x + y neighbours, so i - mu <= 2x + y. Each tight unmarked vertex misses i - 3 edges inside X and each tight mark i - 2; a missing edge is counted twice only if both ends are tight. Hence at least

F(i; mu, x, y) = x(i-3) + y(i-2) - C(x+y)

edges are missing. Let F(i) be the minimum over mu in {0,1,2}, y <= [mu = 2]*2, ceil((i - mu - y)/2) <= x <= i - mu (computed exactly in `shrink.py`; F(i) is about 3i^2/8).

**Lemma.** Let r_0(t,p) be the least r >= 3 with F(i) > p for all r < i <= t. Then for every choice of marks and every size r_0 <= r <= t there is a valid set of size r. (Remove vertices one at a time from S.)

**Consequence.** Let S be a closed core of order t = m-1 or m-2 in a graph with no m-core, U the rest. Then
- U has no cycle of length j for m - t <= j <= m - r_0 (a cycle on j vertices plus an unmarked valid set of size m - j is an m-core);
- no path in U on 2 <= j <= m - r_0 vertices joins two attachments (ends attached at marks a, b, possibly equal; take a valid set of size m - j; path ends gain one neighbour, distinct marks one each, an equal mark two). j = 1 is closure.
So the simple contraction H/S has girth >= g := m - r_0(t,p) + 1. It has u + 1 vertices and E - s edges.

**Use.** For d <= 2 a cell is rejected when E - s exceeds the girth-g edge bound on u + 1 vertices. On an interval [lo, hi] of s the test uses p = C(t) - lo and E - hi, so it holds throughout.

**Why it kills the band for all N > 3m.** In the band p is about 2t to 2.4t, so r_0 is about sqrt(6 t) and g = m - O(sqrt m). The contraction has N + 2 vertices and at least N + m + 5 + p edges, i.e. rank above 3m, while girth g on about 10g/3 + O(sqrt m) vertices allows rank 7 or 8 (rank bounded in general by section 2). Nothing here depends on N <= 3m: the contradiction holds as long as N + 2 vertices at girth m - O(sqrt m) cannot carry rank about 3m (HEURISTIC for how far beyond H_7 this reaches; only stage 7 was run).

**Tests (COMPUTED, `test_shrink.py`).** All graphs on 6 vertices (121 with a nontrivial claim, 2662 graph-mark instances) and random graphs on 7..10 vertices (about 214,000 instances): every claimed size has a valid set, 0 failures. Sample values: r_0(28, 56) = 14, r_0(36, 72) = 16, r_0(36, 86) = 17, r_0(100, 200) = 25, r_0(127, 291) = 30; F(8) = 12, F(12) = 35, F(16) = 70, F(24) = 176.

## 2. Rank bounds for every rank — PROVED from q7/PROOF.md section 1

W_7(g) = H_7(g) + 6. A bridgeless connected kernel of rank r+1 has at most 3r paths; deleting a longest one leaves a connected graph of rank r. So W_{r+1}(g) >= ceil(3r W_r(g) / (3r - 1)), and rank r at girth g >= 7 needs at least W_r(g) - r + 1 vertices. (r = 8 is the bound of q7/PROOF.md.) Used in `gir` for ranks 9..400.

## 3. Runs — COMPUTED

**3.1 `verify7b.py` (REPORT3 section 6 scheme at level (7, H_7)).** Copy of `q7/verify7.py` plus: the shrink test for d <= 2 in `screen`, ranks >= 9 in `gir`. Run from the repository root with `python3 -B`. Logs `run_30_200.out`, `run_201_657.out` (about 60 s).
- m = 39..657: fully resolved, both endpoints (N = H_7 - 1 with lambda = 7, N = H_7 with lambda = 8). 619 values of m.
- m = 30..38: unresolved at both endpoints, d = 1, 2 (and 3 for m <= 33). These are sparse cores, e.g. m = 38: t = 36, p = 529..535 (s about 100, excess about 60). The cap from property 3 (every m-set spans at most m + h edges, extended by averaging) is too weak when u/m is about 3 and m is small. Not the band.

**3.2 `s7.py` (engine of `q56/s56.py`).** Cell (m, N, lambda) = "no m-core-free graph on m-1+N' vertices with C(m-1)+N'+lambda edges for any N' <= N" via earliest counterexample, excess-maximal core, box test, host recursion with knowledge sets. Run-time replacements: H_7 for rank 7 (designated H_7 + 1), section 2 for higher ranks, the shrink test for d <= 2, and P with REPORT3 stages 5, 6 (r >= 23, r >= 30), the q56 certificates, and stage-7 cells certified earlier in the same run. Logs `s7_*.out`.

| k | 15–23 | 24 | 25 | 26 | 27 | 28 | 29 | 30–36 | 37–48 (cross-check) |
|---|---|---|---|---|---|---|---|---|---|
| saving <= 6 at H_7 - 1 | no | yes | no | yes | no | yes | yes | yes | yes |
| saving <= 7 at H_7 | – | no | – | yes | – | yes | no | yes | yes |

"no" means survivors remain, not a counterexample. k = 29 jump: one survivor (core of order 29 with 120 edges, the rest avoiding orders 16..27). k = 37..48 agree with `verify7b.py`.

**3.3 Controls (`control7.py`).** For k = 28..40 the same engine does not exclude lambda = 7 at N = H_7 nor lambda = 6 at N = H_7 - 1. 0 failures.

## 4. What the certificates rest on

- REPORT2 (band theorem, Theorems 1–2, tables) and REPORT3 sections 4 and 6 (exclusion scheme; stage 6 for k >= 28 gives the left endpoint and minimum degree 3 at the jump in `verify7b.py`). Refereed on our side for sections 1–4 only.
- q7/PROOF.md section 1: H_7 order formula, designated H_7 + 1, both up to finite MILP runs; under review.
- q7/PROOF.md section 3.1 (near-complete cores, p <= 2t - 7) for the d <= 2 cutoff in `verify7b.py`.
- This episode: shrink lemma and rank recursion (hand proofs above, unrefereed).
- `s7.py`: the episode-1..3 engine (q4, q4/ep2, q56), itself conditional and partly unreviewed; for k = 24, 26 also the q56 certificates at smaller orders.
- The analytic tail of q7/PROOF.md (k >= 656) is now only needed beyond m = 657; the finite scheme could be run further instead.

## 5. Status table

| Statement | Status |
|---|---|
| Shrink lemma and girth consequence | PROVED (hand proof; brute-force tested) |
| Rank r >= 8 order bounds | PROVED from the H_7 formula |
| Stage 7 complete for k = 37..655 (`verify7b.py`) | CONDITIONAL (section 4), COMPUTED |
| Stage 7 complete for k = 28, 30..36; Q_7 = H_7 for k = 29 (`s7.py`) | CONDITIONAL, COMPUTED |
| Q_7 = H_7 for k = 24, 26 | CONDITIONAL, COMPUTED |
| Saving <= 7 at H_7 for k = 29, k = 24 | OPEN |
| Q_7 for k = 15..23, 25, 27 | OPEN (<= H_7) |
| Q_7 for k = 7..14 | OPEN (upper bounds from q7/PROOF.md) |

## 6. Files (`thresholds/q7/ep2/`)

`shrink.py` (F, r_0, rank recursion), `test_shrink.py`, `verify7b.py`, `run_30_200.out`, `run_201_657.out`, `inspect_small.py`, `s7.py`, `s7_15_27.out`, `s7_27.out`, `s7_28_36.out`, `s7_37_48.out`, `control7.py`.
