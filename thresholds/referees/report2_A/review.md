> Report of a separate AI referee session on REPORT2.md. File names were adapted to this repository and references to working folders that are not shipped were cut; the assessment is unchanged.

# Referee report A on `REPORT2.md`, sections 1-3 (Erdős #614, plateau 2)

Scope: section 1 (statements, inputs, table cells), section 2 (all elementary tools), section 3 (proof of
Theorem 1, fixes E1 and E2, the DC implication), and the first two paragraphs of section 4 as far as Theorem 1
needs them for the lower bound. Sections 5-9 were not refereed. The referee did not write the proof.

**Verdict: no FATAL and no FIXABLE issue found in sections 1-3. Theorem 1 follows from the stated inputs
(band theorem (3) and the listed table cells). Six COSMETIC points below.**

Every displayed inequality and every "by (5)" / "by section 2.4" in sections 2 and 3 was checked by hand; the
finite ranges were re-checked with a script written from the report text only (not from `verify2.py`);
the two lemmas most likely to hide an error (growth lemma 2.4, rank bounds (5)) were tested exhaustively.

## Issues

1. **COSMETIC, section 3.2, display after (7).** The text says (7) "equals x(m-2-x)+2+eps" and the next display
   starts with "x(m-x)+2+eps". This is not a typo but an unannounced step: 2x was added to both sides, since
   2w-3 = 2N+2d-3-2x. Fix: write "(7) >= 2w-3 is equivalent to x(m-x)+2+eps >= 2N+2d-3, and ...".

2. **COSMETIC, section 1, statement DC, and last line of 3.3.** As stated ("must contain a core S of order m-1
   with e(S) > (m-1)^2/4") DC is true only vacuously, because Theorem 1 says no graph satisfies its hypothesis.
   What section 3 really proves before 3.2 is invoked is: such a graph contains (a) a maximum-order core of
   order t <= m-4 with more than t^2/4 edges (case d >= 4), or (b) a core closed in H of order m-1 or m-2 with
   more than (order)^2/4 edges. The branches d >= 3 and "K closed of order m-2" end in a contradiction without
   producing an (m-1)-core. Nothing is wrong logically; the statement should be reworded to (a)/(b) if DC is to
   be quoted elsewhere as a structural fact.

3. **COSMETIC, section 1, cell count.** "Exactly 38 additional cells for Theorem 1" is correct (confirmed by the
   verifier's own log and by my reimplementation: same 38 cells). The reader should add the 8 base cells of the
   first table (r = 6..9, v up to 18) to get the full table dependence of Theorem 1: 46 cells, none above 18
   vertices. All 46, and the other listed cells, agree with `materials/exact_1.md` section 2 (checked by hand).

4. **COSMETIC, section 3.3, "force cores of every order a..h in U".** It is silently used that r <= u for all r
   in the window (otherwise U cannot have an r-core). True (h <= (m+3)/2 <= m-1 <= u; in the tail 0.65m < u),
   and the verifier would fail otherwise because P_2(u,r) = C(u) >= b when u < r. One sentence would help.

5. **COSMETIC, verifier coverage (`second()`).** It tests what section 3 says it tests, with these remarks:
   - the Moore check w < M(m-1-x) and inequality (7) are tested only at N = J(m). The monotonicity argument in
     the text is right; I also ran both for every N (43,955,930 instances, 0 failures);
   - g >= 4 in the Moore step and r <= u in the window are not asserted (both true, see above);
   - the m >= 200 tails are hand arguments only. I checked all tail claims of 3.1-3.3 with exact integer
     arithmetic and the exact P_2 for 200 <= m < 330 (0 failures) and the constants for 200 <= m < 5000;
   - no check is vacuous: counts are dense 1,221,320, Moore 594,510, short cores 1,230,915, windows 28,785
     (= 3 * sum floor((m-3)/2), recomputed by hand), nonempty unions 1,810,320, growth 28,785; at most one cap
     reduction. P_2 is only ever called with forbidden order r <= m-2, so rule 2 of section 2.5 is a genuine
     induction hypothesis.

6. **COSMETIC, section 2.** (i) Dense-orders lemma is stated for t >= 7 but its proof works from t >= 6.
   (ii) A_4 in (5) is not attained at g = 3 and g = 7 (true minimum is one larger); harmless, it is a lower
   bound. (iii) The Consequence in 2.4 needs t >= 5, i.e. m >= 7; always true where used (m >= 10).
   (iv) In 3.3, "S is one cycle" uses that every component of a core has rank >= 1; fine, just unstated.

## Line-by-line results (hand checks)

Section 1. C(n)-F = C(m-1)+N; J(m) = Q_2(k); (3) is BAND plus BDRY of `PROOF_ALL_K.md` for r >= 4;
base rows r = 6..9 equal (1) at every N in [m-2, J(m)]; the small-k saving sequences (1,1,2,3), (1,3), (1,2,2,3),
(1,1,2,2,3), (1,1,2,2,3) follow from the table. All correct.

Section 2.1. Interval lemma: union argument, closedness of Q, girth g-x+1 of the contraction, and (4) with
C(x-1) <= C(a-2) are correct, including disconnected Q.

Section 2.2. Mantel, the C4 bound, the girth-5 bound, and the averaging over (2r-3)-sets (2r(r-1) < (2r-3)(2r-4)
iff r^2-6r+6 > 0, true for r >= 5) are correct.

Section 2.3. Reduction to a connected min-degree-2 graph of rank b, the kernel bounds (at most 2(b-1) vertices,
3(b-1) edges), planarity for b <= 3, "K_{3,3} is the only nonplanar kernel for b = 4", the face count
2e >= (b+1)g, the cut-vertex bound 2g-1, the 2-connected refinement 2e >= (b+1)g+2, and 4e >= 9g for K_{3,3}
are correct. Disconnected cases: 2g, 3g, g+A_2, 4g, 2g+A_2, 2A_2, g+A_3 all dominate the claimed bounds
including the +1 refinements, and exceed 15 at g = 8. The equality argument (rank > 4 impossible at g = 8,
v = 15, via a degree-2 vertex from 15 < M(8) = 30) is correct. M(g) is the standard Moore bound; e <= 2v-4 is
correct for g >= 4, 3 <= v < M(g).

Section 2.4. All counts of missing edges are right: (t-i)(i-1) >= 2t-6; 2t-5+(y-1)(z-1); t-1-y+C(y) >= t-2;
C(y)+C(z)+(t-1-y)+(t-1-y-z) >= 2t-6 with the four groups of non-edges pairwise disjoint. The Consequence is
correct for t = m-1 (m-j <= t-1) and t = m-2 (m-j = t uses all of S).

Section 3.1. E-(2n-4) = (m-5)^2/2 + (J-N)+eps > 0; n < 5m/2 < M(m+1); (6); girth >= d+1 of the contraction for
d >= 4; tail constants: (2.5m)^{3/2}/2 = 5590.2 <= 5600 = 0.14 m^2 at m = 200 and the ratio improves; C(m-1) >
0.49 m^2 from m >= 150.

Section 3.2. h <= floor((t+3)/2) except d = 2, m even, where (3) at (t,h) = (2h-4,h) gives the missing order
((m-4)(m-6) > 0). [R-h, m-3] is forbidden in U; 2L <= R-3 <= m-3; L >= 2 always (R >= 8). For x > 0:
r = R-x >= h+1 gives 2r-4 >= R-1 >= t, so 4 <= r <= t <= 2r-4 and (3) applies without the boundary bonus;
(7) = x(m-2-x)+2+eps for d = 1, 2 (both verified); step d -> d+1 changes (7) by C(t-x)-C(t-1-x)-1 = t-x-2 >= 2
because x <= t_final-3; the tail Moore claim M(ceil((m+1)/2)) > 5m/2 holds for all m >= 16 and fails exactly
at m = 10..15 as the report says (E1 is fixed correctly). x = 0: d >= 3 (2m-5+eps > N+3, step t-2 > 2), d = 2
(p <= N+3-m-eps <= t-3, then N+m+eps > N+3), d = 1 (p <= 2t-7, rank >= p+2+eps, then the designated-vertex
refinement gives N >= J(m)) are all correct. Only closedness and "order m forbidden" are used for d = 1, 2, so
the "any closed core" extension is justified.

Section 3.3. Window argument and cap reduction are valid. Tail: b >= (m-1)(m-3)/4 >= 0.245 m^2 holds from
m = 200 (margin 0.75 at m = 200, so 200 cannot be lowered with these constants); r^2/2+u+2 < 0.22 m^2;
D(r) >= 2.4r and D(r)-1 >= 2.38r for r >= 50; E2 is fixed correctly (factor 1/2 present, 2.25/11.424 < 0.197).
Interval lemma in S: 2L <= m-a in both regimes. x = 0: 2t < 3g-2 gives rank <= 1, S is a cycle. x > 0: the sum
identity C(m-1)-x(m-1-x)+u+5-d is right and x(m-1-x) >= 3(m-4) > u+2. Switching: A = C(m-2)+1+eps; K is grown
inside U so |K| <= t by maximality; the three end cases (l = m-1; l = m-2 with a vertex of H-K having two
neighbours in K, which forces d = 1; K closed in H) are exhaustive and each is covered by 3.2.

Section 4, first two paragraphs (lower bound for (1)). Bridge construction, cycle plus leaves, and the theta
(J(m) vertices, J(m)+1 edges, core orders k, k+1, J(m), none equal to k+2 for k >= 7) are correct.

## What was checked by computer

The code of this review is in `thresholds/referees/report2_A/`.

- `indep.py`: reimplementation of P_2 from the report text and the tables typed from section 1 (not read from
  `materials/exact_1.md`), then every inequality and range of 3.1-3.3 for 10 <= m < 200, all N, all d, all x, including the
  hypotheses of the interval lemma and of (3) at each use; tail claims with exact P_2 for 200 <= m < 330; tail
  constants for 200 <= m < 5000. 0 failures. Cells consulted: the same 38 as the report states.
- `verify2.py`, functions `inputs()`, `second()`, `show_used(2)` rerun: pass, counts as quoted above.
- `growth.c`: growth lemma 2.4, exhaustive over all graphs on t = 5, 6, 7, 8 vertices with at most 2t-7 missing
  edges and minimum degree >= 2 (11.6 million cores at t = 8): all orders 3..t, all mark pairs, all 4 <= r <= t-1,
  and r = 3 when p <= t-3. 0 failures. Control: with 2t-6 missing edges at t = 6 the test reports 610 failures,
  so the hypothesis is sharp and the test is not vacuous.
- `kernels.py`: rank bounds (5) by exhaustive enumeration of kernels (3, 15, 111 connected multigraphs of
  minimum degree >= 3 and rank 2, 3, 4) and all integer edge lengths, g = 3..9. Minimum orders are >= A_2, A_3,
  A_4 in all cases (equal except rank 4 at g = 3, 7); with a designated vertex (branch or subdivision vertex)
  the minimum is exactly A_b+1 for b = 2, 3. At g = 8, v = 15, rank 4 the only kernel is K_{3,3}, with a single
  length assignment (every edge subdivided once), all nine 4-cycles of length 8.
- `xvr.c`: brute force X(v,r) for v <= 7; agrees with (3) and with the table cells X(6,4) = 7, X(7,4) = 9.

Not checked: the band theorem (3) itself, the table cells beyond v = 7 (assumed inputs), sections 5-9.

## Confidence

That sections 1-3 are correct given the inputs (band theorem (3) and the 46 table cells): about 95%. The
remaining doubt is that this is one more same-family reading of a hand proof, not a formal check; the
numerical part is not where the risk is.
