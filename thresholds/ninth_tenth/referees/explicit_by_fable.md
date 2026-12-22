# Referee report on EXPLICIT.md ("Explicit jumps in Erdős 614")

Referee: Claude (Fable), hostile reading.

[Referee: Claude Fable 5.2, on [../EXPLICIT.md](../EXPLICIT.md) by GPT-6.3 Astra. The referee's own programs
(`q10.py`, `root.py`, `constr.py`, `sigma10.py`, `slack.py`) and its rerun log are not in this repository; REGIME.md is
explained in [../README.md](../README.md). The repair of I1 that was applied is a different one, proposed by the other
referee (keep $`p=1/2`$ and round, see [../repair/SECTION_N_FIXED.md](../repair/SECTION_N_FIXED.md)); the alternative
below, $`p=43/100`$, is checked there as well.]

## Verdicts

| # | Claim | Verdict | Confidence that the claim is true as stated |
|---|---|---|---|
| 1 | Clique regime and parity switch for every k ≥ 4625, C = 2^48, C' = 11 | **GAP** (no error located; the chain H–U was only sampled, the endpoint has margin 1, part of the input is missing) | 60% for k ≥ 4625; 85% for m ≥ 55000 with log max(2m², n) ≤ √(m/50) (sections A–E, redone in full); 70% for C = 2^48 |
| 2 | Q_9(k) = 4k − 8 for k ≥ 69 | **CORRECT WITH REPAIRS** (one wrong justification in N, repaired below) | 95% for k ≥ 448; 85% for 78 ≤ k < 448; 70% for k = 69…75 |
| 3 | Ten-residue formula for Q_10(k), k ≥ 70 | **CORRECT WITH REPAIRS** (same repair) | 93% for k ≥ 448; 85% for 83 ≤ k < 448; 65% for k = 70…75 |
| 4 | Exact finite formulas for Q_11, Q_12, … and smaller exact ranges (k = 738 to n = 124713) | **GAP** | G-formula: true if claim 1 is, but it is the definition restated as a finite search; S-list: 50%; k = 738 row: 80% |

## What I did

1. Reran every certificate program (`short, padding, fractions, arcs, pending, contact, intermediate, audit, capfive, survey, tenth`), one at a time. All outputs are identical to the author's `*.out` files except timing fields (`runlog.txt`). Longest run 74 s.
2. Redid by hand, line by line: A (charge removal, deletion bound, including the sharpened exponent used in N), B (all of it, with every numerical row), C, D, E, F, the arithmetic of G, the numerics of H, I and the joined range, the three charge-count arguments of Q, T and U, the setup and the constants of J that I list below, and N plus the capfive variant of U.
3. Read `smallcap.py, short.py, capfive.py, arcs.py, contact.py, ten.py, survey.py, tenth.py, audit.py` against the text.
4. Wrote independent checks for the tenth threshold (below).

## Independent checks of the tenth threshold (claim 3)

- `q10.py`: my own circuit list for Z (networkx, 771 circuits, agrees) and an integer program (HiGHS) for the least total length at girth ≥ k, k = 60…120. Result: 10·W_min − 42k = v_r for every residue except r = 2 (6 instead of 16) and r = 8 (4 instead of 14), exactly as the author states.
- `root.py`: enumerates **all** optimal integer metrics by branching (k = 72, 82: 18 each; k = 78, 88: 3 each; the author's counts) and tests **every** root placement by brute force: every kernel vertex and every edge interior, every split of the incidences between the root and its contracted neighbour, every label partition, the three allowed-length rules applied to all 771 circuits. No placement passes for r = 2 or r = 8. Control: at k = 74 the same checker finds placements for all 51 optimal metrics. So the two "possible improvements" are excluded without using the author's `support()` test.
- `constr.py`: the ten printed vectors x_r, checked for k = 70…169 with my circuit list and my rule checker (bridge mode, and the root on edge 6 with equal labels for r = 8).
- `sigma10.py`: my own linear program for each of the 455 kernels of the author's generator, with checks that they are cubic, connected, of girth ≥ 5 and pairwise non-isomorphic. 455 is the known number of connected cubic graphs of girth ≥ 5 on 18 vertices, so non-isomorphism proves the list complete. Result at the end of this file.
- The reduction of the lower bound (contract one root edge, girth ≥ k with q + 9 edges, other kernels cost ≥ 17k/4 > 4.2k + 1.4 for k > 28, triangle and quadrilateral kernels cost ≥ 4 + 1/4) is correct. The root test in O is a correct necessary condition; I rederived the cases (root side holds 0, 1, 2 or 3 incidences).
- Agreement with the inputs: Q_9 = 4k − 8 = σ_9·k + 1 − 9 with σ_9 = 4 (NINTH_opus Theorem 1, NINTH_astra); σ_10 = 21/5 ≥ 108/26 = (27/26)σ_9, the bound of NINTH_astra; Koch's Lemma 16 is quoted correctly (s + j ≥ gσ_j + 1, g = k). The upper bound Q_9 ≤ 4k − 8 for k ≥ 40 is NINTH_opus Theorem 2.

Given exactness of the clique formula at n ≤ b + Q_10(k), claim 3 is right. What is left is that exactness.

## Issues, by location

### Claim 2 and 3

**I1. Section N, "Small-set bound", sentence "choosing the permanent set with probability 1/2, with expected final fraction at most 1/2 + 5/256". WRONG as written, repairable.**
With p = 1/2 and minimum degree 8 the expected number of added vertices per vertex is 2·2^−8 + 8·2^−8 = 10/256 (the formula of C gives (2·½ + 8·½)·2^−7 = 5/128). The final fraction is 0.539, so only 0.461·v independent removals follow, not 0.48·v, and v = ⌊(25T − 1)/12⌋ and the whole A column of short.out would be unjustified.
Repair: take p = 43/100. Then p + (2(1 − p) + 8p)(1 − p)^7 = 0.51953 < 0.52, so 0.48·v holds and the programs stand unchanged (`slack.py`, first line). All rows of N, the U rows for m = 71…77, and with them Q_9 for 69 ≤ k < 448 and Q_10 for 70 ≤ k < 448, depend on this constant.

**I2. Sections N and U (capfive), rows m = 71…77: margins of 1 to 8 vertices.**
`capfive.out`: total 70 at m = 71 (n = 338), 71 at m = 72 (n = 356), 71 at m = 73 (n = 363). The plain N certificate fails at these orders by 1 to 12 vertices (`slack.py`: slack −12, −8, −6, −4, −1, 0, 2 for m = 71…77), so k = 69…75 rest on the three extra devices of U (five reserved vertices in all, n − b in the charge count, trimmed increments). I checked each device and found it sound, and the string replacements in capfive.py do what the text says, but an error of one vertex in the count s + 4d − 2 or in the trial allowance would remove k = 69 and k = 70. From m = 85 on the slack at the needed order is ≥ 15 and grows (33 at m = 100, 127 at m = 200), and from m = 450 section F alone suffices and N is not needed.

**I3. Section N, `dense()` in smallcap.py, the doubling loop `while (n+2*(lo+1))**h<=n**(h+1): lo=2*lo+1`.**
The loop can leave `lo` above the true maximum (it tests lo + 1 and jumps to 2·lo + 1). The result is then an over-estimate of the loss bound x, which is the safe direction. Not an error in the certificate; the comment in the text ("largest integer y") is not what the code computes in that case.

**I4. Section O relies on N's rows for 78 ≤ m ≤ 850 through the single assertion 5n ≥ 26(m − 2) − 28 in tenth.py.** Correct: b + Q_10 ≤ (26k − 28)/5. Checked.

**I5. Section F, count "4p(4p + 1)".** The text says each start uses "at most 2(p+1) − 1" vertices, which gives 4p + 3 per neighbour, not 4p + 1. The exact count is 2p per start (the first vertex is shared, the two branches reach depths p and p + 1), so 4p(4p + 1) is right and the sentence is loose. With the looser 4p + 3 the check at m = 450 would fail (470 > 450). No effect after the correction.

### Claim 1

**I6. Not verified to referee standard: the cost recurrences of K, M, P, Q and R.**
I checked that contact.py and arcs.py implement the cost terms the text lists, and I redid the lemmas behind H's path step (spacing a, depth D_a), Q's contact method (interval count, allowance y) and the three charge bounds (.345, .260, .2588). I did not redo: K's third bound for b' = 2, M's circular walk between cuts with an interior root, P's delayed activation (termination and the claim that E still bounds the degree charges), Q's "first violation" and emergency steps, the claim in T that at most six emergency steps fit. Each is a page of case analysis whose output is a number of vertices.

**I7. Section U, last line: 746 + 3336 + 108 + 436 = 4626 < 4627.** Margin one vertex after about ten stacked refinements (T: 4649 < 4650, Q: 4795 < 4796, P: 6744 < 6745). The cutoff k_0 = 4625 is the least value the bookkeeping allows, not a robust one. A single miscount anywhere in I6 moves k_0, though only by a little: each row has the same structure, so the damage would be local.

**I8. REGIME.md is not in the folder.** E quotes its §§4.3–4.4 and G its §§1–2, 6. I could not read it, so I rederived what is used: the peeling bound of 1.5 edges per vertex, the triangle-and-pairs conclusion for empty T (correct, including the parity cases), the failed-start bound n/a, the count s + 1, the rooted test table of G and the switch arithmetic (q_* = D + 2J + 1, tie at q_*, possible tie at q_* + 2, spacing four from A with t = 5). All correct. The result is therefore not conditional on REGIME.md in these places, but the text presents them as quoted from an unrefereed source that the reader does not have.

**I9. Section J (C = 2^48) rests on Koch's Lemmas 9 and 10 and on five quantitative statements from his "Contacts" step** (p ≥ 1/24, the pair bound ((pR)² − pR)/(2R²), the cost 2^−d, a ≤ l², surplus ≥ a). These are quoted with Koch's own constants, which the rules allow, and the constants derived on top of them are the author's: I rechecked l > 2^48/50, R > 2^48, 2^41·R < m < R², 1000g² < m, n > R^300, β < R^−98, |A| ≥ R/(64·10^6), index ≤ 768·10^6, at most 2·10^9 summands, total cost below 2^41·R. I did not redo "the two-end probability exceeds 1/1200" and "the remaining mass exceeds 1/2000", which need Koch's walk argument in full. Koch's proofs of these steps are a few lines each and unrefereed; C = 2^48 is exactly as reliable as they are.

**I10. audit.py certifies inequalities in floating point** (rule: integer arithmetic). Affected: B's table, C, D's total 54650 < 55000, H's totals, and in U `13/m+(1.62*159)**2/(2*m*m)<.0044` (value .004359), the surplus > .0003 (value .000407), `16*(.0631*m*m-2)>1.008*m*m`. Every margin is at least 10^−5 relative, far above double rounding, and the one tight power test (2^26·10000^2312 < 10079^2312) is in integers. Formal defect only.

**I11. "C' = 11".** Follows from J < R = ⌈5m log m⌉ (Moore, rank < 4m log m + 2m + 2). Correct; 10 would do. Stated only "within the indicated domain": for 4627 ≤ m < 55000 nothing is proved beyond n = 2m², and the text says so. Claim 1 as worded in the task ("complete clique regime and the parity switch") is covered, since the switch is at n < m² + 10m log m + m.

**I12. Paths.** The text cites `work/*.py`; the files were delivered in another folder. The programs open `work/...`, so they run only from a folder that has a `work/` copy.

### Claim 4

**I13. Section G, the boxed formula for Q_j.** Given claim 1 it is correct, but A_j(q) is the rooted existence question itself, bounded by 2j kernel vertices, lengths ≤ k + 3 and b labels. It is a finite decision procedure of size exponential in j with j up to 5m log m, not a formula or a certified table, and no value of Q_11 is produced for any k. The task asked for "explicit formulas or certified tables".

**I14. Section S, "A second finite formula".** The list is quoted from the last half page of Koch's proof of Theorem 13 (the "Residues" step), which Koch states only for m ≥ max(65536, 256(j + 2)) and m − 2 > 72j(1 + ⌈log(4j + 4)⌉). The extension below that range is one paragraph: it drops Koch's separation of ranks j and j + 1 "by zero charge" and restricts partitions to b classes. Plausible, but the cone argument is Koch's sketch, unrefereed, and the paragraph does not re-prove coverage with the label restriction. GAP. The sub-claims "Approximation by ordinary girth" and "Lower count for J" are elementary; I checked the first (120 log² m) only for its arithmetic.

**I15. k = 738, n = 124713.** This is row m = 740 of short.out (total 739 < 740, margin 1 by construction of the search). It depends on I1 (repaired) and on N. The L, M and R tables (fractions.py, arcs.py, intermediate.py) reproduce; I did not redo L's proof beyond the parts N shares.

## Sections redone in full with no error found

A (including the bridge case and hanging trees), B (five table rows, the high-degree part, both payment cases), C (survival probability 0.108 at h = 48, both iterations), D (surplus .013N, the five-group argument, string and singleton cases, the fit 54650 < 55000), E (T_0 ≤ 539, additions < 1959, class size .064N/2501 > m/2 + 16L + 110, parity of |Z|), F, G's arithmetic, H's numerics (16636 < 17000) and its spacing lemma, I (Σ(a_t − 1) ≤ 12), the joined range (18034 < 18500), the charge counts of Q, T and U.

## Result of sigma10.py

455 graphs, all cubic, connected, girth ≥ 5, no two isomorphic (445 classes by circuit-length spectrum, largest class 3, zero isomorphic pairs), so the list is complete. My LP values: exactly one graph at 4.2 (index 1, 771 circuits, the author's Z), exactly one at 4.25, the next at 30/7. This agrees with survey.out. The LP is floating point, used as a cross-check of the author's exact packing certificates, whose integer checks in `solve()` I read and accept (the lower bound needs only that the packed sets are circuits, which they are).

constr.py: all 100 constructions k = 70…169 pass (totals, girth, no forbidden length, root on edge 6 for r = 8).
