> Report of a separate AI referee session on x22_25_9/PROOF.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report: X(22..25, 9) and Q_5(7) = 16, Q_6(7) = 18 (`x22_25_9/PROOF.md`)

**Verdict: ACCEPT. No FATAL issue. X(22,9) = 46, X(23,9) = 47, X(24,9) = 49, X(25,9) = 50 stand as computer-assisted results, hence Q_5(7) = 16 and Q_6(7) = 18, and Q_6 = 3k - 5 fails at k = 7.**

I re-derived the argument by hand, reran the pipeline from a clean copy, and then re-proved the four cells with code written from the definitions (own generator, own stage 1, own 9-subset check). That second proof uses neither the author's code nor the X(j,9) table, and it covers the whole column v = 9..25. Two FIXABLE points concern the scripts, not the mathematics.

Reviewer: fresh session, did not write the proof. No network, no installs. The pipeline was rerun in a clean copy; my own code is in `thresholds/referees/x22_25_9/`.

| cell | upper bound | lower bound | confidence |
|---|---|---|---|
| X(22,9) = 46 | three proofs (REPORT3 §7.1, the author, mine) | explicit graph, all 497,420 subsets | 99% |
| X(23,9) = 47 | two (author, mine) | explicit graph, all 817,190 subsets | 98% |
| X(24,9) = 49 | two (author, mine) | explicit graph, all 1,307,504 subsets | 98% |
| X(25,9) = 50 | two (author, mine) | leaf on the 49-edge graph | 98% |
| Q_5(7) = 16, Q_6(7) = 18 | from the cells | (24,49) and (26,52), all 3,124,550 subsets | 98% |

The remaining doubt is what my proof shares with the author's: the hand arguments (contraction lemma, conditions 1-3) and the "delete a minimum-degree vertex" recursion. I re-derived the former and tested them on real graphs (section 2.3).

---

## 1. Issues

### FATAL
None.

### FIXABLE (scripts and text; no new mathematics)

**F1. `cell.py` step 1 can pass when `buildK8.py` crashes.** The return code is not checked. If the subprocess fails, stdout is empty, so `nl = 0`, `bad = 0`, and the assertion `bad == nl` holds. The script then prints "0 candidates K_8+G, all contain a 9-core: excluded". I triggered this failure mode by accident: a wrong argument gives a traceback and zero candidates. It matters because the correct count is also 0 in two of the four cells, (23,48) and (24,50). The committed run is fine: it prints "graphs with z: 0 of 86" and "0 of 13", and I confirmed both zeros independently. Fix: require `cand.returncode == 0` and a positive number of scanned graphs. [The return code is checked in the shipped `cell.py`.]

**F2. Section 6 says no self-contained chain was run for the step-4 classes. This can now be replaced by a stronger statement.** All four step-4 classes lie inside the class F of `x21_9/PROOF.md` (7-cores at most 9 edges, 8-cores at most 11). Deleting minimum-degree vertices down to 19 vertices leaves at least 36, 34, 33, 32 edges for (22,47), (23,48), (24,50), (25,51). The refereed chain there has g(19) = 31, so step 4 follows from it with no new search and no X(j,9) cutoffs. I confirmed the needed fact with my own generator: no graph with property F on 19 vertices has 32 or more edges (24 s, no cutoff table).

### COSMETIC

* **C1.** The committed `girth7.log` to `girth20.log` were not produced by the committed `class.c` and `run.sh`. They lack the "# caps" line, and `girth20.log` also lacks the FINAL lines that PRINTALL writes. All counts and results agree with my rerun. Recommit the logs from one clean run. [Done: the shipped logs come from one run of the shipped `run.sh`; the two largest are left out.]
* **C2.** The positive controls of step 1 are quoted in section 3 but are not in `run.sh`. I reproduced them: 43 of 538 at (22,46), 1476 of 16411 at (23,47), 100 of 3958 at (24,49) (`buildK8.py 15 18`, `16 19`, `17 21`).
* **C3.** `run.sh` checks that four certificate lines say OK, but not that their (v, e) are the claimed ones. They are.
* **C4.** The step-3 bounds have a lot of room. To get caps (9,11), which F2 shows is enough, only 19 values X_F(u) are needed, all with F in {35, 345, 356, 3456}. Fifteen of them have slack 3 to 8; only X_{3456}(17) = 21 is needed exactly.
* **C5.** The header comment "KW 3 -> n <= 20" in `class.c` is still stale. The sizes used are right: KW = 5 holds 320 bits, and 276 are needed for 24 vertices.

---

## 2. Step-by-step check

### 2.1 Set-up and order of the cells
* E - 1 > X(v-1, 9) holds in each cell: 46 > 44, 47 > 46, 49 > 47, 50 > 49. So minimum degree at least 2 is available after deleting edges down to exactly E.
* The induction is sound and not circular. Cell v uses only X(j,9) with j < v, each proved earlier, and (22,47) uses X(21,9) = 44, already refereed.
* Minimum degree is used only in conditions 2 and 3 of step 3.

### 2.2 Steps 1 and 2 (near-complete cores)
* Parameters re-derived. An 8-core is closed, since a vertex with two neighbours in it would give a 9-core. So the contraction is simple, with v - 7 vertices and E - s = E - 28 + p edges. For a closed 7-core it has v - 6 vertices and at least E - 21 edges.
* Short cycles lift for m = 9. A cycle of length i = 3..6 avoiding z joins a (9-i)-core of S. A cycle of length i = 3..6 through z joins a marked (10-i)-set, of size 4..7. For i = 7 a marked 3-set is needed, available when p <= t - 3 = 5. My own code confirms the growth lemma for all 948 dense graphs.
* p = 0 is forced when E - 28 = ex7(v-7), because p more edges would exceed the maximum.
* **ex7 recomputed** with my generator (no cutoffs): 7 8 9 11 12 14 15 17 18 20 22 23 25 27 for 7..20 vertices, each with "none" at one more edge. From memory these agree with the published values of ex(n; C3..C6); I had no network to check a source.
* Extremal lists: 13, 3 and 174 isomorphism classes on 16, 17 and 18 vertices. The author's 86, 13 and 1237 labelled graphs hit every class and nothing else. On 16 and 17 vertices every vertex lies on a 7-cycle. On 18 vertices 47 classes have a vertex that does not.
* **K_8 + G, stronger than asked.** I built H for every extremal graph, every choice of z (not only z off all 7-cycles) and every assignment of the neighbours of z to clique vertices. All 756, 199 and 12,389 graphs contain a 9-core. This includes the (25,51) case; the author's 598 labelled candidates correspond to 101 of my 12,389. So the exclusion does not need the "length at least 8 through z" refinement.

### 2.3 Step 3 (sparse closed cores)
* The claim on the outside part is correct. If S has a core of order i and U has a core of order 9 - i, the union is a 9-core, because adding edges between them only raises degrees. So U avoids every order in F, and 9. S closed gives exactly l crossing edges, hence b = E - s - l.
* Conditions 2 and 3 are correct for minimum degree 2. As in the X(21,9) review, condition 3 needs the hypothesis of condition 2, and the code requires both.
* A non-closed 7-core plus a vertex with two neighbours in it is an 8-core with at least 2 more edges, so CAP7 = max(c7, c8 - 2) is right.
* My own stage 1 gives identical survivors, with counts, in all four cells. It also matches the (26,53) list in section 5.
* **X_F recomputed:** all 15 sets F and all u = 3..19 match the author's table exactly (53 s).
* Empirical test: in 1,804 real 9-core-free graphs of minimum degree at least 2 (14 to 26 vertices, including the four certificates), I tested every closed 7- and 8-core against the claims of steps 1 and 3. There was no violation. (Only 12 of these cores are dense 8-cores and none is a dense 7-core, so this mainly tests step 3; the 12,389 + 756 + 199 graphs above are the test of step 1.) Condition 1 was met with equality in 769 cases, so the X_F values are not too small there. Condition 3 was applied 759 times.

### 2.4 Step 4 (class search)
* `class.c` differs from the refereed version only in the cap rule, now for orders 3..8 with cap -1 meaning "forbidden". `capviol` still rejects only after exhibiting a violating set, so no class graph is lost. All the classes are hereditary.
* The cutoffs are true upper bounds for 9-core-free graphs, so the feasibility table is sound. All four searches are empty by level 19.
* See F2 for the independent confirmation that uses no cutoffs.

### 2.5 Lower bounds and thresholds
* My own recursive check of all 9-subsets finds no 9-core in the four certificates (22,46), (23,47), (24,49), (26,52).
* Savings X - 28 - N at N = 13..17 are 3, 4, 4, 5, 5, and at least 6 at N = 18. They are monotone in N (leaf). So Q_5(7) = 16 = H_5(7) and Q_6(7) = 18, against 3k - 5 = 16.
* A short reason for part of the failure: the K_8-plus-bridge construction at N = 16 would need a graph of girth at least 7 with 16 vertices and 21 edges, but ex7(16) = 20.

### 2.6 Re-proof of the whole column
`mine/column.py` runs the same four steps for v = 10..25 with my code only, starting from X(9,9) = 29. Each cell uses only cells proved before it, and every condition-1 rejection that uses X_F is re-proved by exhaustive generation (the author's X_F table is read only to choose which rejections to prove). Result: upper bounds 30 31 32 33 34 36 37 38 40 41 43 44 46 47 49 50, equal to the table and to the claimed cells, in 45 s. So the result no longer depends on `exact.c`, on the X(j,9) table, or on REPORT2 §8 for X(20,9) = 43.

As a check that uses none of the structural lemmas, I ran direct exhaustive search with only the 9-core condition. It gives "none" at (13,34), (14,35), (15,37), (16,38), (17,39), (18,41), (19,42) and (20,44), in agreement with the split method (the last run took 9 minutes and about 20 million graphs per level at its peak). In particular X(20,9) <= 43 now has a proof with no structural lemma.

---

## 3. What was rerun

| what | result |
|---|---|
| `run.sh` from a clean copy (code and `certs.txt` only) | ALL CHECKS PASSED, 5 min 20 s; printed output identical to `run.out` apart from timing |
| logs, timings stripped | `all8.log`, the four `class_*.log` and the 15 `xf/F*.txt` identical; girth logs as in C1 |
| step-1 positive controls | reproduced (C2) |
| own generator `gen.cpp` | reproduces the numbers of graphs on 2..8 vertices (2, 4, 11, 34, 156, 1044, 12346) |
| own ex7, extremal lists, K_8 + G, stage 1, X_F, class F on 19 vertices, certificates, column proof | as reported above |

Not done: direct search without the core split at v = 21..25 (not attempted; by my estimate too much memory for this machine), and the undecided cell (26,53), for which the write-up claims nothing.

Files written for this review, in `thresholds/referees/x22_25_9/`: `gen.cpp`, `core9.cpp`, `step1.py`, `stage1.py`, `xf.py`, `emp.py`, `column.py`, and the logs `girth.log`, `xf.log`, `column.log`, `classF_19_32.log`, `direct_*.log`. [Kept and shipped: `gen.cpp`, `core9.cpp`, `step1.py`, `stage1.py`, `column.py`.]
