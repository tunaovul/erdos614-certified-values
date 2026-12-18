# Erdős #614 — exact attempt 1 (exhaustive search with certificates)

STATUS: finished (about 105 min). All four targets certified; tables extended to n = 20 for k = 4, 5, 6.
Everything here is a computer result (C program + independent checks), not a Lean proof, and
novelty is unchecked beyond our literature notes (no web in this attempt).

Code, logs, certificates: `exact/` at the root of this repository
- `exact.c` — the solver (cc -O2; `-DKW=8` build `exact8` for n > 21).
- `chain.py` — runs the solver for n = m, m+1, ... using only bounds proved by earlier runs.
- `logs/m<m>_n<n>.log` — one exhaustive-search log per value (windows, per-level counts, result).
- `certs/H_n<n>_m<m>_e<e>.txt` — one extremal complement graph H per value.
- `verify.py` — independent brute-force verifier of the certificates (pure Python, no shared code).
- `brute.c`, `crosscheck.sh` — independent validation of the generator against labelled brute force.

Notation: m = k+2; H = complement of G; H is *F_m-free* if no m-set S has δ(H[S]) ≥ 2;
ex*(n,m) = max e(H) over F_m-free H on n vertices; f(n,k) = C(n,2) − ex*(n,k+2) (Tang–Ma; `verify.py`
checks both forms on every certificate).

## 1. Results for the four targets

| target | previous interval | value | ex*(n,m) | upper-bound cert (graph) | lower-bound proof (log) |
|---|---|---|---|---|---|
| f(14,6) | [59,62] | **62** | ex*(14,8) = 29 | `certs/H_n14_m8_e29.txt` | `logs/m8_n14.log` (+ chain n = 8..13) |
| f(15,5) | [77,79] | **78** | ex*(15,7) = 27 | `certs/H_n15_m7_e27.txt` | `logs/m7_n15.log` (+ chain n = 7..14) |
| f(15,7) | [66,69] | **69** | ex*(15,9) = 36 | `certs/H_n15_m9_e36.txt` | `logs/m9_n15.log` (+ chain n = 9..14) |
| f(19,4) | [136,138] | **138** | ex*(19,6) = 33 | `certs/H_n19_m6_e33.txt` | `logs/m6_n19.log` (+ chain n = 6..18) |

"f ≤ value" is the explicit graph (checked by `verify.py` in both formulations, all C(n,m) subsets).
"f ≥ value" is the exhaustive search: the log of the run for (n,m) enumerates every F_m-free graph on n
vertices with ≥ ex*(n−1,m)+1 edges and reports the maximum edge count; the values ex*(j,m), j < n, that it
uses as cutoffs were proved by the earlier runs of the same chain (none is taken from Shmalo or OEIS).
f(15,7) = 69 = (3k²−k)/2 − 1 at k = 7 is the first instance of the gap (n = 2k+1, 7 ≤ k ≤ 659);
the chain also proves the band values f(n,7), n ≤ 14, which our literature notes lists as paper-only.

## 2. Full tables produced by the chains
All values below come from `python3 table.py` over `logs/`; every one has a certificate in `certs/`
(105 certificates, all pass `verify.py`) and an exhaustive log. Chains are self-contained from n = m.
**Bold** = not in our literature notes' list of known exact values (k=4: n ≤ 18, k=5: n ≤ 14, k=6: n ≤ 13;
k ≥ 7 only via unreviewed paper proofs in the band n ≤ 2k). Novelty beyond our literature notes is unchecked.

| k | n range | f(n,k) |
|---|---|---|
| 2 | 4..20 | 2 4 8 12 17 23 29 37 45 54 64 75 87 100 114 129 144 (= C(n,2) − A006855, re-derived) |
| 3 | 5..23 | 3 7 11 15 22 29 37 45 54 63 76 88 101 114 129 144 160 176 197 (re-derives A400627/8 on this range: ex* = 28, 50, 55 at n = 14, 21, 22 as quoted in our literature notes; the other terms were not available offline to compare) |
| 4 | 6..20 | 4 9 15 21 28 37 46 56 67 80 93 107 121 **138 155** |
| 5 | 7..20 | 5 11 18 26 34 44 54 66 **78 91 105 120 135 153** |
| 6 | 8..20 | 6 13 21 30 40 50 **62 74 88 102 118 134 152** |
| 7 | 9..19 | 7 15 24 34 45 57 **69 83 98 113 130** (n ≤ 14: first computer confirmation of the band values) |
| 8 | 10..18 | 8 17 27 38 50 63 77 **91 107** (n ≤ 16 band; f(17,8) = 91 = (3k²−k)/2 − 1) |
| 9 | 11..17 | 9 19 30 42 55 69 84 (all in the band n ≤ 2k = 18; equal to the baseline) |

ex*(n,m) for the same ranges:
- m=6: 11 12 13 15 17 18 20 22 24 25 27 29 32 33 35
- m=7: 16 17 18 19 21 22 24 25 27 29 31 33 36 37
- m=8: 22 23 24 25 26 28 29 31 32 34 35 37 38
- m=9: 29 30 31 32 33 34 36 37 38 40 41
- m=10: 37 38 39 40 41 42 43 45 46;  m=11: 46 47 48 49 50 51 52
- m=5: 7 8 10 13 14 16 18 21 24 28 29 32 35 39 42 46 50 55 56;  m=4: 4 6 7 9 11 13 16 18 21 24 27 30 33 36 39 42 46

Observations (data only): f(2k+1,k) = (3k²−k)/2 − 1 holds for k = 7, 8 (69, 91), extending our literature notes'
k ≤ 6. Savings against the baseline sk + C(s,2) for k = 7: 0 up to n = 14, then 1, 1, 1, 2, 2 at n = 15..19.
Costs: every target run takes < 20 s; the largest finished runs are ~4 min (k=4, n=20; k=7, n=19).
Limits hit: k=8 at n=19 and k=9 at n=18 exceed the 30M-graphs-per-level memory cap (for large m the
low levels j < m are unconstrained), k=7 at n=20 and k=3 at n=24 did not finish in the time available.


## 3. Algorithm and search space

Run `exact n m E U_1 … U_{n−1}` decides: is there an F_m-free graph on n vertices with ≥ E edges, and what is
the maximum edge count among them. Input U_j must be a proved upper bound for ex*(j,m).

*Levels.* Level j holds F_m-free graphs on j vertices, one per isomorphism class (stored as a canonical
adjacency bit string in a hash set). Level 1 = {K_1}. Level j+1 is built from level j: for each parent P
and each d, add a new vertex v with neighbourhood N ⊆ V(P), |N| = d, subject to
- (R1) **min-degree rule**: v has minimum degree in P+v, i.e. every u with deg_P(u) = d−1 lies in N and
  no u has deg_P(u) < d−1 (so d ≤ δ(P)+1);
- (R2) **F-freeness**: P+v is F_m-free;
- (R3) **feasibility table**: feas(j+1, e(P)+d, d) holds, where feas is defined backwards by
  feas(n, e, δ) ⇔ e ≥ E and δ·n ≤ 2e;
  feas(j, e, δ) ⇔ e ≤ U_j and δ·j ≤ 2e and ∃ d ≤ min(δ+1, j): feas(j+1, e+d, d)   (j < n).
At the last step (level n−1 → n) all extensions satisfying R1–R3 are counted by edge number, the first of
each edge number is printed as WITNESS, and the maximum is reported; if there is none the log says NONE.

*Search space covered* = all F_m-free graphs on n vertices with ≥ E edges (Theorem below), i.e. the claim
"RESULT … max_edges = e*" means ex*(n,m) = e* provided E ≤ e* (E is itself certified: E = ex*(n−1,m)+1 is
attained by adding a pendant vertex to an extremal graph, and a witness is printed).

*R2 implementation.* For the parent P (j ≥ m−1 vertices) enumerate all (m−1)-subsets S' with δ(P[S']) ≥ 1
and let D(S') = {u ∈ S' : deg_{S'}(u) = 1}. The neighbourhood N is rejected iff for some S':
N ⊇ D(S') and |N ∩ S'| ≥ 2. This is stored as forbidden pairs (|D| ≤ 2: for D = ∅ every pair inside S',
for D = {u} every pair {u,w}, w ∈ S', for |D| = 2 the pair D) plus a list of forbidden sets D with |D| ≥ 3.

## 4. Soundness (why nothing is missed)

**Lemma 1 (R2 is exact).** Let P be F_m-free and v a new vertex with neighbourhood N. P+v contains an
m-set S with δ ≥ 2 iff there is an (m−1)-set S' ⊆ V(P) with δ(P[S']) ≥ 1, D(S') ⊆ N and |N ∩ S'| ≥ 2.
*Proof.* Such S must contain v (P is F_m-free); put S' = S − v. deg_S(v) = |N ∩ S'| ≥ 2, and for u ∈ S',
deg_S(u) = deg_{S'}(u) + [u ∈ N] ≥ 2 iff deg_{S'}(u) ≥ 2, or deg_{S'}(u) = 1 and u ∈ N. Conversely the same
computation shows S' + v has min degree ≥ 2. Sets S' with an isolated vertex can never work. ∎
(The three "pair" cases are this condition spelled out; when d ≤ 1 no S exists, and sets D with
|D| > d cannot be contained in N, so skipping them is exact. The condition is monotone in N, which
justifies cutting the subset enumeration as soon as a forbidden pair appears.)

**Lemma 2 (deletion chain).** Let G be F_m-free on n vertices with e(G) ≥ E. Put G_n = G and
G_{j−1} = G_j − v_j with v_j a vertex of minimum degree d_j = δ(G_j). Then for every j:
(i) G_j is F_m-free (subgraph), so e(G_j) ≤ ex*(j,m) ≤ U_j;
(ii) δ(G_j)·j ≤ 2e(G_j);
(iii) δ(G_{j−1}) ≥ d_j − 1, i.e. d_j ≤ δ(G_{j−1}) + 1 (deleting a vertex lowers degrees by at most 1), and
d_j ≤ j−1;
(iv) hence feas(j, e(G_j), δ(G_j)) holds for all j, by downward induction from j = n (take d = d_{j+1} as the
witness in the definition).
(v) G_j = G_{j−1} + v_j is an extension of G_{j−1} satisfying R1 (v_j has minimum degree in G_j), R2 and R3. ∎

**Lemma 3 (isomorph rejection loses nothing).** The stored key of a graph is the adjacency bit string of
the graph under *some* relabelling found by a refinement/individualisation search, so two graphs with the
same key are isomorphic; only isomorphic duplicates are discarded. (If the search failed to give the same
key to two isomorphic graphs we would only store duplicates; exhaustiveness does not depend on the key
being canonical. Twin and root-orbit pruning inside the search therefore cannot affect soundness.)
The set of extensions allowed by R1–R3 of a parent P is invariant under isomorphisms of P (all three rules
are label-free), so extending one representative per class produces, up to isomorphism, every extension of
every member of the class.

**Theorem.** Every F_m-free graph G on n vertices with ≥ E edges is, up to isomorphism, produced at the
last step. *Proof.* By induction on j the class of G_j (Lemma 2) is in level j: G_1 = K_1; if a graph
isomorphic to G_{j−1} is stored, then by Lemma 2(v) and Lemma 3 a graph isomorphic to G_j is generated and
(for j < n) stored. ∎

**Trust base.** (a) the C compiler and `exact.c` implementing §3 faithfully; (b) for each value, the chain
of earlier runs (each log prints the U_j it assumed; they are exactly the results of the previous logs, and
U_j = C(j,2) for j < m). Lower-bound side of ex* (existence) needs no trust in `exact.c`: `verify.py`
re-checks the saved graphs by brute force.

## 5. Validation of the solver

1. **Certificates.** `python3 verify.py certs/*.txt`: 105/105 OK. The verifier shares no code with the solver
   and checks both the complement form and the original definition (every (k+2)-set of G has max degree ≥ k).
2. **Generator vs labelled brute force** (`crosscheck.sh`, logs `logs/crosscheck_n7.txt`, `logs/crosscheck_n8.txt`).
   `brute.c` enumerates all 2^C(n,2) labelled graphs, tests F_m-freeness naively, and counts per edge number;
   the solver in full mode (E = 0, U_j = C(j,2): R3 vacuous) lists unlabelled graphs, whose orbit sizes
   n!/|Aut| (|Aut| by trying all n! permutations) are summed per edge number. The two tables agree exactly for
   (n,m) = (7,3),(7,4),(7,5),(7,6),(7,7),(8,5),(8,6),(8,8) and all smaller n tried — e.g. (8,8): 98 929 588
   labelled graphs in 4 887 classes; (8,6): 11 523 125 in 860. This checks R1, R2 and the isomorph rejection
   (both no misses and no duplicates).
3. **Known counts.** Full mode reproduces the number of graphs on 2..8 vertices (2, 4, 11, 34, 156, 1044, 12346)
   when F is vacuous, and for m = 4 the numbers of C_4-free graphs 8, 18, 44, 117, 351, 1230, 5069 (n = 4..10),
   which I recall as OEIS A006786 (from memory, not re-checked online).
4. **Pruned vs unpruned.** Full mode (no feasibility table, no cutoffs) gives the same ex* as the chains for
   m=6 up to n=13, m=5 and m=7 up to n=12, m=8 up to n=11, m=4 to n=10, m=9 to n=9 (`logs/fullmode_n10.txt`,
   `logs/fullmode_n13.txt`).
5. **Known tables.** The chains reproduce all of Shmalo's table (k=4, n ≤ 18; k=5, n ≤ 14; k=6, n ≤ 13),
   ex(n,C_4) for n ≤ 20 (A006855: 4 6 7 9 11 13 16 18 21 24 27 30 33 36 39 42 46 for n = 4..20) and the three
   A400628 values quoted in our literature notes.
6. **Relaxed cutoffs** (`relaxed.sh`, `logs/relaxed_*.log`): the four targets rerun with every cutoff weakened to
   U_j + 1 (j ≥ m) and E = value + 1 again give NONE (0.0 s, 0.0 s, 0.2 s, 4.0 s).

Not done: no second independent exhaustive solver for n ≥ 14 (the upper bounds on ex* at the target sizes rest
on `exact.c` plus checks 2–6); no Lean; no literature/novelty check (no web here).

## 6. Reproduce
```
cd exact && cc -O2 -o exact exact.c && cc -O2 -DKW=8 -o exact8 exact.c && cc -O2 -o brute brute.c
python3 chain.py 8 14      # f(14,6); similarly 7 15, 9 15, 6 19  (seconds each)
python3 verify.py certs/H_*.txt
bash crosscheck.sh ../scratch 7 5 7 6 7 7 8 5 8 6
```
