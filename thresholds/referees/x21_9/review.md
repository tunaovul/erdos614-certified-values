> Report of a separate AI referee session on x21_9/PROOF.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report: X(21,9) = 44 (`x21_9/PROOF.md`)

**Verdict: ACCEPT. No FATAL issue, no gap that needs a new argument. X(21,9) = 44 stands as a computer-assisted result.**
Every step was re-derived by hand, the full pipeline was rerun (`bash run.sh full`, all outputs identical to the logs), and each computational ingredient was reproduced with code I wrote from the definitions (a second generator, a second stage 1, a cutoff-free girth enumeration, exhaustive checks of the table and interval bounds). Two FIXABLE presentation points and a few COSMETIC ones are listed below. One finding strengthens the result: the second route does not need X(20,9) = 43 at all.

Reviewer: fresh session, did not write the proof. No network, no installs. The proof directory was copied and run in the copy.

**Confidence: 97%** that X(21,9) = 44 (and hence that the first saving of 4 at k = 7 is at q = 14). The remaining 3% is the usual residue for a result resting on exhaustive search (two independent programs agree, but both use the same elementary "delete a minimum-degree vertex" recursion) and on the short lifting argument of REPORT2 §2.4, which I re-derived by hand for m = 9.

---

## 1. Issues

### FATAL
None.

### FIXABLE (text only, no new mathematics)

**F1. The cutoffs in the two girth runs are not justified in the write-up.**
`run.sh` calls `class` in girth mode with U_j = 0 1 2 3 4 5 7 8 9 11 12 14 16 (and 17 at j = 14). The write-up says only "exhaustive generation shows". The search is exhaustive only if these are valid upper bounds for girth ≥ 7 on j vertices. They are: j ≤ 6 forest; 7..9 rank ≤ 1 because 9 < A_2 = 10; 10, 11 rank ≤ 2 because 11 < A_3 = 12; 12 rank ≤ 3 because 12 < A_4 = 13; 13 by peeling a vertex of degree ≤ 2 (13 < M(7) = 22), giving 14 + 2; 14 is the output of the first run. Add this sentence, or run with trivial cutoffs. My own enumeration uses no cutoff table and gives the true maxima 7, 8, 9, 11, 12, 14, 15, 17, 18 for j = 7..15, so every U_j is valid (U_13 = 16 is not tight, the truth is 15).

**F2. Soundness of the cap rule is asserted, not argued.** §2.3 says "F is inherited by induced subgraphs" and points the referee at `capviol`. The two-line argument should be in the text (I checked it, see 2.4 below): (i) `capviol` returns 1 only after exhibiting a set S containing the new vertex with all induced degrees ≥ 2 and more than CAP edges, so a rejected child is certainly outside F; (ii) the generator does isomorph rejection by a stored canonical key, not canonical augmentation, so the only property needed of the class is that G − v is in the class whenever G is, which holds for F. A rule that misses violations would only enlarge the searched class and could not make the upper bound wrong.

### COSMETIC

* **C1 (dependency, in the result's favour).** The write-up lists X(20,9) = 43 as an input of both routes. It is essential only for route 1 (through minimum degree 2). Route 2 never uses minimum degree, and its only use of 43 is the cutoff U_20. I reran route 2 with U_20 = 45, which follows from X(19,9) = 41 by averaging (⌊20·41/18⌋ = 45): the run still ends "NONE" (263 s, `thresholds/referees/x21_9/route2_U20_45.log`). So X(21,9) ≤ 44 is independent of REPORT2 §8. Worth saying in the write-up.
* **C2.** How much route 1 depends on minimum degree: with the two minimum-degree conditions (b ≥ l, 2l ≤ u) switched off, stage 1 leaves 8-cores up to 18 edges and closed 7-cores up to 12 (my rerun, mode `nomindeg`). So caps 9/11 genuinely need X(20,9) = 43; caps 16/18 do not. With the interval test switched off but minimum degree kept, survivors also reach 18 and 12.
* **C3.** §2.4 says route 2 "uses no mark profile in stage 1". It does use the mark coverage of dense cores (the growth lemma asserts in `stage1.py`). It uses no table bound and none of conditions 1–3.
* **C4.** `class.c` header comment "KW 3 -> n <= 20" is stale. n = 21 is correct: only levels up to n − 1 = 20 are stored (190 bits ≤ 192), and the guard in `main` encodes exactly this.
* **C5.** The lower bound is given by reference (leaf on a 43-edge graph). An explicit witness is cheap: K_8, one bridge from a clique vertex to a degree-2 vertex of K_4 subdivided with path lengths (1,2,4,4,2,2) (13 vertices, 15 edges). I checked all C(21,9) subsets: 44 edges, no 9-core.
* **C6.** `chk_bad.py` checks rejected children only in one n = 15 run. That is fine given F2(i), but the write-up presents it as the evidence for the rule; the argument by inspection is the real one.
* **C7.** The parenthetical hand argument in §2.1 ("rank 5 is impossible, rank 4 forces ...") is not needed and I did not referee it; the enumeration is the proof.

---

## 2. Step-by-step check

### 2.1 Step 1, minimum degree
After deleting edges down to exactly 45, a vertex of degree ≤ 1 would leave 20 vertices, ≥ 44 edges and no 9-core, against X(20,9) = 43 (REPORT2 §8, refereed in `referees/report2_B/review.md`; not recomputed here). Degree 2 leaves 43, no contradiction, so only minimum degree 2 is available. Correct as written.
Where it is used: only in conditions 2 and 3 of stage 1 (b ≥ l; and 2l ≤ u). I checked each later step: the contraction argument (2.1 of the write-up), condition 1, the upper bound b ≤ C(u) − C(l), the passage from closed to non-closed 7-cores, and the class search use no degree hypothesis. The §8 bound b ≥ 2l (minimum degree 3) is correctly weakened to b ≥ l.

### 2.2 Step 2, near-complete cores
Re-derived for m = 9.
* A closed core S of order t with p ≤ 2t − 7 missing edges has cores of all orders 3..t and supports every mark pair at sizes 4..t−1 (size 3 if p ≤ t − 3). `stage1.py` asserts this for all 812 + 136 graphs; my own code (different subset loop, 7-vertex graphs from the networkx atlas) asserts the same.
* Contraction: a cycle of length i ≤ 6 avoiding z joins a (9 − i)-core of S; a cycle through z with j = 2..5 outside vertices joins a marked (9 − j)-set (for t = 7, j = 2 the set is S itself); with p ≤ t − 3 also j = 6. So girth ≥ 7, and for t = 8, p ≤ 5 cycles through z have length ≥ 8. Correct.
* t = 8: 13 + 1 = 14 vertices, b + l = 45 − s = 17 + p edges, simple because S is closed. t = 7: 15 vertices, ≥ 24 edges. Correct.
* Girth facts, independently: `mine/girth_indep.py` (networkx, vertex extension by degree ≤ 2 with the elementary threshold e ≥ 2j − 12, WL-hash plus VF2 for isomorphism, no cutoff table). Result: maximum 17 on 14 vertices, attained by exactly 3 graphs, each connected with degrees 3^6 2^8 and every vertex on a 7-cycle; maximum 18 on 15 vertices (55 graphs); 15 on 13. The author's 13 FINAL lines are each isomorphic to one of my 3. A third confirmation: my class generator with forbidden core orders {3,4,5,6} gives 17 and "none at 18" on 14 vertices. The values 7, 8, 9, 11, 12, 14, 15, 17, 18 agree with the rank bounds (5) of REPORT2 and with the K_{3,3} parity count (rank 4 at girth 7 needs 14 vertices).
So every 8-core has ≤ 18 edges and every closed 7-core ≤ 13. Correct.

### 2.3 Step 3, sparse closed cores
* Edge count: S closed gives exactly l crossing edges, so b = 45 − s − l exactly. All l = 0..u and all graphs with minimum degree ≥ 2 on 7 and 8 vertices are covered (dense ones by step 2). I checked that `all8.txt` holds 12346 pairwise non-isomorphic 8-vertex graphs (VF2), so the list is complete.
* Condition 2 (no edge between attached vertices when every mark pair has a supporting 7-set; S itself for t = 7): the union of the 7-set and the edge is a 9-core; does not need minimum degree 3. Then minimum degree 2 gives each attached vertex a neighbour in U, necessarily unattached, so l ≤ b; and b ≤ C(u) − C(l). Correct.
* Condition 3 (6-set support, no common outside neighbour): correct, and the author rightly requires condition 2's hypothesis as well. With minimum degree 2 the single outside neighbour of an attached vertex could otherwise be another attached vertex, and 2l ≤ u would fail. This is the one place where copying §8 verbatim would have been wrong; it is handled.
* Condition 1 (table bounds and interval test for U): instead of re-refereeing `gir`/`impossible`, I computed for each of the 16 forbidden sets F ⊆ {3,4,5,6} (plus 9) and u = 13, 14 the largest b that condition 1 accepts, and checked with my generator that no graph on u vertices avoiding those core orders has one more edge (`mine/interval_check.py`): all 32 cases confirmed. So every rejection by condition 1 is valid, independently of REPORT2 §2.5 and §5.2. The six table cells X(13,4..6) = 24, 24, 22 and X(14,4..6) = 27, 28, 24 were also recomputed with `exact.c` and with my generator.
* Independent stage 1 (`mine/stage1_indep.py`): identical survivors, (7,7):1, (7,8):4, (7,9):3, (8,8):2, (8,9):6, (8,10):17, (8,11):1. Counts 6647 / 812 / 374 / 136 identical.
* Non-closed 7-cores: such a core plus a vertex with two neighbours in it is an 8-core with ≥ s + 2 edges, so s ≤ 9 (route 2: ≤ 16). Every 8-core is closed. So H has property F. Correct.

### 2.4 Step 4, the class search
* F (no 9-core; induced 7-cores ≤ 9 edges; induced 8-cores ≤ 11) is defined by induced subgraphs on fixed vertex sets, hence hereditary (it is also closed under edge deletion).
* `capviol`: enumerates all (sz−1)-subsets T of the old vertices by Gosper's hack, skips T with fewer than two neighbours of the new vertex, tests min degree ≥ 2 on T + new vertex with the child adjacency already written into A, compares the degree sum with 2·CAP. Rejects only on an exhibited violator. Loop bounds are right for j ≤ 20.
* 9-core rule (unchanged from `exact.c`): the pair and "big" constraints are derived from explicit 8-sets with 0, 1, 2, ≥ 3 degree-one vertices; I checked each case and the `must` handling.
* Generation: child = parent + a vertex that is a minimum-degree vertex of the child (vertices of degree d − 1 forced into the neighbourhood). Every class graph arises from G − v, v of minimum degree, which is in the class. There is no canonical-augmentation or orderly assumption; duplicates are removed by exact key comparison, and a key decodes to a graph isomorphic to the one encoded whatever the quality of the canonical form, so no two non-isomorphic graphs can be merged. A non-hereditary rejection rule would break completeness only through "parent of a class graph not in class", which does not occur here.
* Feasibility table: feas[n][e][d] for e ≥ E; feas[j][e][δ] needs e ≤ U_j and some d ≤ δ + 1 with feas[j+1][e+d][d]. Sound whenever each U_j is a true upper bound for the class on j vertices. In the chain U_j = g(j) from earlier runs, and each run must report FOUND at E = g(n−1) + 1 (asserted; always attainable by adding a leaf). In the direct runs U_j = X(j,9), valid because the class is 9-core-free.
* Independent generator (`mine/indep.cpp`, written from the definitions, shares no code; brute-force subset tests; own colour-refinement canonical form; **no upper cutoff table**, only L_{j−1} = L_j − ⌊2L_j/j⌋):
  * g(6..17) = 15, 16, 17, 18, 19, 20, 21, 23, 24, 25, 27, 28, each with "none at g + 1": equal to the author's table.
  * Per-level counts of isomorphism classes by edge number agree exactly with the author's logs wherever both windows cover the cell, for example level 13: 18:43431 19:17002 20:5345 21:1500 22:335 23:2; level 15: 22:46571 23:12410 24:2670 25:92; level 16: 25:8133 26:496 27:7; level 17: 28:83; and all cells at levels 6..10 (156 graphs on 6 vertices, as known).
  * Direct run n = 21, E = 45: thresholds force ≥ 28 edges on 16 vertices, and level 16 is empty (g(16) = 27). So "no graph with property F on 21 vertices has 45 edges" is confirmed without the author's code and without any table.
  * With caps switched off it reproduces X(12,9) = 32, X(13,9) = 33, X(14,9) = 34.

### 2.5 Consequence for k = 7
m = 9, n = 8 + q. X(21,9) = 44 = 28 + 13 + 3: saving 3 at q = 13. The 46-edge graph on 22 vertices (K_8, bridge, K_{3,3} subdivided (1,2,2 / 2,2,2 / 2,2,2)) was rebuilt in my own script and has no 9-core over all C(22,9) subsets: saving ≥ 4 at q = 14 = H_4(7). Savings are monotone in q (leaf). So the first saving of 4 is at q = 14. Correct.

---

## 3. What was rerun

| what | result |
|---|---|
| `bash run.sh full` in a separate copy | "ALL CHECKS PASSED: X(21,9) <= 44" and "SECOND ROUTE PASSED (caps 16/18)" |
| diff against the shipped logs (timings stripped) | identical: `girth14.log`, `girth15.log`, `all8.log`, `clogs/n2..n21.log`, `direct21.log`, `direct21_16_18.log`, `run.out` |
| route 2 with U_20 = 45 instead of 43 | NONE, 263 s |
| `exact.c` chains for m = 4, 5, 6 to n = 14 | table cells confirmed |
| own girth enumeration, own stage 1 (three modes), own class generator (n ≤ 17 and the direct 21/45 run), interval-bound check (32 cases), explicit witnesses at (21,44) and (22,46) | all as reported above |

Not done: my own generator on route 2 (caps 16/18) at 21 vertices was started but its levels reach 5 million graphs at 12 vertices with my unoptimised code; I stopped it there (level counts up to 12 vertices are in `indep_21_45_c16_18.log`); it is not part of the verdict. Route 2 is therefore confirmed by the author's generator only (two runs, U_20 = 43 and 45), route 1 by both generators. X(20,9) = 43 and X(15..19,9) were not recomputed (the former is needed only for route 1, the latter only as cutoffs in the direct runs; the chain and my direct run use neither). No randomised search was run; the exhaustive cross-checks make it redundant.

Files written for this review (only the three `.cpp` programs were kept, in `thresholds/referees/x21_9/`): (`girth_indep.py`, `girth_cyc.py`, `stage1_indep.py`, `indep.cpp`, `indep2.cpp`, `indep3.cpp`, `interval_check.py`, `lower.py`, logs `indep_*.log`, `route2_U20_45.log`).
