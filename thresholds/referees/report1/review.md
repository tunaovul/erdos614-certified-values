> Report of a separate AI referee session on REPORT.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Adversarial referee report on REPORT.md (Erdős #614, plateau 2 / DC(m))

Referee: a Claude Fable 5.2 session that did not write the work (author: GPT-6.3 Astra, unrefereed). 2026-12-17.
Nothing here is Lean-verified; "CORRECT" below means "I re-derived every line and found no gap", not a formal proof.
Files read: REPORT.md, verify.py, check.py, PROOF_ALL_K.md, our first attempt at this threshold ("plateau2_1", not
shipped), materials/exact_1.md, WRITEUP.md. The code of this review was not kept; what each test did is described in §6 so it can be rewritten.

## 0. Verdict

| part of REPORT.md | verdict |
|---|---|
| §1 comparison with the tables (six in-range discrepancies, k = 2, 3 remarks) | CORRECT (reproduced) |
| §2 inputs, P-bounds, closed cores, girth bounds (3) + refinement, Moore/peel, C4/girth-5 bounds | CORRECT |
| §3 largest core below m, case d ≥ 4 | CORRECT, one FALSE side remark (E1), harmless where it is stated |
| §4 dense cores (d ≥ 3 excluded; closed order m−2; closed order m−1 = Theorem P) | CORRECT after FIXING E1 (the needed instances hold; checked by my script, not by verify.py) |
| §5 sparse cores: interval claim, "S is a cycle", switching cores, growth | CORRECT; tail has an arithmetic typo (E2), conclusion unaffected |
| §6 constructions (generic bridge lemma, theta, correction of plateau2_1 §3) | CORRECT (also brute-forced m = 9..12) |
| verify.py | checks what §3 and §5 need, correctly; does NOT check the Moore-bound instances of §4 (E1) nor any §4 inequality (those are proved by hand in the text; I re-checked all of them numerically for 10 ≤ m < 200) |
| analytic tail m ≥ 200 | CORRECT by hand (E2 fixed) |
| base cases 6 ≤ m ≤ 9 from the tables | CORRECT: all 4+5+5+6 cells (1) are in the tables and equal C(m−1)+N+1+[N=J(m)] |
| "Q_3 construction, k ≥ 7" announced in the header | NOT IN THE FILE (report ends at §6; Astra hit its limit). GAP as a document. An independent reconstruction (§5 below) is correct and brute-force verified for k = 7..10 |

**Overall.** I found no gap in the proof of DC(m), m ≥ 10, nor in the deduction of plateau 2
(f = F−1 for k ≤ q < Q_2, f = F−2 at Q_2 = ⌈3k/2⌉−1, all k ≥ 4). Two FIXABLE slips (E1, E2), one missing section.
Confidence that the argument is correct as mathematics, relative to its inputs: about 85–90%.
Inputs it stands on (not re-refereed here): (i) the lab's all-k band/boundary theorem (hand proof, two AI referees, no human);
(ii) the computer tables, **including 52 cells outside the band and outside the plateau-2 range** (see §2.3);
(iii) classical bounds (Mantel, Reiman, girth-5, Moore). Same-family caveat does not apply to the author (GPT) but
does apply to the lab theorem's referees. Not Lean.

## 1. The reduction, line by line (CHECK 1)

Notation as in the report: t = |S| = m−d, U = V∖S, u = N+d−1, s = e(S), b = e(U), E = C(m−1)+N+2+ε, B = E−u.

**1.1 "Largest core of order below m" (§3). CORRECT.** S is chosen with |S| maximum among *all* cores of order < m.
Then "no core has order in [t+1, m]" is true by definition (orders t+1..m−1 by maximality, m by hypothesis); nothing
about nestedness or unions is needed for this. Unions (F2) are used only in three correct ways: S ∪ (disjoint core of
U), S ∪ {vertex with two neighbours in S} (so S is closed), and unions of small cores inside one part (§1.3).
(4) s + b ≥ E − u needs only "closed". Existence of a core of order < m: girth ≥ m+1 otherwise, n < 5m/2 < M(m+1)
(true: M(11) = 94), e ≤ 2n−4 < E (checked 10 ≤ m < 200; trivially true beyond).

**1.2 d ≥ 4 (§3). CORRECT.** A cycle of length ℓ ≤ d in U gives a core of order t+ℓ ∈ [t+3, m]; a cycle of length
i ≤ d+1 through the contracted vertex lifts to a core of order t+i−1 ∈ [t+2, m]. So girth(H/S) ≥ d+1 ≥ 5 and
e(H/S) = E − s ≤ w√(w−1)/2, w = u+1. verify.py's first loop is exactly "E − ⌊w√(w−1)/2⌋ > C(t) (t < 7), > t²/4 (t ≥ 7)"
for 3 ≤ t ≤ m−4. Tail: w < 2.5m gives w√(w−1)/2 < 1.98 m^{1.5} ≤ 0.14 m² for m ≥ 200 (ratio 0.1398 at m = 200), E > 0.49 m². OK.

**1.3 Small cores in the other part / contraction (§4, §5). CORRECT.**
- "Orders [R−h, m−3] forbidden in U": for j in that range take i = max(3, R−j) ∈ [3, h]; i + j ∈ [R, m]. OK.
- Union Q of cores of order ≤ L: the union of two has order ≤ 2L ≤ m−3 (resp. ≤ m−a) and is a core, so it cannot lie in
  the forbidden window, hence ≤ L; induct. Every core not inside Q is above the window. OK.
- Q closed in its part: Q + v would be a core not inside Q of order x+1 ≤ L+1 ≤ window top. OK.
- Contraction of a closed core: simple graph, e drops by e(Q); a cycle of length i through the contracted vertex is a path
  on i−1 ≥ 2 outside vertices whose ends attach to Q, and Q ∪ path is a core of order x+i−1. OK.
- §4, x > 0: order R−x is absent in S (S-core ∪ Q would have order R, forbidden for both definitions of R), and
  4 ≤ R−x ≤ t ≤ 2(R−x)−4 (I re-checked: R−x ≥ h+1 = ⌊(R+4)/2⌋), so the band bound applies with the right parameters.
  The identity "lower bound = x(m−2−x)+2+ε for d = 1, 2" and the step "d → d+1 raises it by t−x−2 ≥ 2, the target by 2"
  are right. e(G) ≤ 2w−4 needs **w < M(m−1−x)** — see E1.
- §4, x = 0, d ≥ 3: peel d−3 vertices (u < M(m−2) holds: checked), then N+2 < 2m−6 vertices of girth ≥ m−2 have cycle
  rank ≤ 2, so b ≤ N+3+2(d−3) < E−u−C(t). OK.
- Closed order m−2: p ≤ N+3−m−ε ≤ t−3, so lab Lemma B applies with "m−1" := t (sizes 3..t−1 = m−j for 3 ≤ j ≤ m−3);
  j = 2 uses all of S. girth(H/S) ≥ m−2 on N+2 < 2m−6 vertices, so e(H/S) ≤ N+3 < N+m+ε ≤ E−s. OK. The argument only
  forbids order m, so it is valid when another core of order m−1 exists (needed in §5, d = 1, l = m−2). OK.
- Closed order m−1: p ≤ N−1−ε ≤ 2m−9; the strengthened growth lemma (Lemma B″ of plateau2_1) is re-proved correctly
  (I re-derived both missing-edge counts: 2m−7+(y−1)(z−1) and C(y)+C(z)+(m−2−y)+(m−2−y−z) ≥ 2m−8). Cycle rank
  p+2+ε ≤ 2 forces p = ε = 0; then j = m−3 is excluded too, all cycles through s* have length ≥ m−1, refinement of (3)
  gives N ≥ J(m), contradiction. OK.

**1.4 Sparse side (§5). CORRECT.**
- Cap iteration: s_i is always a valid upper bound for s (if b ≥ B−s_i > P(u,r) then U has an r-core, S has no
  (m−r)-core, s ≤ P(t, m−r)). verify.py implements exactly this and stops when every r ∈ [4, ⌈(m+2)/2⌉] is forced.
- x = 0: girth(S) ≥ m−a+1 and t < ⌈3g/2⌉−1 give cycle rank ≤ 1; min degree 2 ⇒ S is a cycle, s = t.
- x > 0: s ≤ C(x)+w+1 (cycle rank ≤ 2 since w < 2g−2), b ≤ P(u, m−x) (Q ⊂ S is a core of order x), sum < B. OK.
- Switching: b ≥ A = C(m−2)+1+ε > P(u, m−2) ⇒ (m−2)-core in U ⇒ d ≠ 3. Growing inside U stays ≤ t by maximality of t
  (orders move by one, so they cannot jump over [t+1, m]). e(K) ≥ A − C(u−l+1) > l²/4. Three cases: l = m−1 (dense closed
  (m−1)-core), l = m−2 with a vertex of H−K having two neighbours in K (then d = 1 and K+v has ≥ y+2 > (m−1)²/4 edges),
  or K closed in H (dense closed (m−2)-core). All three are killed by §4. OK.
- Every "P" used has r < m, so the induction only uses (1) at smaller parameters. OK.

**E1 (FIXABLE, §3 last sentence / §4).** "In fact M(⌈(m+1)/2⌉) > 5m/2 for m ≥ 10, directly at 10 and 11" is FALSE for
m = 10..15: M(6) = 14 < 25, M(7) = 22 < 30, M(8) = 30 < 35 (true from m = 16). §4 quotes it ("w < 5m/2 < M(g)").
What §4 needs is only w = N+d−x < M(m−1−x) for the admissible x (3 ≤ x ≤ R−1−h). I checked this for every
(m, N, d, x), 10 ≤ m < 200, all d with t ≥ 7: it always holds (e.g. m = 10: only x = 3, g = 6, w ≤ 10 < 14), and
u < M(m−2) for the peeling step too. For m ≥ 16 the report's inequality is true as stated. So: replace the sentence by
the direct check. verify.py does not contain this check.

**E2 (FIXABLE, §5 tail).** "at most u(u−1)/(2.4·2.38) < 0.20 m²" is off by a factor 2: averaging gives
ex*(u,r) ≤ C(u)·(r²/2)/C(D(r)) = u(u−1) r² / (2 D(D−1)) ≤ u(u−1)/(2·2.4·2.38) ≤ 0.197 m² (u ≤ 1.5m). As printed the
expression is 0.39 m² and would not prove the claim; with the factor it does (0.197 < 0.245).

## 2. Uses of the band/boundary theorem and of the tables (CHECK 2)

2.1 Band/boundary theorem (ex*(v,r) = C(r−1)+v−r+1+[v = 2r−3], r ≤ v ≤ 2r−3, r ≥ 4) is used: in Lemma A (weak form,
t ≥ 7; every use has t ≥ 7 since m ≥ 10, d ≤ 3, or by §3); for the extra order h = m/2+1 when d = 2, m even
(h ≤ t = 2h−4, and C(h−1)+t−h+1 < t²/4 ⟺ m² − 10m + 24 > 0); for s in §4 (range re-checked above); in P rule 3;
N = m−2 is the boundary case itself. Lemma B is used with t ≥ 4 vertices, ≤ t−3 missing edges — same statement as the
lab's with m−1 = t. All parameters and ranges are right.

2.2 Base cases. (1) for 6 ≤ m ≤ 9 needs ex*(m−1+N, m), m−2 ≤ N ≤ J(m) = 5, 7, 8, 10: cells n ≤ 10, 13, 15, 18 for
k = 4, 5, 6, 7. All are in the tables (two solvers) and equal the formula (asserted by verify.py `compare()` and by my
own parser of the ex* lines of materials/exact_1.md). k = 8: the only certified plateau cell, ex*(18,10) = 46 = C(9)+9+1, agrees.
k = 4..7 jump cells (q = 5, 7, 8, 10) agree. k = 3: saving 3 at Q_2 = 4, k = 2: 1 — as the report says; "k ≥ 4" is needed.

2.3 **Dependency worth stating in any write-up.** The finite verification (10 ≤ m < 200) touches 90 table cells, of
which 52 lie outside both the band/boundary and the (1) range: r = 4: n = 8..20; r = 5: n = 8..23; r = 6: n = 11..20;
r = 7: n = 14..20; r = 8: n = 16..20; r = 9: n = 19. Without any table cell (theorem + (1) only) the check FAILS for
m = 10..29, 31, 35; with only the r ≤ 5 cells it fails at m = 10, 11, 13; single-cell removal (m < 45) breaks only at
(13,6) (ex*(13,6) = 22). So the proof for small m genuinely rests on computer values far from the band (all certified
by two solvers except k = 3, n = 21..23, solver 1 + OEIS). The tables are consistent with the formula-only bounds
(no cell exceeds the table-free P). The report discloses this ("exact data used … precisely the cells of §1").

## 3. verify.py and the tail (CHECK 3)

Run from a separate copy (with materials/exact_1.md and the certified WRITEUP.md): 153 cells, the six in-range discrepancies, counts 1,230,915 / 28,785 / 1,810,320 / 28,785,
max one cap reduction. 1.5 s.
- Table parsing: `*` are only bold markers; "B" rows are expanded with the band formula; overlap of the two tables asserted. OK.
- U(n,r) = the report's P with the right precedence; r = 4 Reiman floor and rule 4 floor are valid; rule 3 = band +
  boundary + (1). Every call has r < m.
- Loop 1 = §3 (d ≥ 4). Loop 2 = interval claim with a = 4, h = ⌈(m+2)/2⌉. Then 2L ≤ m−a, 2t < 3g−2, for each x:
  g ≥ 3, w < 2g−2, C(x)+w+1+U(u,m−x) < B; A = C(m−2)+1+ε > U(u,m−2); growth 4y > l², and 4(y+2) > (m−1)² for d = 1, l = m−2.
  These are exactly the inequalities §3 and §5 need. Not in the script: all of §4 (hand-proved; my re-check covers
  them, incl. E1) and the first claim 2n−4 < E.
- My own re-implementation (own table parser, all §3/§4/§5 conditions incl. Lemma-A ranges, Moore instances, L ≤ ⌊(m−3)/2⌋,
  x+1 ≤ window top, p-bounds): 0 failures for 10 ≤ m < 200.
- Tail m ≥ 200 by hand: §3 (above); (5): b ≥ (m−1)(m−3)/4 ≥ 0.245 m² (needs m ≥ 200: equality margin 0.75 at m = 200);
  u ≤ 1.5m−1.5; r ≥ 50; u ≤ D(r): P ≤ r²/2+u+2 ≤ 0.2113 m² + 1.5m + 0.5 < 0.22 m²; u > D(r): E2-corrected 0.197 m²;
  u ≥ m−1 > h so the orders exist at all. 2L < 0.7m ≤ m−a; x = 0: g ≥ 3m/4, 2t < 3g−2; x > 0: 2g−2−w ≥ m−2a+2−x > 0,
  u ≤ D(m−x) (D(m−x) ≥ 1.625m−5), sum = C(m−1) − x(m−1−x) + N + 4 < B since x(m−1−x) ≥ 3m−12; A > C(m−3)+u−m+3 ⟺ u < 2m−5;
  growth: y ≥ 0.375m² − 3.75m + 1 > (m−1)²/4 for m > 26. All fine. §4 is analytic for all m (E1 true for m ≥ 16).

## 4. Adversarial tests (CHECK 4) — no counterexample found

Exhaustive / structured tests of every reusable lemma (girth bounds and the refinement, Moore/peel, the growth lemma for
p ≤ 2m−9, Lemma A weak form), brute force of all constructions, and a direct counterexample search for the theorem at
m = 10, 11 (all plateau and jump cells that are not in the tables but small enough to search). Nothing found; details
and counts in §6. The "largest core below m", union and contraction steps are definitional/one-line and were checked by
hand (§1.1, §1.3), not by search. Comparison with the tables for k ≤ 8: §2.2 (all agree).
What was NOT feasible: exhaustive enumeration at m = 10 (n ≥ 19), so DC(m) itself is tested only through the local
search and through its lemmas.

## 5. Constructions (CHECK 5)

- Generic lemma of §6 (K_{m−1} + one bridge + B_0 of girth ≥ m−2 with no m-core is F_m-free): proof CORRECT (a mixed
  core has ≥ 3 clique vertices and its outside part is not a forest because only the bridge end can have outside degree 1).
  Astra's criticism of plateau2_1 §3 is right: there "X∩U is ∅, a cycle or the whole theta" is false (a cycle plus a
  partial path ending at the bridge vertex is possible); the conclusion survives.
- Theta with path lengths ⌊k/2⌋, ⌈k/2⌉, ⌈k/2⌉: J(m) vertices, cycles k, k or k+1, cores of orders m−2, m−1, J(m) only;
  J(m) > m ⟺ m ≥ 9. Brute force over all m-subsets: F_m-free with C(m−1)+J+2 edges for m = 9, 10, 11, 12
  (n = 18, 20, 23, 25), and for every choice of the bridge end on the theta (m = 9, 10). For m = 7, 8 the same graph
  DOES contain an m-core (the theta itself), as the report says. Cycle + pendants: checked m = 8..11.
- **Q_3 (third saving at q = 2k−2, k ≥ 7): not in the file.** Reconstruction that fits the announced range: B_0 = a
  subdivision of K_4 with opposite edges of equal lengths x, y, z, x+y+z = k (2k−2 vertices, 2k edges, four faces of
  length k). Its cores are: faces (k), the three "4-cycles" 2(k−x), 2(k−y), 2(k−z), the six thetas (2k−1−x etc.), and
  everything (2k−2). Girth ≥ k ⟺ x, y, z ≤ k/2; no m-core ⟺ none of x, y, z equals k/2−1 or k−3 (and k ≠ 4). For
  k ≥ 7: (⌊k/2⌋, ⌊k/2⌋, 1) for odd k, (k/2, k/2−2, 2) for even k. Impossible for k = 6 (matches "k ≥ 7"). With the
  generic lemma: ex*(3k−1, k+2) ≥ C(k+1)+(2k−2)+3, i.e. f(3k−1, k) ≤ F−3. Brute force (all m-subsets, every bridge
  end): F_m-free with the stated edge count for k = 7 (3,3,1), (3,2,2); k = 8 (4,2,2); k = 9 (4,4,1), (4,3,2), (3,3,3);
  k = 10 (5,3,2); and NOT F_m-free exactly in the predicted bad cases k = 8 (4,3,1), (3,3,2); k = 10 (4,4,2); k = 6.
  This is only the construction (upper bound on f); no matching lower bound, and no table cell exists at k = 7, q = 12.
  Whether this is Astra's construction is unknown.

## 6. Tests run by the referee

| test | what | result |
|---|---|---|
| verify.py rerun | as shipped | identical output |
| own numerics (10 ≤ m < 200) | every inequality/range of §3, §4, §5, incl. Moore instances (E1) | 0 failures; "in fact" claim false at m = 10..15 |
| table dependence | rerun with table cells removed | see §2.3 |
| girth bounds (3), refinement, Moore/peel e ≤ 2v−4, Reiman, girth-5 | all 1253 graphs on ≤ 7 vertices, 20 000 random sparse graphs (8–18 vertices), all thetas with paths ≤ 7, all K_4-subdivisions with edge lengths ≤ 4 (644k refinement instances) | 0 violations |
| growth lemma for a closed (m−1)-core (p ≤ 2m−9, sizes 4..m−2, equal/distinct marks) | exhaustive m = 7 (4608 cores), random m = 8 (2489), m = 9 (498); fails at p = 2m−8 (sharp) | 0 violations |
| Lemma A weak form (orders 3..⌊(t+3)/2⌋ when e > t²/4) | 3050 graphs, t = 7..11, e = ⌊t²/4⌋+1 (random, bipartite+edges, clique+sparse) | 0 violations |
| constructions | §5 above | as stated |
| counterexample search for the theorem itself | hill climbing on F_m-free graphs (remove 1–4 edges or a vertex, greedy refill, exact m-core test), many seeds (empty, K_{m−2}, K_{m−3}, K_{m−1} minus matching, K_{a,b}, the constructions) | see below |

Hill-climb results (target = claimed ex*; the searcher reaches the certified values 46 at (18,10), 29, 31 at (14,8), (15,8),
40 at (18,9) within seconds, and finds the claimed maxima from an empty seed, so it is not vacuous):

| (n, m) = (n, k+2) | claimed ex* | seeds × iterations | best found | exceeded? |
|---|---|---|---|---|
| (18,10) certified cell | 46 | 1 × 60 000 | 46 | no |
| (19,10) plateau, N = 10 | 47 | 6 × 90 000 (empty, K_8, K_7, K_9 minus matching, K_{4,5}, cycle construction) | 47 in each run (first reached after 41–97 iterations) | no |
| (20,10) jump, N = J = 11 | 49 | 6 × 50 000 (same seeds, theta construction) | 49 in each run | no |
| (20,11) N = 10 | 56 | 4 × 40 000 (empty, K_9, K_10 minus matching, K_{5,5}) | 56 each | no |
| (21,11) N = 11 | 57 | 4 × 25 000 | 57 each | no |
| (22,11) N = 12 | 58 | 4 × 12 000 | 58 each | no |
| (23,11) jump, N = J = 13 | 60 | 4 × 7 000 | 60 each | no |

About 1.2 million local-search iterations in total, each a full greedy refill with an exact test; the claimed value is
hit in every run and never exceeded. This is evidence, not proof (a local search cannot certify an upper bound), but it
is a much stronger search than the lab's earlier annealing (which only found 48 at (20,10)).

Extended numerics: my re-implementation also passes for 200 ≤ m < 320 with the finite parameters (a, h) = (4, ⌈(m+2)/2⌉),
so the finite method and the analytic tail overlap.

## 7. What I would require before this is called a result
1. Fix E1 and E2 in the text; add the Moore-instance check and the §4 inequalities to the verifier (cheap).
2. Write the Q_3 construction down (or use the reconstruction of §5) — it is announced but absent.
3. State the table dependency (§2.3) explicitly: 52 non-band cells are used; cells with n ≤ 18 suffice (I re-ran the
   check with all cells n ≥ 19 removed: passes), and all of those are certified by two solvers.
4. The lab theorem (band/boundary, Lemmas A, B) is the load-bearing input and is itself unrefereed by humans.
5. Needed before any stronger claim: a second independent referee. This is a hand proof + computer tables, not Lean.
