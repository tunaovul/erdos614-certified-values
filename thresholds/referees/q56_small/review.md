> Report of a separate AI referee session on the lab's `q56` computation (fifth and sixth thresholds at small $k$). File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report on q56_small_1 (Erdős #614, fifth and sixth thresholds at small k)

Date 2026-12-18. Reviewed: the lab's note on the fifth and sixth thresholds at small $k$ and `q56/` (`s56.py`, `control56.py`, logs), with the modules it imports (`q4/q4.py`, `q4/ep2/excl.py`) as far as they are used here. I did not write any of it. Scratch: a folder outside this repository (deletable). No network, no installs, nothing else modified.

## Verdict

**ACCEPT, relative to the same inputs as the rest of the note. No FATAL issue. Four FIXABLE points, all in the text; none touches a claimed cell. Six COSMETIC points.**

- Q_5 = H_5 for k = 14, ..., 20: confirmed.
- Q_6 = 3k - 5 for k = 18 and k = 20, ..., 27: confirmed.
- The conditional seventh-threshold cells (Q_7 = H_7 at k = 24, 26, 29; saving exactly 7 at H_7 for k = 26, 28): confirmed, given Theorem H and the shrink lemma (both refereed earlier).

I wrote a second program from the text, in another language and without interval bisection. It agrees with the author's program on every claimed cell, on the 82 control cells, and on the list of surviving configurations in every open cell at the tested N = H_j - 1.

Confidence:

| Statement | given the inputs | overall (my estimate) |
|---|---|---|
| Q_5 = H_5, k = 14..20 | 95% | 82% |
| Q_6 = 3k - 5, k = 18, 20..27 | 95% | 82% |
| Q_7 cells k = 24, 26, 29 and jumps k = 26, 28 | 92% | 78% |

"Inputs" means: the band theorem, REPORT2 Theorems 1 and 2 and §2.4, the tables through 20 vertices, X(20,9) = 43, and the order bounds of REPORT3 §3. Limit of this review: my program uses the same mathematical rules, so it checks the code and the case coverage. The rules themselves rest on the hand check in section 1 and the tests on real graphs in section 3.

## 1. The proof scheme (Section 2 of the file)

Each step was re-derived.

1. **Earliest counterexample, padding: correct.** The leaves go on one vertex of U, so cores, closure of S and attachments do not change. *Neither the earliest-counterexample step nor the two minimum-degree rules are needed*: with both rules off, all 16 claimed cells are still excluded.
2. **Excess-maximal core: correct, for every d.** If T is a core containing S, the |T| - |S| new vertices each have at least 2 neighbours in T, so at least |T| - |S| edges are new and e(T) - |T| >= e(S) - |S|. Equality with larger order is ruled out by the tie rule, order m by assumption. So no core containing S has order in [t+1, m]. The consequences used are correct: every set of v <= m vertices spans at most v + h edges (peel vertices of degree at most 1; h >= 0), and a core of order t' has at most t' + h edges, at most t' + h - 1 if t' > t.
3. **Existence of S:** E > 2n - 4 and n < M(m+1) hold with a wide margin at all 16 cells (checked).
4. **Box test: correct.** I went through every rule of `emtest`: contraction girth for d >= 4; the attachment bound L (largest feasible value); independence for d = 1 only under the deletion inequality; mandatory and forbidden orders; the TU rule. The rules that need independence, or the absence of a short outside path, are applied only after the condition has been shown for the least s in the box, hence for the whole box.
5. **Near-complete cores: correct.** The split at p = t - 3 matches REPORT2 §2.4. For d = 1 the rank is at least lambda + p on N + 1 vertices, for d = 2 at least lambda + k - 1 + p on N + 2. The plain bounds have margin at least 15. The designated bound has margin exactly 1 at every cell (for example k = 14: 34 < 35), so the designated versions of H_5 and H_6 are load-bearing.
6. **Host recursion: correct.** Every host is an induced subgraph of H, so the excess bound and the edge cap apply to it. A core below m exists by the girth test, a maximum-order one is taken, and the loop covers every order not forbidden. The depth limit and early exits can only lose strength.

**Coverage.** d runs over 1, ..., m - 3 and s from t to C(t) (for d <= 2 up to the near-complete cut), so no (t, s) is skipped. My program tests every (t, s) singly: 409 to 1260 per stage-5 cell, 907 to 3178 per stage-6 cell.

**Where the weight is.** 30 to 67 singletons per cell survive the box test and go to the recursion, which needs 34 to 126 hosts and goes at most one level deeper. Without the recursion, without the TU rule, or without the near-complete cut, no claimed cell passes.

**One case by hand** (k = 14, N = 33, lambda = 5, S on 15 vertices with 23 edges). E = 143, so U has 33 vertices and at least 87 edges, and h = 8. Sets of 16, 17, 18, 19, 20 vertices span at most 24, 27, 30, 33, 36 edges. Take a maximum-order core S' of U below 16. If |S'| = 15, the other 18 vertices keep at least 46 > 30 edges. If 14, 19 vertices keep at least 49 > 33. If 13, 20 vertices keep at least 49 > 36. If 12, the contraction has 22 vertices, girth at least 5 and at least 67 edges, above the bound 50. Smaller orders fail the same way. This matches the program.

## 2. Imported bounds and run-time replacements

| Bound | Range used | Finding |
|---|---|---|
| P: band formula, Theorems 1 and 2, Q_4 = H_4 | r >= 4, 6, 10, 9 | valid at **every** order r, so also where P is called with r = m or r > m |
| P: stage 5 (`OK5M`, `OK5P`) | only r < m | the sets are filtered to r < m in every run; no use at the order in progress |
| P: tables, averaging | n <= 20; all | table read with my own parser, identical |
| `gir`: ranks 5, 6, 7 | g >= 7 (guarded) | valid; see below |
| `gir`: rank 7 + i | while 2(rank - 1) < M(g) | Lemma R's induction works from any base rank |
| `gir`: minimum-degree recursion | g >= 4 | valid for all (v, g) |
| `capP` with the excess cap | only while a branch with fixed h is open | valid for subsets of H; `MEMO` is cleared for each branch, and the cached functions do not depend on h |

- **Values.** My P and gir equal the author's at all 15,433 arguments compared (n up to 115, forbidden order up to 29).
- **Order bounds.** I regenerated the connected cubic multigraphs on 4 to 12 vertices (5, 17, 71, 388, 2592). Integer programs for g = 7..40 give no violation of H_5 and H_6, plain or designated (a floating-point solver, HiGHS). For rank 7 the least real ratio is 10/3, above the 54/17 used.
- **Upper-bound check.** `gir` is never below the edge count of known cages, optimal subdivisions and their bridge sums, for all v <= 130.

**Circularity: none.** REPORT3 proves stage 5 for k >= 21 from stage 4 and REPORT2 only. Moreover that input is not needed here:
- k = 20, ..., 27 at stage 6 are excluded with **no stage-4 and no stage-5 input at all**.
- k = 18 at stage 6 needs exactly one extra cell, Q_5(14) = H_5 (order 16). Orders >= 23 cannot occur there. Without that cell one configuration survives: a core of order 17 with 45 edges.
- k = 14, ..., 20 at stage 5 are also excluded with no stage-4 input.

The variants with no stage-4 input, the removals under "Where the weight is", and those in point 5 of section 3 were run in my program only. The author's program confirms the rest: no stage-5 input, and no minimum-degree rules.

## 3. Independent tests

My own implementation is a single C++ program, written from the text.

1. **Claimed and open cells.** Stage 5 for k = 7..20 and stage 6 for k = 7..27 at N = H_j - 1: the same 1,567 box survivors, with the same edge bound and forbidden orders, and the same final survivors. Difference: 0. At the extra cells k = 7, N = 16, 17, 18 my program leaves one, two and four fewer survivors (see C2); none of these is excluded by either.
2. **82 table cells.** 0 wrong exclusions in either program; X + 1 is excluded in the same 27 cells.
3. **Existence controls.** The author's, plus the stage-6 controls that the file lists as missing: lambda = 5 at H_6 - 1 for k = 7..27, and lambda = 6 at H_6 (at 18, 27, 38 for k = 7, 10, 14). None is excluded.
4. **Real graphs.** All graphs on at most 9 vertices, and random ones on 8 to 15. For each m-core-free graph and each excess-maximal core, the box test must not reject, its claimed edge bound and forbidden orders must be true, and the recursion must not exclude the real rest. 0 failures in my program. 0 failures in the author's program on 8,677 distinct configurations from this source. The test has power: with one more edge about half of the hosts on at most 9 vertices are excluded, and all 15 deliberate errors I planted in my program were caught.
5. **Slack.** The result survives an error of 1 in the excess bound, in the TU rule, or in the rank-7 bound. Adding 1 to every P breaks k = 14 at stage 5 and k = 18, 21, 23 at stage 6; adding 1 to every girth bound breaks k = 14, 15 and k = 18. Lowering the rank 5 to 7 bounds together by 1 breaks all of them, as expected from the margin in point 5 of section 1.
6. **Constructions.** The subdivisions of REPORT3 §2 at the 16 claimed (j, k) have the right order, girth at least k, no cycle of length k + 2, and the identification condition (my own cycle enumeration).
7. **Seventh threshold.** With H_7, the rank recursion and the shrink lemma added, my program agrees with `q7/ep2/s7.py` at both endpoints for every k = 24..36 (final survivors, and number of box survivors). With refereed inputs only, it reproduces the loss of k = 24, 26, 29 and of the jumps at 26 and 28. These cells need only the sixth-threshold results for 20 <= k <= 27, not k = 18 and not the new stage-5 cells.
8. **Reruns.** `s56.py run` and `control56.py` reproduce their logs apart from timing lines.

## 4. Issues

### FATAL
None.

### FIXABLE
- **F1 (§3).** "The stage-5 certificates use no stage-5 input at smaller orders" is not what `run` does: it adds each certified order to `OK5M`, so k = 15..20 may use the earlier ones. The statement is true in effect, since both programs certify all seven cells with that input removed. Say so, or change the run.
- **F2 (Summary, §3, §6.5).** The stated dependence on REPORT3's stage 5 at orders >= 23 does not exist. Replace it by the list in section 2 above.
- **F3 (§4).** The survivor logs are not full lists: `decide` prints at most 14 per cell (k = 13 at stage 6 has 56). As a result the description of k = 15..17 at stage 6 is wrong: survivors there have orders down to m - 5, m - 5 and m - 4, not only m - 1 and m - 2. "No dense survivor remains" is correct.
- **F4 (§2).** Add the one-line proof of e(T) >= e(S) + |T| - |S| (point 2 above). State that P is also called at orders r >= m and why that is safe.

### COSMETIC
- C1. Say that the minimum-degree rules are not needed for any claimed cell.
- C2. `minorder` is not monotone in the rank: it drops back to the rank-7 value when the side condition fails. Harmless; it only leaves extra survivors at k = 7.
- C3. §1 is out of date for k = 7 (Q_5(7) = 16 and Q_6(7) = 18 are refereed).
- C4. Dead code (`knowledge`, `decide_old`, `excl_top`), and the usage line names commands that do not exist.
- C5. The designated rank-7 value `H6(g) + 2` cites "report section 2", which does not prove it. No claimed cell uses it.
- C6. The docstring of `q4.P` ("only called with r below m") is false in this use; see F4.

## 5. What can move from "conditional" to "refereed" in the public note

*[The lists below refer to the version of THRESHOLDS.md that was current when this report was written; the
changes have since been made.]*

All of this means "checked by one AI referee session, relative to the note's inputs", as elsewhere in the note.

**Can move now:**
1. **Fifth threshold, 14 <= k <= 20:** Q_5 = H_5, with saving exactly 4 on H_4 <= q < H_5. Theorem F then reads "for every k >= 14" for this part.
2. **Sixth threshold, k = 18 and 20 <= k <= 27:** Q_6 = 3k - 5, with saving exactly 5 on H_5 <= q < H_6. Theorem G then reads "for k = 18 and every k >= 20" for this part.
3. **All of Section 3.9 (d):** Q_7 = H_7, with saving exactly 6 on H_6 <= q < H_7, for k = 24, 26, 29; saving exactly 7 at H_7 for k = 26, 28. Theorem I (b) then reads "k = 24, 26 and every k >= 28", and (c) "k = 26, 28 and every k >= 30".

**Can be added, but the author did not claim it.** These are extra cells I ran in both programs, with the same outcome; they should first be added to the author's log.
- Saving exactly 5 at H_5 for k = 15, ..., 20 (k = 18 and 20 already follow from item 2).
- Saving exactly 6 at H_6 for k = 20 and 22, ..., 27 (k = 24 and 26 already follow from item 3).
- Hence Q_6 >= H_5 + 1 for k = 15, 16, 17, 19.

**Must stay open:**
- Q_5 for 8 <= k <= 13; Q_6 for 8 <= k <= 17 and k = 19. The survivors are limits of the method, not evidence against the formulas.
- Saving exactly 5 at H_5 for k = 14, and exactly 6 at H_6 for k = 18, 21: so "exactly j at H_j" must not be extended to these three.
- Saving exactly 7 at H_7 for k = 24, 29.

**Places in the note that need the change:** the Summary bullets on ranges and on the conditional cells; in Section 1 the rows for Theorems F, G, I and the conditional row; Sections 3.6, 3.9 (b)–(d); the range table in Section 5; Section 6 (first two items, jump values, "In progress"); in Section 7 the code comments on `s7_inputs.py` and `s7.py`, and the weak point about the partly reviewed program for k = 28 and 30..36 (it now has a second implementation with identical survivors); the number of referee sessions; `thresholds/q56/README.md`, the first line of the shipped `s56.py`, and `thresholds/referees/README.md`.

## 6. Reproduction

From my scratch folder: `python3 tab.py > table.txt`; `c++ -O2 -std=c++17 -o ref ref.cpp` (the same for `real.cpp`, `cages.cpp`, `k18.cpp`, `dep7.cpp`, `st.cpp`); then `bounds.py`, `claims.py`, `ctl.py`, `var.py`, `slack.py`, `slack2.py`, `seven.py 24 30 3 1`, `s3136.py 31 32 33 34 35 36`, `./real exh 9`, `./real rnd SEED COUNT NLO NHI`, `theirreal.py`, and with `.venv` `ranks.py` and `cons.py`. The longest single run took about 2 minutes.
