> Report of a separate AI referee session on REPORT3.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report E: REPORT3 §§5–8 (Astra, thresholds 4, 5, 6 of Erdős #614)

**Verdict: ACCEPT §§5–8, conditional on §§1–4 of REPORT3 and the REPORT2 inputs. No FATAL issue, no gap that needs a new argument. Three FIXABLE text points, eight COSMETIC ones.**

Scope: §5 (analytic bound, m ≥ 500), §6 (finite bounds and screening), §7 (the 24 residual cases), §8 (small k, reproduction), and the verifier `verify3.py`. §§1–4 were taken as given (rank bounds of §3, exclusion lemmas of §4) and only checked for misuse. Reviewer: fresh session, did not write the proof. No network, no installs. Code of this review: `thresholds/referees/report3_E/`.

**Confidence**

| claim | given §§1–4 and REPORT2 inputs are right | overall estimate |
|---|---|---|
| (a) Q_4 = H_4 for all k ≥ 7 | 98% | 94% |
| (b) Q_5 = H_5 for k ≥ 21 | 95% | 85% |
| (c) Q_6 = H_6 for k ≥ 28 | 95% | 82% |

(a) is higher because the lab has a second, differently built proof (see §4 below) and because the finite part of stage 4 turns out not to use the new rank bounds of §3 at all (§3.6 below). (b) and (c) rest on a single line of argument: the §3 rank bounds (Wagner rounding, cubic-kernel packing, rank 7), the §2 constructions and the §4 lemmas, none of which I refereed.

---

## 1. Issues

### FATAL
None.

### FIXABLE (text only)

**F1. §6.2, bisection: monotonicity is asserted, not argued.** The table reports 5.1·10^9 "individual (m,N,d,s) covered" per stage. That number is the count of integer points s in the ranges, not the number of tests. Only 316,917 / 325,054 / 337,914 interval nodes are evaluated. Coverage is valid only if every rejection rule at a node [α, ω] holds for every s in it. I checked each rule: the contraction test, the decrement loops, `b_0`, (15) and the bridge cap use ω only where an upper bound on s is needed (c = E − ω ≤ b + l, h ≤ ω − t); the two deletion inequalities, ⌊(E − α)/δ⌋, the forced orders I and the S-side interval test use α only where a lower bound on s is needed. So the claim is true, but the report gives one sentence for it. Fix: add this rule-by-rule list.

**F2. §6.1/§7, induction on the jump values.** The P rule for (14) at j = 4 includes the jump value (saving exactly 4 at N = H_4(r−2)) at every smaller order r ≥ 9. For r = 9, 11, 13 that value is itself one of the §7 residual cases (N = 14, 18, 23). The order of dependence is sound (§7.1 uses only P at orders ≤ 6 and the girth bound; §7.2 uses forced orders 6, 7 in U from table cells; §7.3 uses P(11, 4..6) from table cells), but the text only says "at their respective induction steps". Fix: state for each of the three orders which bounds the residual argument consumes, so that the reader sees no residual case uses (14) at its own order.

**F3. §5, two loose counts.** (i) The union bound is stated as 4m(D+1)ρ^(D−1); the argument given yields m·D·ρ^(D−1) (probability m/v that a vertex is chosen, D choices of the omitted set, v vertices). The stated bound is larger, so nothing breaks. (ii) "Total loss is at most 2mD_1 + mD_2": the second phase has m + 1 deletions (from order 2m down to m − 1), not m. It is still within 0.204m² because each deletion removes at most D − 1 edges. At m = 500 the true loss bound is 49,039 against the 51,000 used, and h ≥ 72,752 against the 72,750 = 0.291m² claimed, so the "0.291" remark has a margin of only 2 at m = 500 (the 0.290 actually used has margin 252). Fix: correct the two counts.

### COSMETIC

* **C1.** §5: "costs at most C(x) edges" can be C(x − 1); the final inequality y(m − y − 2) ≤ 1.5m + 2.5y + 5 − λ is weaker than what the estimates give (1.5m + 2.5y − 0.5 − λ). Both harmless.
* **C2.** §6.1 bridge cap: say explicitly that when the girth is below g a cycle shorter than g spans a core of order below a, so "a largest core below a" exists. The restriction g − a ≥ 4 is a choice, not needed for validity.
* **C3.** §7.1: for i = 7 (r = 2) the "component of size at least three" branch is vacuous and e(T) = 0; the cap max(⌊l/2⌋, 0) used is valid but not tight.
* **C4.** §7.3: say that D_v is a bound for triangle-free graphs missing orders 7, 8, 9 and that this class is closed under induced subgraphs (used for D_{v−1} and D_{v−y}).
* **C5.** §6.1: the girth-6 bound proof is correct; it is the standard Moore-type bound for irregular graphs and could be cited as such.
* **C6.** §8.1: Q_6(6) ∈ [14, 16]; the lower end 14 comes from Q_6 ≥ Q_5 = 14. Worth one clause.
* **C7.** §6.2 table: label the 5.1·10^9 column "integer points covered" and the node column "tests run".
* **C8.** A fact worth stating because it helps the result: the stage-4 screen and the §7 residual checks give identical output when the new rank-5/6/7 bounds are removed from B(v, g) (§3.6 below). The fourth stage then needs §3 only through the inequality H_5(k) > H_4(k) + 1 in §4.3.

---

## 2. Line-by-line check

### 2.1 §5 (m ≥ 500)

All steps re-derived by hand; all constants checked in exact rational arithmetic for every m from 500 to 40,000 (`sec5.py`), and each inequality is polynomial with the right leading coefficient beyond that.

* Deletion is always possible: (v − m)/(v − 1) ≤ (3m − 12)/(4m − 13) < 3/4 for v ≤ 4m − 12 (this needs N ≤ 3m − 11 = H_6, true in all three stages), and m/(2m − 1) ≤ 0.51 for m ≥ 26. With D_1 = 41, D_2 = 20 at m = 500 the report's bounds are 0.865 and 0.123. The smallest margin over the whole range is at m = 512 (0.865); the bound decreases after D = 41, 20 since ((D+2)/(D+1))²ρ < 1.
* h ≥ C(m−1) − 0.204m² − (m−1) > 0.290m² needs m > 416. t > 0.76m, s > t²/4, orders 3..⌊3m/4⌋ in S: C(r−1) + t − r + 1 ≤ 9m²/32 + m < 0.290m² needs m > 114; t ≤ 2r − 4 holds for every r above ⌊(t+3)/2⌋; r ≤ 3m/4 < t.
* U misses [⌈m/4⌉, m − 3]; the interval lemma applies since 2(⌈m/4⌉ − 1) < m − 2. Girth ≥ k after the forest step; rank ≤ 6 on N ≤ 3k − 5 vertices because 54k/17 − 6 > 3k − 5 for k ≥ 6. So b ≤ C(x) + N + 5 + 2(d − 1).
* l ≤ u/2: (16) for d ≥ 3; for d = 1, 2 the two deletion inequalities hold (C(3m/4 + 1) + 3m/4 < 0.290m² needs m > 129). The d = 2 use of the independence inequality to exclude a three-vertex path (§4.2) is correct: one deleted vertex, each of the t − 2 unmarked vertices needs a degree-two neighbour.
* s ≤ C(m − 1 − y) + y + 1 − d: for x ≥ d, (3) applies with r = m − x (4 ≤ r ≤ t ≤ 2r − 4). Combining: y(m − 1 − y) ≤ y + 4 + d + (N + d − 1)/2 − λ. Fails at y = 2 (2m − 8 against 1.5m + 10 − λ) and the difference grows up to m/4. Hence d ≤ 2, x = 0, p ≤ 1.5m + 4 ≤ 2t − 7, and §4.3 applies.

No error found.

### 2.2 §6.1 bounds, compared with the code

* `P(n,r)`: matches the text rule for rule. Table cells are read only through `verify2.P(·,·,3)`, which caps at n ≤ 20. Instrumented run: 51 cells consulted, maximum order 20 (r = 4: 6..20, r = 5: 8..20, r = 6: 11..20, r = 7: 14..20, r = 8: 16..20, r = 9: 19). X(20,9) = 43 is hard-coded from REPORT2 §8. The (14) rule fires only for r ≥ 9 and n ≤ r − 1 + H_4(r − 2); every call site has r < m (`P(t,i)` with i < t < m, `P(u,i)` with i < m, `P(v,4)`, and `P(u, 9 − i)` in `test9`). The j = 5 rule is behind `use5`, switched on only before stage 6, with the P cache cleared; `gir` and `bridge` caches depend on P only through P(v,4), which the switch does not change.
* `gir(v,g)`: each early return is a standalone valid statement "rank ≥ j needs v ≥ bound_j", so the order of tests does not matter. For 4 ≤ g ≤ 6, H_4(g) equals (5). (12) is valid for every g ≥ 3 (its proof uses only (5)). The (22,7) rule is right (M(7) = 22; a vertex of degree ≥ 4 forces 29 vertices). The floor expressions are exact integer floors.
* Girth-6 bound ⌊v(1 + √(2v − 3))/4⌋: proof checked (pruning keeps average degree ≥ 2 and does not lower it; the depth-2 count over a random oriented edge gives E[(d_x − 1)(d_y − 1)] ≥ (D − 1)² by convexity of t·log(t − 1) on [2, ∞)).
* `impossible`: runs are maximal, a run ending at v is closed at g = v + 1. Rule for 2(a − 1) = g: re-derived (two distinct maximal small cores are disjoint of order a − 1, each a chordless cycle; one edge per cycle). Bridge cap: re-derived (largest core Y below a is closed; outside cycles and cycles through the contracted vertex have length ≥ g − y). The replacement C(y) → min(C(y), y + ω − t) for y ≤ m is §4.1 property 3 and is passed only on the U side.
* `local` is (15); for u < m it returns m + h, weaker than u + h but valid.

### 2.3 §6.2 screening

`screen` matches the text. Points checked: E, δ, λ; contraction girth d + 1; independence for d ≥ 2 or by the deletion inequality at s = α; three-path exclusion only for d = 1 or d ≥ 3; both decrement loops exclude single values of l from the top; b_0 = c − L_0; forced and forbidden orders including 3..d in U and m itself. The range t ≤ s ≤ C(t) − [d ≤ 2](2t − 6) joins §4.3 without a gap. d runs over 1..m − 3. Endpoints: N = H_j − 1 and H_j, the first omitted when H_j − 1 = H_{j−1} (only k = 8 at stage 4), giving 981 / 954 / 940. The existence assertion (E > 2n − 4, n < M(m + 1)) is inside the loop.

### 2.4 §7

* The code asserts the residual list equals the 24 cases of the table before using it.
* §7.1: `profiles`/`signature` implement the mark-pair coverage correctly (deficit two at a repeated mark included). Each rule of `test9` re-derived: (15); P and interval bounds for U missing 9 − I and 9; (16); b ≥ (δ − 1)l under independence; e(T) ≤ max(⌊l/2⌋, C(r − 1) or ⌊(r − 1)²/4⌋) via "every size from 2 to the number of non-isolated vertices is attainable once a component has ≥ 3 vertices"; the K_{2,3} count giving at most l + 2C(w) crossing edges. b = E − s − l is exact because S is closed. Minimum degree: 2 at N = 13 (from X(20,9) = 43), 3 at N = 14 (from the N = 13 result).
* §7.2: correct. gir(10,6) = 12 (rank ≤ 3 since 10 < A_4(6) = 11), so three vertex-disjoint triangles, at most one edge between two triangles, at most one edge from the tenth vertex to each; 15 edges force all six, and then a cycle of length 3, 4 or 5 through the tenth vertex.
* §7.3: b ≥ 52 recomputed by hand (E = 94, c = 73, L_0 = 21). Triangle case: unique maximal core of order ≤ 6, b ≤ gir(24,10) + C(5) = 28 + 10. Triangle-free case: recursion re-derived and recomputed with my own B: D = 0, 0, 1, 2, 4, 6, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 34, 36, 38, 41, 44, 46, **49** for v = 0..24. First values by hand: D_4 = 4, D_5 = 6, D_6 = 9, D_7 = 11, then +2 per step until v = 18 where the y = 6 term 9 + D_12 + 4 = 34 takes over.

### 2.5 §8

* §8.1 table recomputed from `materials/exact_1.md` with my own parser: (H_4, H_5, H_6) and first N with saving ≥ 4, 5, 6 agree for k = 2..6: (6,7,7), (6,7,8), (8,9,11), (10,11,12), (12, beyond table, beyond table). Savings at k = 6, N = 11, 12, 13 are 3, 4, 4.
* k = 6 witnesses rebuilt from the text and brute-forced: 21 vertices, 40 edges, none of the 203,490 eight-subsets is a core (saving 5 at N = 14); 23 vertices, 43 edges, none of the 490,314 (saving 6 at N = 16). So Q_5(6) = 14 and 14 ≤ Q_6(6) ≤ 16.
* §8.2 weaker Q_6 bounds: k = 7 (K_{3,4}, all lengths 2: cycle lengths 8, 12; N = 18), k = 10 (Petersen, W = 32: girth 10, no 12-cycle; N = 27), k = 14 (Petersen, W = 44: girth 14, no 16-cycle, cycles through edge 4 have length ≥ 15; N = 38). All confirmed with my own cycle enumeration (57 cycles).
* §8.3: both scripts run as described (`kernels3.py` 1 s, `verify3.py` 43 s) and print the numbers in the report.

---

## 3. What I reran or rebuilt

1. `verify3.py` unchanged: passes, all counts and the 24 residuals as in the report.
2. **Independent re-implementation of §6 from the text** (`reimpl.py`: own table parser, own P, B, interval rules, screen). Result identical to Astra's in every number: stage 4: 981 endpoints, 5,103,913,514 points, 316,917 nodes, the same 24 residual (m, N, t, s); stage 5: 954, 325,054 nodes, 0 left; stage 6: 940, 337,914 nodes, 0 left. So the text is a complete specification of the code.
3. **Soundness fuzz on real graphs.** A valid rule can never reject a configuration that exists. For about 10,000 real m-core-free graphs (the lab's extremal certificates with at most 18 vertices, perturbations of them, and random families, 5 ≤ m ≤ 11), I computed the maximum-excess core by brute force and fed the true (m, N, d, s, E, δ) to `screen`, as singletons and inside intervals: about 80,000 calls, no rejection. Separately `impossible`, `gir`, `P` and `local` on whole graphs with their true core spectrum: about 670,000 calls on 22,000 graphs including structured families aimed at the two new interval rules (equal disjoint cycles; clique plus long cycles), no violation. The `test9` rule set, parametrised, on 3,100 real 9-core-free graphs with a maximum-excess core of order 7 or 8: no rejection. (A first run showed 134 "violations", all at the degenerate value N = −1, where my harness's sentinel for "not the jump" collided with N; fixed and rerun clean.)
4. **Negative control.** With λ lowered by one (values that are attained) the configuration d = 1, S = K_{m−1} survives `screen` at every order and both endpoints, all three stages (2,930 cases). Full-range runs at λ − 1 leave 20 to 170 singletons per order, all with d ≤ 3. The verifier is not vacuous.
5. **Generator coverage.** I enumerated all graphs on 7 vertices (1,044 classes, by vertex extension with canonical forms) and every one-vertex extension to 8 vertices, and compared the set of signatures per (t, s) with Astra's `graphs`: equal in all 11 cases (10, 4, 2, 2 and 36, 14, 9, 4, 3, 2, 2 signatures). `test9` passes on all of them at N = 13 and N = 14.
6. `gir` against extremal numbers for girth 5, 6, 7 recalled from the literature (up to 32, 32, 24 vertices): never below. `P` against all 105 table cells: never below.
7. **Sensitivity.** With the rank-5/6/7 bounds of §3 removed from B (keeping (5), H_4 and (12)), stage 4 over 9 ≤ m ≤ 499 still leaves exactly the same 24 residuals, and `finish()` still passes.

Not done: §§2–4 (constructions, rank bounds, exclusion lemmas) beyond checking how §§5–8 use them; the table searches behind `materials/exact_1.md`; Lean.

---

## 4. Comparison with the lab's fourth-threshold work

| | lab (`q4/PROOF.md`, `q4/ep2/PROOF.md`, `x21_9/PROOF.md`) | Astra REPORT3 |
|---|---|---|
| choice of S | any fat core, induction Z(d) on d; knowledge sets ALLOWED[t]; host recursion | one core maximizing e − v, ties by order |
| key extra lemma | fat-core reduction, deletion lemma DL, TU rule, chain of three cores | property 3 / (15): every set of ≤ m vertices has at most order + h edges |
| rank bounds | (5), H_4, Lemma R (rank β needs base + β − 4), R′ | (5), H_4, (12), H_5, H_6, 54g/17 − 6 |
| borderline interval g = 2a − 2 | maximal small cores disjoint, cost Σ C(x_i − 1) | sharper: one maximal core, or all are chordless (a − 1)-cycles |
| k = 7 | X(21,9) = 44 by exhaustive search in a hereditary class | profiles of S on 7, 8 vertices plus counting rules |
| pre-jump (saving ≤ 3 below H_4) | all 10 ≤ m ≤ 499; m = 9 at N = 13 | all 9 ≤ m ≤ 499 |
| jump (saving ≤ 4 at H_4) | m = 22 and 24..499 only | all 9 ≤ m ≤ 499 |
| tail m ≥ 500 | REPORT2 §7.3 | REPORT3 §5 (replaces §7.3) |

Agreement: on every order where both have a result the conclusions agree, including Q_4 = H_4 for all k ≥ 8 and X(21,9) = 44. The one sparse configuration that neither screen removes is the same: m = 11, S on 10 vertices with 15 edges and no core of order 4 or 5. The lab's episode 1 left it as a heuristic, episode 2 removed it by host recursion, Astra's §7.2 removes it by a short hand argument (three disjoint triangles). The case s = 16 dies in both by the borderline interval rule (12 + 3 = 15).

Different survivors, no conflict: the lab's stage 1 for X(21,9) left closed cores (8, 8..11) and (7, 7..9), Astra's screen leaves (8, 11..16) and (7, 9..12). Astra's low range is removed by (15), which needs the maximum-excess choice and is not available for the lab's "any closed core"; the lab's high range is removed by profile conditions that Astra applies only afterwards in `test9`.

Does either reveal a gap in the other? No. Two remarks:

* The lab's pre-jump result does not use any jump value (its direct recursion passes with the stage-4 P rule restricted to r = 10). Astra's induction does use jump values at smaller orders. So the lab's work is an independent confirmation of Q_4 = H_4 for k ≥ 8, and the lab's X(21,9) of k = 7.
* The jump bounds for 9 ≤ m ≤ 21 and m = 23 (in particular X(22,9) = 46) have no lab counterpart. They rest on Astra's verifier, my re-implementation of the same rules, and the fuzz above. They matter for stages 5 and 6, where P uses them at every smaller order and stage 5 starts from the stage-4 jump. The lower bound X(22,9) ≥ 46 does agree with the lab's positive control graph.

The lab's Lemma R and R′ could replace the single use of the §3 rank-5 bound in the fourth stage (§4.3, d = 1), which with item 7 of §3 above would make claim (a) independent of the new §3 material.
