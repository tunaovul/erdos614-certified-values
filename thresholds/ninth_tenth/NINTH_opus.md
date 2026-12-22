# Erdős #614: the ninth threshold for large k

Notation as in PROMPT.md / REPORT8: m = k+2, q = N = n-k-1, B = C(k+1,2) = C(m-1,2). In
complement form, a graph H on k+1+N vertices with no core (vertex set inducing minimum degree
>= 2) of order m has saving e(H) - B - N, and Q_j(k) is the first N with saving >= j.
T_j(k) = least total length of an integer metric of cycle rank j with all cycles >= k;
H_j(k) = T_j(k) - (j-1) = least order of a graph of girth >= k and cycle rank j;
sigma_j = least total length of a rank-j metric graph all of whose cycles have length >= 1.

## Results (strongest first)

**Theorem 1.** For every k >= 738,

    Q_9(k) = 4k - 8.

Moreover (b) the saving at q = 4k - 8 is exactly 9, i.e. Q_10(k) > Q_9(k) (PROVED, Section 3,
last paragraph).

So the ninth correction vanishes identically: Q_9 = H_9 = sigma_9 k + 1 - 9, sigma_9 = 4, on
every residue class (a_9 = c_9 = 0 in REPORT8 §3).
Status: PROVED, relative to sigma_9 >= 4, which is QUOTED (Kennard–Wiemeler–Wilking, JEMS 2025,
arXiv:2212.08152, Thm 2.1: a graph with first Betti number 9 has a cycle carrying at most 1/4
of the total weight) and also COMPUTED here (Section 1, Round 5). The upper bound uses the
constructions of Section 2 (COMPUTED and PROVED), the lower bound the argument of Section 3
(a refinement of REPORT8 §3.2–3.3, all steps re-derived; the numerical conditions are checked in
exact integer arithmetic by `scan5.py` (740 <= m <= 835) and `scan4.py` (836 <= m <= 10^4),
and by hand beyond).

**Theorem 2 (integer girth problem).** H_9(k) = 4k - 8 for every k >= 24 and for
k in {8, 12, 16, 18, 20, 21, 22}; equivalently T_9(k) = 4k there. (PROVED/COMPUTED: explicit
metrics checked by `verify9.py` and `verify_small.py`; lower bound H_9 >= 4k - 8 from
sigma_9 >= 4.) For all k >= 40 and for k in {8,12,16,18,20,21,22,24,26,28,30,32,33,34,36,37,38}
the extremal graph can be chosen with no cycle of length k+2; for k in {25,27,29,31,35,39} the
metrics found all have a (k+2)-cycle. Unknown here: k = 23 and the remaining k < 21.

**Corollary 3.** Q_9(k) <= 4k - 8 for every k >= 40 and for
k in {8,12,16,18,20,21,22,24,26,28,30,32,33,34,36,37,38} (bridge construction, valid for
k >= 7). PROVED.

**Theorem 4 (extremal metric graphs of rank 9).** COMPUTED (exact rational certificates). Every
metric graph of rank 9 with all cycles >= 1 and total length 4 lives on one of exactly 24 simple
bridgeless cubic kernels on 16 vertices (23 triangle-free, 1 with a triangle), possibly with zero
edges. The 23 triangle-free ones are exactly the cubic resolutions of K_{4,4}: each has a perfect
matching whose contraction is K_{4,4} and the metric "0 on the matching, 1/4 elsewhere" is
optimal (`k44check.py`); conversely every resolution carries that metric, so has sigma = 4 and
is in the list. Optimal faces:
- 18 kernels: the face is the K_{4,4} point alone (integer total 4k only for 4 | k);
- 5 kernels (among them kernel 22 = Möbius–Kantor GP(8,3) with optimum uniform 1/6;
  isomorphism checked with `gen dd` on `mk_line.txt`):
  faces of dimension 4, 1, 3, 3, 2; total 4k only for k even;
- kernel 21 (below): face of dimension 11, every residue of k occurs (this realises Theorem 2);
- the triangle kernel: a single optimal metric, with an equilateral triangle of side 1/3 whose
  corners carry the three zero edges, and all other 18 edges 1/6; total 4k only for 6 | k.
Other optimal metrics met on the way, all lying on these kernels: K_{4,4} uniform; Heawood with
all lengths 1/6 plus a chord of length 1/2 between two vertices at distance 3 (exact LP value 4,
`lp1.py`); Möbius–Kantor uniform.
Kernel 21, vertices 0..15, in the edge order used everywhere:
`0-1 0-13 0-14 1-2 1-6 2-3 2-8 3-4 3-14 4-5 4-12 5-6 5-10 6-7 7-8 7-11 8-9 9-10 9-13 10-15
 11-12 11-15 12-13 14-15`.

## 1. Classification (COMPUTED) — programs in `work/`

1. `gen.c` lists connected cubic graphs by 2-factor + perfect matching (complete for n <= 14,
   since every connected cubic graph on <= 14 vertices has a perfect matching; at n = 16 it
   misses only graphs without a perfect matching, which have bridges), with isomorphism
   rejection by cycle-count invariants and an exact backtracking isomorphism test. The 792
   triangle-free cubic graphs on 16 vertices are also produced independently by inserting an
   edge between two disjoint edges of each 14-vertex cubic graph. Counts: 1,2,5,19,85,509
   (n = 4..14), 22,110,792 triangle-free (n = 12,14,16), 3267 with a triangle (n = 16);
   3267 + 792 = 4059 = 4060 - 1 (the unique cubic graph on 16 vertices with no perfect
   matching). All agree with the known counts.
2. Reduction (PROVED). Take an optimal rank-9 metric and contract its zero edges. A loop would
   leave rank 8 with total <= 3 < sigma_8; a 2-cycle: delete its longer edge (>= 1/2): rank 8,
   total <= 7/2, so a rank-8 optimum, whose edges all have length <= 1/6 (delete a longest edge:
   7/2 - x >= sigma_7 = 10/3), contradicting that the other edge (>= 1/2) is part of an edge;
   a cut vertex: total >= sigma_i + sigma_{9-i} > 4. So the contraction is simple and
   2-connected and any cubic expansion is a simple bridgeless cubic graph on 16 vertices. The
   same reduction gives sigma_r >= min(simple cubic minimum, sigma_{r-1} + 1/2,
   min_i sigma_i + sigma_{r-i}) at every rank r.
3. `lpc.c`: float LP max fractional cycle packing (= sigma(G) by LP duality) with an exact
   integer certificate y_int = floor(10^6 y), accepted iff 12 * sum(y_int) > 48 * max load.
   Of 792 + 3267 graphs, 4035 are certified sigma(G) > 4 (smallest 73/18 triangle-free, 25/6
   with a triangle). The remaining 24 have sigma(G) = 4 exactly (`exact23.py`: exact rational
   simplex, primal and dual both verified). Lower ranks: the simple cubic minima on 4..14
   vertices are 2, 9/4, 8/3, 3, 10/3, 7/2 (exact), so with item 2 and sigma_1 = 1,
   sigma_2 = 3/2 (theta) the chain sigma_1..sigma_9 = 1,3/2,2,9/4,8/3,3,10/3,7/2,4 is recomputed
   independently of KWW.
4. Faces: `face.c` finds, for each cycle and each edge slack, an optimal dual basis in which it is
   positive; `face.py` re-solves every basis exactly (885 bases, all exact optima). By
   Goldman–Tucker this yields all implicit equalities of each primal optimal face; the integer
   lattice of those equalities decides the residues of k (table in Theorem 4).

## 2. Constructions (PROVED + COMPUTED)

2.1 Increment d8 = 8 * (K_{4,4} point of kernel 21) = `2 0 2 2 0 0 2 2 2 2 0 2 0 2 2 0 0 2 2 2 2
2 2 0`: total 32; every cycle of kernel 21 has d8-length in {8,12,16,20,24} (its image in K_{4,4}
is a closed trail of even length >= 4, each edge counting 2).

2.2 Bases: total 4k0, every cycle >= k0, no cycle of length exactly k0 + 2.

| k0 | k0 mod 8 | lengths on kernel 21 (edge order above) |
|---:|---:|---|
| 32 | 0 | 2 6 6 14 4 4 2 4 6 6 6 4 6 6 6 4 6 4 6 6 6 6 4 4 |
| 49 | 1 | 5 7 11 17 6 6 5 6 10 9 9 6 9 10 11 6 7 7 9 9 9 9 7 6 |
| 58 | 2 | 7 7 12 19 7 7 8 7 13 10 9 8 9 12 12 7 7 10 10 12 12 10 10 7 |
| 43 | 3 | 5 5 10 15 5 4 5 6 9 8 7 6 7 9 9 6 6 7 8 7 7 8 7 6 |
| 20 | 4 | 2 2 4 8 2 2 2 2 4 4 4 2 4 4 4 2 2 4 4 4 4 4 4 2 |
| 37 | 5 | 4 5 8 13 4 4 4 5 8 7 6 5 6 8 8 3 5 6 7 8 8 7 6 3 |
| 30 | 6 | 3 3 6 9 3 3 6 3 9 6 3 6 3 6 6 3 3 6 6 6 6 6 6 3 |
| 47 | 7 | 5 7 10 17 5 5 5 7 10 8 8 6 8 10 10 7 6 8 8 8 8 8 8 6 |

2.3 For k = k0 + 8j put x = x^(k0) + j d8. For every cycle C,
x(C) - k = (x^(k0)(C) - k0) + j (d8(C) - 8) is a nonnegative integer other than 2 plus a
multiple of 4j, hence >= 0 and != 2. Total 4k, so the subdivided graph B_k (zero edges
contracted) has order 4k - 8, rank 9, girth exactly k, and no cycle of length k+2. The bases
were found by `base21.py` (lattice + local search); `verify9.py` re-checks everything with
independent code: cycles of kernel 21 via its cycle space (399 cycles), the bases, d8, and twelve
explicit graphs B_k (order, rank, BFS girth). Output: ALL CHECKS PASSED.

2.4 Small k. `verify_small.py` checks further certificates (same independent cycle-space code):
Möbius–Kantor (kernel 22 of `opt23.txt`) at k = 8,16,18,20,22,26,34,38,42,50, kernel 21 at
k = 21,33,41,50 (no (k+2)-cycle) and at k = 25,27,29,31,35,39 (with a (k+2)-cycle); K_{4,4}
with all lengths k/4 for 4 | k (cycle lengths k, 3k/2, 2k, so no (k+2)-cycle for k >= 8). With
2.3 this gives the lists in Theorem 2 and Corollary 3.

2.5 Bridge lemma (PROVED, k >= 7). K_{k+1} + B_k + one bridge has no core of order k+2. A core
meeting both sides contains >= 3 clique vertices (a clique vertex other than the bridge end needs
two clique neighbours in the core) and a cycle of B_k (>= k vertices). A core inside B_k of order
k+2 is connected (two components need >= 2k vertices); it is an induced (k+2)-cycle, which does
not exist, or contains a theta or dumbbell of girth >= k, which has >= ceil(3k/2) - 1 >= k+3
vertices. The graph has n = k+1+(4k-8) vertices and B + (4k-8) + 9 edges: saving >= 9 at
N = 4k-8. This gives Corollary 3.

## 3. Lower bound Q_9(k) >= 4k - 8 for k >= 738 (PROVED relative to sigma_9 >= 4)

Fix k >= 738 (so k >= 40), m = k+2, N = Q_9(k). By Corollary 3, N <= 4k-8 = 4m-16, so
n = m-1+N <= 5m-17. Take H on n vertices with exactly E = B+N+9 edges and no m-core.

(a) Deletion. Let W' be a uniform (m-1)-subset of a (v-1)-set and D a fixed b-subset; put
P(v,b) = P(|W' ∩ D| <= 1) = [C(v-1-b,m-1) + b C(v-1-b,m-2)] / C(v-1,m-1)
       <= (b+1) ((v-m)/(v-1))^(b-1).
For m <= v <= 5m-17 let b(v) >= 2 be any integer with m P(v,b(v)) < 1 (b(m) = 2). While the
order v is >= m, H has a vertex of degree < b(v): otherwise, for a uniform m-subset W, conditioning
on w in W and fixing b(v) neighbours of w, P(some w in W has <= 1 neighbour in W)
<= m P(v,b(v)) < 1, and some W would be an m-core. Deleting such vertices from order n down to
m-1 removes N vertices and at most sum_{v=m}^{n} (b(v)-1) edges. Put
p_max = sum_{v=m}^{5m-17} (b(v)-2) (all terms >= 0, n <= 5m-17). `scan5.py` takes b(v) from
the exact P(v,b), `scan4.py` from the upper bound (b+1)((v-m)/(v-1))^(b-1); both search b
upwards from b(v-1). (For m >= 10^4 one may take the single value b = ceil(10 ln m) at every v,
since (v-m)/(v-1) <= 4/5; then p_max <= 4m(b-2).)

(b) The core S. Let S be a core of order < m of maximum excess e(S)-|S|, ties broken by larger
order; t = |S|, s = e(S), d = m - t >= 1. Peeling the remaining (m-1)-vertex graph to its 2-core
gives s - t >= B - (m-1) + 9 + N - sum(b(v)-1), i.e. B - s <= (d-1) + p_max - 9. Since
B - s >= B - C(t) = (d-1)(m-2+t)/2, every possible d satisfies (d-1)(2m-4-d) < 2 p_max; let
d_max be the largest d <= m/2 with this property (the check also shows that no d > m/2 has it),
so d <= d_max; and the number p of missing pairs in S satisfies p <= p_max - 9 < p_max.
S is closed: an outside vertex with two neighbours in S would give a core of order t+1 <= m with
larger excess or an m-core. So G = H/S (S contracted to a root z) is simple, with |G| = N + d and
rank(G) >= e(G) - |G| + 1 = B - s + 10 - d.

(c) Shrinking. Let X ⊆ S be a set containing given marks a, b (at most two), where every vertex
has >= 2 neighbours in X except that a mark needs only 1 (0 if a = b). Call a vertex critical if
its degree in X equals its requirement; a critical vertex misses >= |X|-3 pairs, so there are
<= 2p/(|X|-3) of them, each with <= 2 neighbours in X. If (|X|-2)(|X|-3) > 4p some unmarked
vertex has no critical neighbour and can be removed. With i0 = min{i : (i-2)(i-3) > 4 p_max} we
can therefore shrink S, keeping the requirements, to any size >= i0 - 1.
Now let C be a cycle of G with l outside vertices. If C avoids z, its vertex set U is a core; if C
passes through z, its outside part is a path whose two ends have neighbours (marks) in S. In
both cases S ∪ U is a core with excess >= s - t, of order t + l; l < d contradicts the choice of
S, l = d gives an m-core, and d < l <= m+1-i0 gives an m-core after shrinking S to m-l vertices
(keeping the marks). Hence every cycle of G has length >= g1 := m + 2 - i0.

(d) Rank, first pass. A graph of girth >= g and cycle rank >= r has at least sigma_r g - r + 1
vertices (pass to a rank-r subgraph by deleting non-bridge edges, take its 2-core, use
T_r(g) >= sigma_r g and superadditivity sigma_a + sigma_b >= sigma_{a+b}). Deleting a longest
edge of an optimal rank-r metric gives sigma_{r-1} <= (1 - 1/(3r-3)) sigma_r, whence
sigma_r >= (64 r / 9)^(1/3) for r >= 9 (induction, using ((3r-3)/(3r-4))^3 >= r/(r-1) and
sigma_9 = 4). Let r0 be least >= 10 with (64 r0/9)^(1/3) g1 - r0 + 1 > 4m - 16 + d_max. Then
rank(G) <= r0 - 1.

(e) d = 1. The function f(d) = (d-1)(2m-2-d)/2 + 10 - d increases for d < m-2 and f(2) = m+6;
if d >= 2 then rank(G) >= f(d) >= m + 6 >= r0, impossible when r0 <= m+6. So d = 1, t = m-1 and
B - s <= r0 - 10: at most 2(r0-10) vertices of S are not universal in S, and we require
m - 1 - 2(r0-10) >= 4.

(f) Girth k. A cycle of G avoiding z with l <= m-3 outside vertices: add m-l >= 3 vertices of S
including two universal ones (a core); an m-core. A cycle through z with l <= m-3: add m-l >= 3
vertices of S containing both marks and two universal vertices other than the marks (or, for
m-l = 3, the two marks and one universal vertex, or the double mark and two universal ones);
an m-core. So cycles off z have length >= k, cycles through z length >= k+1.

(g) Rank exactly 9. If rank(G) >= 10 then N + 1 >= sigma_10 k - 9 >= (54/13) k - 9 > 4k - 7, so
N > 4k-8, impossible. Hence B - s <= 0, S = K_{k+1}, G is connected of rank 9 with N + 9 edges.
Contracting a root edge that lies on a cycle (or deleting the root and its pendant tree if no
cycle passes through z) leaves a rank-9 graph of girth >= k with at most N + 8 edges, so
T_9(k) <= N + 8, i.e. N >= T_9(k) - 8 >= 4k - 8.

(h) The jump. Run (a)-(f) with E = B + N + 10 edges at N = 4k-8 (all bounds only improve:
B - s <= (d-1) + p_max - 10, rank(G) >= B - s + 11 - d, f(d) grows by 1). Then (g) gives
rank(G) >= 10 outright, so N + 1 >= (54/13)k - 9 > 4k - 7, a contradiction. Hence no graph on
k+1+(4k-8) vertices with saving 10 exists: the saving at Q_9 is exactly 9.

Numerical conditions: g1 = m+2-i0 > 0 with i0 = min{i : (i-2)(i-3) > 4 p_max}; d_max as in
(b) with no admissible d > m/2; B - (m-1) + 9 - p_max > 0; r0 as in (d) with r0 <= m+6 and
m - 1 - 2(r0-10) >= 4. `scan5.py 600 835` (exact hypergeometric thresholds) finds them all
satisfied for 740 <= m <= 835 and failing at m = 739 (m = 740: p_max = 60770, i0 = 496,
g1 = 246, d_max = 88, r0 = 373); `scan4.py 600 10000` (bounded thresholds) finds them satisfied
for 836 <= m <= 10^4 (m = 836: p_max = 80794, i0 = 571, g1 = 267, d_max = 104, r0 = 423). An earlier, cruder version with one
threshold b for all v (`cutoff.py`) gives the same for 1486 <= m <= 10^4. For m >= 10^4 take
b = ceil(10 ln m) at every v: m(b+1)(4/5)^(b-1) <= 1.25(10 ln m + 2) m^(-1.23) < 0.002;
p_max <= 4m(b-2); i0 <= 4 sqrt(m(b-2)) + 4, so g1/m >= 1 - 4 sqrt(10 ln m / m) - 2/m >= 0.615;
d_max <= 1 + 5.4(b-2) <= 1 + 54 ln m (and (d-1)(2m-4-d) >= 0.74 m^2 > 80 m ln m for d > m/2);
r* = ceil((9/64)(5/0.615)^3) = 76 gives (64r*/9)^(1/3) g1 >= 5m > 4m - 16 + d_max + r* - 1, so
r0 <= 76, and the remaining conditions are immediate. `tailcheck.py` confirms this numerically
for 10^4 <= m <= 10^5 (step 7) and m = 10^6..10^9 (max r0 = 40). This proves Theorem 1.

Compared with REPORT8 §3.2 (cutoff 2^20 * 11^3 for j = 9): the explicit upper bound gives
n <= 5m; the deletion threshold depends on the current order; the shrink step is pushed to size ~4 sqrt(m b) instead of m/2; the rank is bounded
directly by the girth bound (no (4A)^3 step); d = 1 follows from f(d) >= m+6. Minor point in
REPORT8: the deletion probability bound should read m(b+1)(...)^(b-1), not m b (...)^(b-1);
this changes nothing there.

## 4. Not done / weak points

- 40 <= k <= 737: only Q_9 <= 4k - 8 is proved. The lower bound there would need finite
  verifiers of the REPORT5 kind; the method of Section 3 fails below m = 740 (girth bound g1
  too weak).
- k < 738: Q_9(k) is open (only the upper bound of Corollary 3). H_9(23) and H_9(k) for the
  small k not listed in Theorem 2 are not determined (heuristic searches failed; no exclusion).
- sigma_9 >= 4 rests on KWW (quoted) and on my own enumeration (Round 5), which relies on the
  correctness of `gen.c` (validated by the known counts) and of the reduction in Section 1.2.
- Second target (saving exactly 8 at Q_8 for 17 <= k <= 23): not settled. Only the part "no
  K_{k+1} plus rank-9 attachment fits at Q_8" follows (H_9(k) >= 4k-8 > Q_8(k) there); the
  remaining structures need REPORT5-type exclusion programs, which are not in this folder.
- No human or independent referee has checked any of this.

## 5. Reproduction (all in `work/`, one process at a time, each < 1 min unless noted)

    cc -O2 -o gen gen.c; cc -O2 -o lpc lpc.c -lm; cc -O2 -o face face.c -lm; cc -O2 -o prim prim.c -lm
    for n in 4 6 8 10 12 14; do ./gen 2f $n > cubic$n.txt; done      # counts 1,2,5,19,85,509
    ./gen ins cubic14.txt > tf16.txt                                   # 792 triangle-free
    for p in 0 .. 20; do ./gen 2f 16 $p 1 > tri16_p$p.txt; done        # ~30 s each
    cat tri16_p*.txt > tri16_all_raw.txt; ./gen dd tri16_all_raw.txt > tri16.txt   # 3267
    ./lpc 4 < tf16.txt; ./lpc 4 < tri16.txt                            # certificates sigma > 4
    python3 -I exact23.py opt23.txt 0 23                               # exact LPs (~4 min total)
    ./face < opt23.txt > opt23_face.txt; python3 -I face.py opt23_face.txt 12
    python3 -I verify9.py; python3 -I verify_small.py; python3 -I k44check.py
    python3 -I scan5.py 600 835; python3 -I scan4.py 600 10000 (~4 min); python3 -I tailcheck.py
