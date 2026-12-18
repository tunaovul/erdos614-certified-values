> Report of a separate AI referee session on REPORT3.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report D on `REPORT3.md` (Erdős #614): Errata, sections 1-4

Reviewer: independent session (Claude Fable 5.2), did not write the proof. Date 2026-12-18.
Scope: the Errata block, section 1 (dependencies), section 2 (attainment at H_5 and H_6, the k = 6 witnesses and
the three weaker rows of section 8.2), section 3 (rank bounds for rank 5, 6, 7 and the designated-vertex
variants), section 4 (common exclusion argument 4.1-4.3). Sections 5-7 and the verifier `verify3.py` were not
refereed here. REPORT2 was taken as given; every place where sections 2-4 call it was checked for misuse.
Scratch code: `thresholds/referees/report3_D/` (all written for this review; `kernels3.py` was not run or reused).

**Verdict: ACCEPT for the scope above. No FATAL and no FIXABLE issue found. Nine COSMETIC points.**
The constructions, the rank bounds and every parametrised inequality of section 4 were reproduced by
independent computation with zero failures. The results stay conditional on REPORT2's inputs (band theorem
(3), Theorems 1-2, the tables) and on sections 5-7 of REPORT3, which are outside this review.

## Issues

No FATAL issues. No FIXABLE issues.

COSMETIC

1. Section 2.2, exception table. The row k = 9 (1,2,2,2,2) is identical to the default floor((k+i)/5); it is
   not an exception. The rows 12, 16, 18, 22 are real exceptions (the default has a (k+2)-cycle in each; checked).
   Fix: drop the k = 9 row.
2. Section 2, identification paragraph. "Identify an internal vertex z of the indicated path" should say "any
   internal vertex" (true, and brute force confirms all choices work) and should state the quotient argument
   once in full: a core with a clique vertex other than z has at least 3 clique vertices if z is not in it and
   at least 2 besides z otherwise; the subdivision part together with z contains a cycle, so it has at least k
   vertices other than z; total at least k+3 in both cases. The text is correct but compressed.
3. Section 3, table. H_6(g) = 3g-5 is a valid lower bound but not attained at g = 7 (true minimum order of a
   rank-6 graph of girth 7 is 17, not 16). Likewise the rank-7 bound ceil(54g/17)-6 is far from sharp (true real
   ratio is 10/3, not 54/17). Harmless: only lower bounds are used.
4. Section 3, "Simple triangle-free cubic kernels". The text does not say that the enumerated graphs are
   connected. True for free (a triangle-free cubic graph has at least 6 vertices, so 8 = 6+2 and 10 = 6+4
   cannot split), but one sentence is needed since the generator has no connectivity test.
5. Section 3, designated vertex. The step "shorten one incident unit edge to zero" needs the remark that all
   integer bounds of the section were proved for nonnegative (not just positive) integer lengths. They were
   (the Wagner rounding and the ceil(11g/4) step never use positivity), but it is the point on which the
   increment rests.
6. Section 4.1, property 2. The stated girth "at least d+1" of H/S is true but the argument gives more: cycles
   through the contracted vertex have length at least d+2. Property 3: "Here u >= m" needs the line
   N >= H_3 = 2k-2 >= k+2.
7. Section 4.2. "at least i degree-two vertices" uses i = floor((t-1)/2) = ceil((t-2)/2) and, when the two
   marks coincide, t-1 >= t-2 candidates; say so. "Must fail to leave a core" is the correct (weaker) form of
   what is needed; fine.
8. Section 4.3, d = 1. The comparison "rank-(j+1) bound > H_j + 1" has margin exactly 1 at j = 4, k = 7
   (H_5(7) = 16 against 15). This is the single tight spot of section 4 and deserves to be displayed. The
   margins at the other cutoffs are 4 (j = 5, k = 21) and 3 (j = 6, k = 28). For d = 2 the exact count is
   edges <= H_j + j - 3 + 2(N - H_j + 3) against N + k + lambda; the text's "at most six edges" is the N = H_j case.
9. Erratum A2 says "order t <= m-3 ... include the dense d = 3 branch", while referee A wrote "t <= m-4
   (case d >= 4)". The erratum's version is the complete case split (a dense maximum-order core with d = 3 is
   a separate branch in REPORT2 section 3.2); no contradiction, but the wording differs from the point it answers.

## Errata block against the three REPORT2 reviews

All 22 items (A1-A6, B1-B8, C1-C8) answer the numbered point they cite and none changes a result.
Re-derived by hand where they carry content:
- A6: section 2.4 needs t >= 5, i.e. m >= 6 for d = 1 and m >= 7 for d = 2. Correct.
- B5: for two fixed rows the three 2x2 sums total twice the six entries, hence even; three sums each >= 7 give
  >= 22; three row pairs give 4W >= 66, W >= 17, v = W-3 >= 14. Correct.
- C2: i = m-j in [3,h], and 2r-4 >= R-1 >= t kills the indicator in (3). Correct.
- C3: 4W - 9k = 2 at k = 4a+2, W = 9a+5; row and column parity (k even) forces a single cell with excess 2,
  i.e. a (k+2)-cycle. Correct.
- C5: ceil(5k/2)-3 = H_4+1 = 15 at k = 7. Correct. C7: ceil(0.2*496) = 100. Correct.
- C6, C8, A1-A5, B1-B4, B6-B8, C1, C4: match the referee points; nothing to add.

## Section 1

(14) is consistent at both ends: at N = H_{j-1} it gives saving j-1, which is the previous stage, and
H_{j-1} < H_j in all three ranges (checked for k up to 5000). f(21,7) = 169 - 3 = 166 agrees with X(21,9) = 44.
The dependency list (band formula (3), Theorems 1-2, cells through order 20, REPORT2 sections 2, 4, 5.1,
7.1-7.2, X(20,9) = 43 from REPORT2 section 8) covers everything sections 2-4 use: section 2.3 (planar face
count, Moore bound), section 2.4 (growth lemma and its Consequence, which only needs "closed", not
"maximum order"), and (5)/(11) for ranks 2-4. No use of Henriksson's theorem.

## Section 2: brute-force results (`cons.py`, `prog.py`, `dumpall.py`, `brute.c`)

Kernels and lengths were typed from the report text. Own cycle enumeration: 29 cycles (Wagner), 57 (Petersen),
42 (K_{3,4}).

1. Subdivision level, k = 7..150, rank 5 (Wagner) and rank 6 (Petersen). For every k: v = H_j (bridge) or
   H_j + 1 (identification), girth >= k, no cycle of length k+2, every cycle through the identification path
   >= k+1, and the set of orders of all cores of the subdivision (all 2^12 or 2^15 unions of whole paths,
   induced, minimum degree 2, disconnected unions included) avoids k+2 and has minimum k. Saving = j in every
   case. Rank 5: all k in 7..150 pass. Rank 6: passes exactly for k = 9, 11, 12, 13 and all k in 15..150, as
   claimed; the default lengths fail at 7, 8, 10, 14 (girth or a (k+2)-cycle), as the report implies.
2. Progression argument. For each continuing row and each cycle I recomputed h and Delta: h >= 0, h != 2,
   Delta >= 0, (Delta = 0 or h + Delta > 2), h >= 1 on the identification path. All hold for the six Wagner
   rows and for Petersen bases 23..27, so the constructions hold for all k, not just to 150. H_5 increases by 16
   per 6. Continuing the k = 8 row to 14 gives a 16-cycle, as stated.
3. Other rows: K_{3,4} with all lengths 2 at k = 8 (bridge, v = 19 = H_6(8)) and at k = 7 (identification,
   bound 18); Petersen at k = 10 (bound 27, bridge) and k = 14 (bound 38, identification on edge 4). All pass
   the same tests.
4. Exhaustive check on the whole graph (clique included), all vertex subsets of size k+2, no structural
   shortcut (C, Gosper enumeration):
   - k = 7 Wagner, all 16 bridge endpoints: 24 vertices, 49 edges, 1,307,504 subsets each, 0 cores.
   - k = 8 Wagner, all 4 choices of z on chord 11: 27 vertices, 59 edges, 0 cores.
   - k = 9 Wagner, bridge at 4 different vertices: 31 vertices, 71 edges, 84,672,315 subsets each, 0 cores.
   - k = 10 Wagner, both choices of z: 34 vertices, 83 edges, 548,354,040 subsets each, 0 cores.
   - k = 11 Wagner, bridge at vertex 0: 38 vertices, 97 edges, 5,414,950,296 subsets, 0 cores.
   - k = 8 K_{3,4}, bridge at 3 vertices (both sides and an internal vertex): 28 vertices, 61 edges, 0 cores.
   - k = 7 K_{3,4}, z on two different paths: 26 vertices, 52 edges, 0 cores (saving 6 at N = 18).
   - k = 9 Petersen, bridge at 4 vertices: 32 vertices, 73 edges, 129,024,480 subsets each, 0 cores.
   - k = 10 Petersen (bound 27): 38 vertices, 88 edges, 2,707,475,148 subsets, 0 cores.
   - k = 6 witnesses: 21 vertices, 40 edges, 203,490 subsets, 0 cores (saving 5 at N = 14); 23 vertices,
     43 edges, 490,314 subsets, 0 cores (saving 6 at N = 16). Vertex, edge and subset counts equal the report's.
   - Control: the k = 7 graph has 16, 5 and 462 cores of orders 7, 8, 10, so the test is not vacuous.
   In every case the edge count equals C(k+1) + N + j.
5. Mixed-core argument, by hand: bridge case and identification case both reduce to "a set in which all
   vertices but one have degree >= 2 contains a cycle", plus girth >= k and (identification) cycles through
   z >= k+1. Correct; the exhaustive runs above confirm it without using it.

## Section 3: rank bounds (`cubgen.py`, `rank.py`, `rank7.py`)

Method. Every connected kernel of minimum degree >= 3 is a contraction of a connected cubic multigraph
along zero-length edges, and the cycle conditions correspond exactly. So the minimum total length over all
kernels with positive integer lengths equals the minimum over cubic multigraphs with nonnegative integer
lengths. I generated all connected cubic multigraphs with loops and parallel edges: 2, 5, 17, 71, 388, 2592
on 2, 4, ..., 12 vertices (the known counts), enumerated all cycles including loops and digons, and solved the
integer programme "minimise W subject to every cycle >= g" (HiGHS via scipy) for every graph.

| rank | graphs | least real W/g | integer minimum order, g = 7..30 | designated-vertex minimum |
|---:|---:|---:|---|---|
| 4 | 17 | 2.25 | = H_4(g) (g = 7..19 run) | (referee C) |
| 5 | 71 | 8/3, next 11/4 | = H_5(g) for every g | = H_5(g)+1 for every g |
| 6 | 388 | 3 | = H_6(g) for g = 8..30; 17 > 16 at g = 7 | = H_6(g)+1 for g = 8..30; > 17 at g = 7 |
| 7 | 2592 | 10/3 | >= ceil(54g/17)-6 with room, every g | not claimed |

Designated variant: for each kernel edge e, all cycles through e >= g+1 and length(e) >= 1; this relaxes both
"internal vertex on e" and "branch vertex at an end of e", so it is a valid lower bound, and it came out
equal to the claim. No violation in any case. Disconnected combinations (all partitions of j into at least two
parts, with component bounds g, A_2, A_3, H_4, H_5, H_6): the sum exceeds H_j by at least 5, 5, 7 for j = 4, 5, 6
over g = 7..399, so they also cover the designated increment.

Hand check of the written proof (needed for g > 30):
- Reduction: deletions, pruning, identification across components and bridge contraction never increase
  the order and keep cycle lengths; v = W - j + 1 for the connected result. Correct.
- Short cycles: loop (>= g), digon (longer side >= g/2), triangle with a side >= g/2: delete, rank drops,
  connectivity kept. Triangle with all sides < g/2: star replacement with arms (a+b-c)/2 etc.; arms are
  positive, terminal distances are preserved, a cycle through the centre uses two arms and lifts through one
  side, saving (a+b+c)/2 >= g/2. Gives 11g/4 at rank 5 and 19g/6 >= 3g at rank 6. ceil(11g/4) >= H_5(g)+4
  checked for g = 7..2000 (equality at g = 7, 8, 9, 13).
- Wagner: R = A+2B-4g, D = 4A+2B-8g, 2R+D = 6W-16g verified. g = 6a+3: equality forces A = B = 4g/3,
  y_i = g/3, x_i = x_{i+4}, 2x_i = 2a+1, impossible. g = 6a+1, W = 16a+3: 2R+D = 2; R = 1 forces A even
  against A = 2W-4g-R odd; R = 0 gives A = 8a+2, y_i >= 2a, B = 8a+1, one chord 2a+1; two consecutive
  ordinary chords force x_i = x_{i+4} and a tight square 2x_i = 2a+1, impossible. All steps correct and
  none uses positivity of the lengths.
- Rank 6: six cycles with edge capacity two give 2W >= 6g. Confirmed by the LP (ratio 3 over all 388 graphs).
- Designated vertex: either a vertex was lost in the reduction (already paid) or one incident unit edge can be
  shortened to 0, after which all cycles are still >= g. Correct.
- Rank 7: at most 18 kernel paths, delete a longest one in the bridgeless graph, 17W/18 >= 3g. Correct.

## Section 4: line by line (`sec4.py`, `attach.c`)

Opening. Deleting edges keeps avoidance; a vertex of degree <= 1 (or <= 2 at the jump) would violate (14) at
N-1 >= H_{j-1}; padding by leaves keeps avoidance and the edge surplus. Two tests (N = H_j - 1 with
lambda = j, and N = H_j with lambda = j+1) suffice. Correct.

4.1. Existence of a core below m: E > 2n-4 and n < M(m+1) checked at both endpoints for all three stages,
k up to 5000 (Moore part up to m = 200, after which it is trivial), and the padding argument (smaller N only
helps) is right. Properties 1-4 are correct: closure (a vertex with two neighbours raises the excess or
gives order m); cycles of length <= d in U and paths on 2..d vertices between attachments (tie rule or order
m); e(A) <= |A| + h for |A| <= m by peeling (h >= 0 since S is a core; an unpeeled m-set would be an m-core);
recurrence (15) is the standard vertex-deletion average; complementary orders in S and U. Padding leaves sit
on a vertex of U and are never attachments, so the degree bound delta on T is legitimate.

4.2. Both deletion rules were proved by hand as written and also tested exhaustively on every core S with
t = 5, 6, 7, 8 vertices and every pair of marks (equal marks included):
- rule with i = floor((t-1)/2) (edge between attachments for d = 1, three-vertex path for d = 2):
  840 / 40,131 / 10,552,948 / 1,608,262,884 instances with s above the threshold, 0 failures;
- rule with i' = floor((t-4)/4)+1 (three-vertex path, d = 1, two deletions): 15 / 336 / 6,496 / 17,968,392
  instances, 0 failures.
The count "at least two vertices remain" (t - 4(i'-1) - 2 >= 2) holds for all t. (16): both inequalities are
correct (disjoint open neighbourhoods; at most one T-neighbour per vertex off T; maximum degree one in H[T]).

4.3. d = 1: H/S has N+1 vertices and N + lambda + p edges, hence rank >= lambda + p; the rank-(j+1) bound
exceeds H_j + 1 for all k in the stated ranges (checked to k = 5000: minimum margins 1, 4, 3 at
k = 7, 21, 28); so the jump is impossible and before it p = 0, where section 2.4 makes every cycle through
the contracted vertex >= k+1 and the designated bound needs H_j + 1 > N + 1 vertices. d = 2: at most
H_j + 2 < M(k) vertices, at least N + k + lambda edges; exact peeling count checked for both endpoints,
all k to 5000; M(g+1) >= (4/3) M(g) checked for g = 7..59, M(7) = 22. The hypotheses of REPORT2 section 2.4
(t >= 5, closed, p <= 2t-7, p <= t-3 for the stronger form) hold at each use; section 2.4 is not used for any
d >= 3. No inequality valid in one range of d is used in another.

## Not checked

Sections 5, 6, 7 (analytic tail, the interval verifier and its 24 singletons), `verify3.py`, `kernels3.py`
(not run), the table inputs, and REPORT2 itself. The exhaustive whole-graph check stops at k = 11 (rank 5) and
k = 10 (rank 6); beyond that the constructions rest on the subdivision-level enumeration to k = 150, the
progression check, and the hand proof of the mixed-core step.

## Confidence

- (a) Constructions: saving >= 5 at H_5 for every k >= 7 and saving >= 6 at H_6 for every k >= 15 (also
  k = 8, 9, 11, 12, 13): 98%.
- (b) Section 3 rank bounds (ranks 5, 6, 7, with the designated-vertex increment for 5 and 6): 97%.
- (c) Section 4 as a reduction (properties 1-4, (15), (16), the two deletion rules, near-complete cores),
  given REPORT2 section 2.4 and (5)/(11): 93%. The residual doubt is that this part is a hand argument read by
  one more same-family reviewer; the numerical side has no failures.
