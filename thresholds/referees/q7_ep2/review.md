> Report of a separate AI referee session on q7/ep2/PROOF.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report on q7/ep2/PROOF.md (Erdős #614, seventh threshold, finite range)

Date 2026-12-18. Reviewed: `q7/ep2/PROOF.md` and `thresholds/q7/ep2/` (`shrink.py`, `test_shrink.py`, `verify7b.py`, `s7.py`, `control7.py`, logs). Code of this review: `thresholds/referees/q7_ep2/`. Nothing else was modified. No network, no installs.

Scope. Taken as given: q7/PROOF.md section 1 (order formula H_7 for rank 7, designated bound H_7 + 1, rank-8 bound) and q7/PROOF.md section 3.1; REPORT2 and REPORT3 (refereed in reviews D and E); the lab engine `q56/s56.py` with `q4`, `q4/ep2`. I did not re-referee those. The analytic tail for k >= 656 is q7/PROOF.md section 3.2 and is not part of this report.

## Verdict

**ACCEPT as CONDITIONAL on the listed inputs. No FATAL issue. One FIXABLE gap in a proof (bridged kernels in section 2, closed here by a numerical check), two FIXABLE documentation points, six COSMETIC points.**

Every step that is new in this episode was re-derived and holds:
- the shrink lemma, including F(i), r_0, the three mark cases and small sizes;
- the girth consequence, with the path bookkeeping through the contracted vertex;
- the rank recursion with constant 3r, once the bridged case is added;
- the two code insertions in `verify7b.py` and the run-time replacements in `s7.py`.

All logs were reproduced exactly.

Confidence:
- **k >= 37 (that is k = 37..655, `verify7b.py`): 95%** that the episode-2 material is correct and that the computation shows what the text says, given the inputs. The conclusion has large slack (section 4 below). The unconditional truth of "Q_7 = H_7 for k >= 37" is lower and depends on inputs I was told to assume, mainly q7/PROOF.md section 1 (floating-point MILP lower bounds) and, for k >= 656, the unrefereed q7/PROOF.md section 3.2.
- **Small-m part (k = 24, 26, 28..36, `s7.py`): 90%** that the episode-2 additions and the run-time patching are correct; **about 75%** for the certificates as a whole, because they rest on the `s56`/`q4` engine, which is only partly reviewed. In this range the engine does almost all the work: the certificates do not change when the shrink test is switched off (section 5 below).

## 1. Shrink lemma (q7/ep2/PROOF.md section 1) — correct

Re-derivation. X valid, |X| = i, marks never removed. Removing an unmarked v keeps validity unless some neighbour w of v in X is at its minimum: w unmarked with exactly 2 neighbours in X, or (two distinct marks) w a mark with exactly 1. Only neighbours of v lose degree, so this is an equivalence. If no unmarked vertex is removable, each of the i - mu unmarked vertices has a tight neighbour, and tight vertices have 2x + y neighbour slots in total, so i - mu <= 2x + y. A tight unmarked vertex has i - 3 non-neighbours in X, a tight mark i - 2; a missing edge is counted twice only when both ends are tight, at most C(x + y) times. So at least x(i-3) + y(i-2) - C(x+y) edges of X are missing, and X is inside S, so this is at most p. The ranges y <= 2 only for mu = 2, y = 0 for a single mark (no condition), max(0, ceil((i - mu - y)/2)) <= x <= i - mu are right. `Ffail`, `Fmin`, `r0` in `shrink.py` and the copies in `verify7b.py` implement exactly this; the two copies are identical.

The induction is sound: S is valid for every choice of marks (minimum degree 2), and from a valid set of size i with F(i) > p one unmarked vertex can be removed. So valid sets exist at every size r_0..t.

Remarks, none of them an error:
- The bound F is not sharp (a tight vertex also needs a tight neighbour, so not all C(x+y) pairs can be missing). It is a valid lower bound, so r_0 is conservative.
- F(4) = -2 and F(5) = 0, so r_0 >= 5 always (r_0 = t for t <= 5). The text says "least r >= 3"; harmless.
- r_0(t, p) is nondecreasing in p, which the interval use needs (p = C(t) - lo is the largest p on the interval, E - hi the smallest edge count). Checked.

Values re-computed independently: F(8) = 12, F(12) = 35, F(16) = 70, F(24) = 176; r_0(28,56) = 14, r_0(36,72) = 16, r_0(36,86) = 17, r_0(100,200) = 25, r_0(127,291) = 30. All as in the text.

Brute force (my own C program `thresholds/referees/q7_ep2/shr.c`, definition of validity coded directly, own F and r_0): for each graph of minimum degree 2 and each of the 1 + t + C(t) mark choices, the set of sizes that admit a valid set was computed over all 2^t subsets and compared with the claim.

| t | graphs | (graph, marks) instances | failures |
|---|---|---:|---:|
| 4, 5, 6 | all labeled graphs | 110; 4,048; 265,496 | 0 |
| 7 | all labeled graphs (2^21) | 30,530,997 | 0 |
| 8 | all labeled graphs missing <= 12 edges (covers every nontrivial claim, p <= 11) | 2,660,656,384 | 0 |
| 9..14 | random cores, three sampling styles, p up to about 3t^2/8 + 6 | 83,100,000 | 0 |
| 8..14 | structured cores (a clique plus thin vertices of degree 2 or 3, the shape that makes shrinking fail) | 225,675,012 | 0 |

The exhaustive runs also give the true least size r*(t, p) from which all sizes exist. It is far below r_0 (for example t = 8, p = 11: r_0 = 7, true 5; t = 7, p = 10: r_0 = 7, true 6), so the lemma has slack. The author's `test_shrink.py` is much smaller (exhaustive only for t <= 6) but correct.

## 2. Girth consequence — correct

Checked against REPORT2 section 2.4 (Consequence), which has the same structure.
- Cycle in U on j vertices plus an unmarked valid set of size m - j: an m-core. Needs r_0 <= m - j <= t, that is m - t <= j <= m - r_0. Since j >= 3 >= d for d <= 2, every cycle length up to m - r_0 is excluded.
- Cycle through the contracted vertex z of length i: the part outside z is a path on j = i - 1 >= 2 vertices of U whose ends are attached to S at a and b. With a valid set X of size m - j containing the marks: interior path vertices have 2 path neighbours, the ends have 1 path neighbour and 1 mark, distinct marks get 1 from the path and at least 1 in X, an equal mark gets 2 from the path (j >= 2, two different ends). Unmarked vertices of X have 2 in X. So X plus the path is an m-core. Sizes needed: m - j for d <= j <= m - r_0, all inside [r_0, t]. This excludes cycles through z of length up to m - r_0 + 1, one more than claimed.
- j = 1 would be a vertex with two neighbours in S; this is closure, and it is also what makes the contraction simple with exactly E - s edges. Closure of the excess-maximal core is REPORT3 section 4.1 property 1 and holds after padding (leaves are attached to a vertex of U and lie on no cycle or attachment path).

So H/S has girth >= m - r_0(t,p) + 1, on u + 1 vertices with E - s edges. Correct. The arithmetic in "Why it kills the band" (N + 2 vertices, at least N + m + 5 + p edges for d = 2) is right.

## 3. Rank recursion (q7/ep2/PROOF.md section 2) — correct constant, one case missing in the proof

Constant: a kernel of rank r + 1 >= 2 has minimum degree 3, so at most 2r vertices and 3r edges (paths). Deleting a longest path that is not a bridge leaves a connected graph of rank r and girth >= g whose 2-core has at most W(1 - 1/(3r)) edges. So W_{r+1} >= ceil(3r W_r / (3r - 1)), and r = 7 gives 21/20 as in q7/PROOF.md. `wr` implements this with the right index shift. The order bound W_r - r + 1 is nondecreasing in r (checked for g < 700, r <= 400), which the sequential test in `gir` needs. Disconnected graphs are no better than connected ones (join components by a bridge), so the edge bound v + r - 2 is valid.

**FIXABLE F1 (proof gap, section 2 and q7/PROOF.md section 1.5).** The argument is stated for bridgeless kernels only. If the kernel has a bridge, the longest path may be that bridge and deleting it disconnects the graph. The case needs one more line: a bridge splits the 2-core into two 2-cores of ranks a + b = r + 1, a, b >= 1, so W >= W_a + W_b, and one needs W_a + W_b >= (claimed bound for rank a + b). I checked this for all 7 <= g < 700 and all a + b <= 400, using the exact values for ranks 1..6 (g, the theta bound, 2g, H_4 + 3, H_5 + 4, H_6 + 5) and the recursion values from rank 7 on: 0 violations, minimum slack 5 (`thresholds/referees/q7_ep2/rank.py`). So the bounds used in the code are valid in the whole range that was run (g <= m <= 657). For a statement "for every g" add the short induction (the bound grows sublinearly in r, so it is subadditive).

Sanity check against known graphs: McGee (24 vertices, girth 7, rank 13: bound 24, tight), Tutte–Coxeter (30; bound 28), Balaban 10-cage (70; 42), Tutte 12-cage (126; 54), uniformly subdivided Heawood at girth 6a (rank 8, tight). No violation.

## 4. `verify7b.py`

Diff against astra's `verify3.py`: h7 and r8; P extended unconditionally by stage 5 (r >= 23) and stage 6 (r >= 30); rank 7, 8 and ranks 9..400 in `gir`; the shrink test in `screen`; `prev` for level 7; a new main. Nothing else changed. `gir`, `bridge`, `impossible`, `local`, `screen`, `run` are otherwise astra's.

Is every rule a valid bound when N goes up to H_7 > 3m? I went through each rule of REPORT3 section 4 and section 6 looking for a hidden N <= 3m:
- Existence of a core (section 4.1): needs n < M(m+1) and E > 2n - 4. This is asserted at run time for every endpoint (`assert E>2*(m-1+N)-4 and m-1+N<M(m+1)`) and did not fire.
- Properties 1–4 of section 4.1, the independence and three-vertex-path conditions of 4.2, inequality (16), the cap (15) (`local`, needs u >= m, true), the interval lemma and the `bridge` cap: none mentions N.
- `P(v, r)`: every table line carries its own range in n (3r - 7, r - 1 + H_4, r - 1 + H_5 for r >= 23, r - 1 + H_6 for r >= 30), otherwise the averaging recursion. Only orders r < m are queried, so stage 5 and 6 are used at smaller orders only. Stage 7 itself is never fed back into P, which is conservative.
- `gir`: the rank tests are order thresholds for a given girth and do not see N; `2 + gir(v-1, g)` is guarded by v < M(g).
- The only places where REPORT3 really used the size of N are section 4.3 (near-complete cores: "H_j + 2 <= 3k - 3 < M(k)" and the rank-(j+1) bound). `verify7b.py` only uses its conclusion, as the cutoff `top = C(t) - (2t - 6)` for d <= 2, and that is q7/PROOF.md section 3.1, which I was told to assume. This is the single stage-specific input of the screen besides H_7 itself; q7/ep2/PROOF.md section 4 lists it.
- The jump test uses minimum degree 3, which needs the pre-jump result at the same m and the left endpoint (stage 6, m >= 30). Both are in place for m >= 39.

I found no rule that silently assumes N <= 3m.

Reruns (from the folder of the verifiers, `python3 -B`): m = 30..200 and m = 201..657. Output identical to `run_30_200.out` and `run_201_657.out` apart from timings: unresolved exactly for m = 30..38 with the same counts, fully resolved for m = 39..657 (619 values). `inspect_small.py 38` reproduces the numbers quoted in section 3.1 (t = 36, p = 529..535).

Independent check of the band. With `SHRINK = False` the screen leaves the q7/PROOF.md band (pre-jump, d = 2). For each such singleton I applied my own shrink test (own F, r_0 and rank recursion; reject when the rank E - s - v + 1 of the contraction exceeds the largest rank that fits on v vertices at girth m - r_0 + 1). For m = 39..657: 71,908 survivors without shrink (41,580 for m <= 500, then 6,947 + 7,480 + 8,013 + 7,888 for 501..540, 541..580, 581..620, 621..657), all pre-jump with d = 2, and every one is rejected by the independent test. The margin is very large: for example at m = 501 the contraction has rank at least 1497 while girth 449 on 992 vertices allows rank at most 9.

Slack (variants of `verify7b.py`, patched at run time):

| variant | range run | unresolved m |
|---|---|---|
| r_0 replaced by r_0 + 1, + 2, + 4 | 39..300 | none |
| r_0 + 8 | 39..140 | none |
| r_0 + 16 | 39..140 | 39..45 |
| r_0 + 40 | 39..140 | 39..75 |
| path count 3r + 3 or 3r + 30 instead of 3r | 39..300 | none |
| no rank bounds above rank 8 (`RANKS = False`), shrink on | 39..200 | none |

So the conclusion for m >= 39 survives an error of 8 in r_0, and does not need section 2 at all (the generic caps in `gir` already suffice once the girth is m - O(sqrt m)). The last two lines mean F1 cannot affect the `verify7b.py` result.

## 5. `s7.py` and `control7.py`

Patching. `S.minorder`, `S.gir`, `X.gir`, `q4.gir`, `S.emtest` are replaced by module attribute, and the engine looks all of them up as module globals at call time (also in its own recursive calls), so the replacements are effective. All replacements are valid bounds, so a mix of old and new values in caches cannot make a bound invalid. `reset()` clears the new `gir` cache. The new `minorder` returns H_7 (+1 designated) at rank 7 and the recursion bound for rank >= 8, ignoring "designated" there (conservative). `nearcomplete_ok` evaluates its inequalities per cell with these bounds, so for k = 24, 26 it does not rely on the "k >= 28" clause of q7/PROOF.md section 3.1, only on REPORT2 section 2.4 and q7/PROOF.md section 1.

The new `emtest` applies the shrink test on [lo, hi] exactly as in `verify7b.py`, bisects, and passes singletons (d <= 2) or the whole interval (d > 2) to the old test. Correct.

`setup`: OK5M = orders 16.. (q56: k = 14..20, REPORT3: k >= 21), OK5P = 23.., OK6M = {20} and 22.. (q56: k = 18, 20..27; REPORT3: k >= 28), stage-6 jump values for r >= 30, and stage-7 cells certified earlier in the same run. I compared with `q56/run56.log`: the sets match what was certified there. Only orders r < m are used. Cell semantics (a cell at N covers every N' <= N by padding with leaves; minimum degree 2 from the earliest counterexample over all N' >= 1) do not need the stage-6 left endpoint, so k = 24, 26 are not affected by the missing REPORT3 stage 6 there.

Reruns (all identical to the logs):
- `s7.py 15 23`, `24 26`, `27 27`: pre-jump certified only for k = 24, 26; jump certified for k = 26 only.
- `s7.py 28 36`: pre-jump certified for k = 28..36; jump for all except k = 29 (same survivor: core of order 29 with 120 edges).
- `s7.py 37 48`: both certified for every k.
- `control7.py 28 40`: 0 failures (the engine does not exclude saving 7 at H_7 nor saving 6 at H_7 - 1).

Variants: with r_0 + 1, with r_0 + 3, and with no rank recursion above rank 8, the outcomes for k = 24..36 are unchanged in every cell. More to the point, **with the shrink test switched off (`USE_SHRINK = False`) the pre-jump cells for k = 24, 26, 28, 30, 32, 36, 40, 48 are still certified.** So:
- the small-m certificates do not depend on the shrink lemma in practice (FIXABLE F2 below, a wording point);
- for k = 37..48 the lab engine without shrink and astra's screen with shrink reach the same answer by different routes. That is a real cross-check of the band closure there, stronger than the text claims.

The price is that the small-m results stand or fall with the `s56`/`q4` engine. The controls are the right ones (same N, lambda one lower, graphs known to exist) and they pass, which rules out gross unsoundness, but they are not a proof of the engine.

## 6. Issues

### FATAL
None.

### FIXABLE
- **F1.** Section 2 (and q7/PROOF.md section 1.5): add the bridged-kernel case, see section 3 above. Valid in the computed range by my check; the text should carry the argument.
- **F2.** Summary and section 3.2 say the engine certifies m = 30..38 "with the same two additions". Say instead that the additions are applied but are not needed there: the cells are certified by the engine with the H_7 rank-7 bound alone. This matters for the dependency list: for k <= 36 the weight is entirely on `s56`/`q4` and q7/PROOF.md section 1.
- **F3.** Section 4 should say explicitly that `verify7b.py` for m = 39..657 does not depend on section 2 (ranks >= 9) and has slack 8 in r_0, and that `s7.py` cells do not use the stage-6 left endpoint. Both make the result easier to trust and are cheap to state. Also state the range of g for which the rank bounds were validated (g < 700) if F1 is handled numerically.

### COSMETIC
- C1. Lemma: "least r >= 3" — in fact r_0 >= 5 always since F(4) < 0 and F(5) = 0.
- C2. Section 1 tests: the text says random graphs on 7..10 vertices; `test_shrink.py` runs 7..12. Its counters `tot`, `ng` are not reset between t = 5 and t = 6 (no effect: t = 5 has no nontrivial claim).
- C3. "F(i) is about 3i^2/8": true to leading order; the minimum sometimes sits at the other end x = i - mu for small i (F(8) = 12 comes from x = 8). No effect.
- C4. Consequence: cycles through the contracted vertex are excluded up to length m - r_0 + 1, one better than stated.
- C5. `verify7b.py` docstring still describes episode 1 changes only in its last line; `use5` is dead.
- C6. Status table: "PROVED" for the shrink lemma is now justified; "PROVED from the H_7 formula" for rank >= 8 should wait for F1.

## 7. What was run (all in `thresholds/referees/q7_ep2/`)

- `shr.c` (exhaustive t <= 8, random and structured t <= 14), outputs `shr8.out`, `shr_r*.out`.
- `rank.py` (bridged-kernel subadditivity, monotonicity, known cages, sample values).
- `verify7b.py 30 200`, `201 657`; `inspect_small.py 38`.
- `indep.py band` (independent shrink test on the no-shrink survivors) and `indep.py var` (variants); `noranks.py`.
- `s7.py` for 15..23, 24..26, 27, 28..36, 37..48; `control7.py 28 40`; `s7var.py` (r_0 + 1, r_0 + 3, no recursion); `s7nosh.py` (shrink off).
