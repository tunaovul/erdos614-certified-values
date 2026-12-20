> Report of a separate AI session (GPT-6.3 Astra, the same model family as the author of REPORT8) on REPORT8.md, 19 December 2026. R5 and R8 are REPORT5.md and REPORT8.md. T is THRESHOLDS.md in the version of commit d572c70, and line numbers of T refer to that version. The corrections it asks for in T have been made since. REPORT8.md itself is unchanged, so read its Section 2 at $k=10$ together with this report. Folders called `work/` and `materials/` are not shipped.

# Independent referee report on astra_REPORT8.md (Erdős #614)

**Verdict — accept with repairs, relative to the stated earlier results.** Keep all 104 entries of the small threshold table. Correct the proof at $k=10$ and several claims surrounding the table. I accept the fixed-rank theorem as stated in REPORT8. The most serious finding is a false exhaustive count, with a replacement computation below. The threshold survives.

I reviewed the supplied 311-line REPORT8 (R8), 505-line REPORT5 (R5), F, G and the 937-line THRESHOLDS (T). Line numbers below are one-based. I used no unpublished input from outside this snapshot. I saved the first version about 12 minutes into the review. Confidence is my subjective probability for the **verdict** given the named inputs, including any repair set out here. In a reject row it measures confidence that the assertion as printed is wrong. Shared mathematical reductions are a larger source of uncertainty than the arithmetic. I have not independently established the earlier band theorem, all of REPORT2/3, the other lab results or the statements attributed to Koch.

## Decisions

| Claim | Verdict | Confidence | Decisive check |
|---|---|---:|---|
| §1 incidence correction and no change in decisions | accept | 99.9% | Counting and domination by the $x=t-2$ test |
| §1 printed edge orders, B8 and Q8, including 8 and 22 | accept | 99.9% | Direct cycle-space check and agreement with R5 code |
| §1 numerical rerun outcomes | accept | 99% | Corrected local copies and rebuilt lower-order inputs |
| §1 and §2 inherited eighth positions at 2–5, 8, 15–23, and both endpoints from 24 | accept | 97% | Rebuilt table, R5 certificates, both search ranges and analytic tail |
| §2.1 realizations and §4 witnesses | accept | 99.9% | All circuits or all eight-subsets checked |
| §2.2 counts at $(10,38)$ | reject | 99.99% | Two enumerations agree as sets and contradict three reported counts |
| §2.2 no cheaper clique realization | accept with repairs | 99% | Correct rank-nine inequality and replace the incomplete numerical certificate |
| §2.3 hereditary and larger-excess exclusions | accept | 97% | All eight caps and all seven signature screens reproduced |
| §4 $Q_7(6)=18$, given $Q_6(6)=16$ | accept | 99% | 22 dense exclusions plus small excess and witness |
| §4 $Q_8(6)=19$ | accept | 99% | 11 further dense exclusions plus small excess and witness |
| §2 $Q_8(7)=21$ | accept | 98% | Incidence contradiction, profile and ball argument |
| §2 $Q_8(9)=26$, $Q_8(11)=34$, $Q_8(12)=35$, $Q_8(13)=41$ | accept | 97% each | Designated order bound, regenerated screens |
| §2 $Q_8(10)=32$ | accept with repairs | 96% | Replacement search including 6,720 additional valid vectors |
| §2 $Q_8(14)=45$ | accept | 97% | Both weights fully tested |
| §3.1 real metrics and gaps | accept | 99.5% | Rank reduction and rounding |
| §3.2 clique reduction including exact jump | accept | 99% | Uniform estimates, protected marks and rank comparison |
| §3.3 cycle and equality criteria | accept | 99% | Including repeated labels and disconnected candidate cores |
| §3.4 effective periodicity, cutoff and zero residue | accept | 99% | Cone and determinant argument |
| §2.4 as a reproduction recipe for this snapshot | reject | 100% | New author programs, logs and profile data absent |
| T §3 numerical table and formula for $k\ge15$ | accept | 97% | Entry-by-entry comparison with R5, R8 and accepted inputs |
| T's surrounding summary as an exact account of R8 | reject | 99.9% | Exception, endpoint and hypothesis errors below |

## Gap register

| Severity | Location | Finding and action |
|---|---|---|
| fatal | — | None remaining for the mathematical claims after the repairs below. |
| major | R8 102–115 | At $(10,38)$ replace 114,954, 113,169, 2,772 by **121,674, 119,889, 4,284** respectively. Zero admissible repairs remains true. Use the new complete tests or correct and republish the original enumeration. |
| major | R8 40, 159, 170–188, 290–301 | The package available here cannot run the cited new programs. Supply those sources, inputs and outputs, and the corrected R5 files. My reconstructions give an alternative certificate. |
| minor | R8 94 | At ten $4k-8=N+1=32$. Apply the designated-vertex saving first. |
| minor | R8 7–13, 40 | The published replacement is right. All three old expressions survive in the supplied R5 snapshot. Apply the change at all three sites. |
| major | T 415, 454, 749 | The obstruction from 8 gives a lower bound. The one-unit equality has exceptions at **10 and 14**. |
| major | T 39–40, 173–176, 195–199, 774–789 | Separate known positions from jump heights. In particular the saving at the eighth position is 9 also at 2 and 3. |
| major | T 99, 468–484 | The offset from the rational line can be fractional. The expansion criterion is missing the additional root-girth hypothesis. |
| minor | T 41–42, 435–460, 548–559, 594–624 | Qualify the metric explanation, identification accounting, independence and profile claims. |
| cosmetic | T status and credits, R8 55 | Refresh review status. Parenthesize the baseline $B+N$ in the saving definition. |

## Main numerical repair

For $(k,W)=(10,38)$ my full seven-coordinate exact matching test gives 361,592 ordered joins as printed. There are 121,674 distinct nonnegative integral solutions of the hexagon constraints and 119,889 of girth at least ten. A separate search over actual edge lengths gives precisely the same 119,889 strings in the printed edge order. Both lists are retained in `work/`. There are no repeated strings in the comparison. These are labelled vectors, before any isomorphism quotient.

| Odd hexagon lengths | Hexagon constraints | All circuits | Common point for a split |
|---:|---:|---:|---:|
| 0 | 62,727 | 61,383 | 0 |
| 8 | 44,541 | 44,100 | 1,008 |
| 12 | 7,518 | 7,518 | 1,764 |
| 14 | 6,636 | 6,636 | 1,512 |
| 16 | 168 | 168 | 0 |
| 18 | 84 | 84 | 0 |
| **Total** | **121,674** | **119,889** | **4,284** |

Omitting exactly the rows for 14 and 18 odd lengths reproduces all three R8 counts. These are precisely the populated classes with odd multiset size $(24-h)/2$ for $h$ odd hexagons. Check unequal half sizes, including the ordering test and the reconstruction of the two halves. The missing source prevents diagnosing the precise bug or distinguishing a stale count from an incomplete search. The vector `112222322212222312121` is a regression test with 14 odd hexagon lengths that reaches the split test. The hexagon counts at lengths 10, 11, 12, 13 are 12, 11, 2, 3. There is also an eight-edge circuit of weight 12. All three bad circuits contain edge 14, with ends 6 and 12. The difference matters even after the common-point filter.

I tested the full list with a fresh equality/inequality solver. Separately, `labels38.py` expands unit paths and tries every nonempty proper split at every common vertex, **including path interiors**, enumerating partitions of the new root incidences by order of first use. It tests 59,136 splits of the 4,284 vectors and finds zero admissible. Thus the numerical error is repairable without changing $Q_8(10)$.

## Corrections, inputs and endpoints

**R8 5–13 versus R5 194 and reviews F1/G.** If two attachments are adjacent and $d=1$, their edge and the two incidences to $S$ give two credits, one on each mark or both on the same mark. Deleting one unmarked vertex would give $t-1+2=m$ vertices. Thus each unmarked vertex has a neighbour tight before deletion. Such a neighbour has original degree two and no credit. Counting its at most two neighbours gives $2x\ge t-2$, so $x\ge\lfloor(t-1)/2\rfloor$. In particular at least $x-2$ degree-two vertices have a neighbour in $D$. The second count is
$$2e(D)=2x-e(D,S\setminus D)\ge 2x-x(t-x).$$
Rounding both edge bounds up gives exactly $\max(0,\lceil(x-2)/2\rceil,x-\lfloor x(t-x)/2\rfloor)$. Edges incident to $D$ number $2x-e(D)$. Deleting $D$ preserves the forbidden orders on the remaining vertices. For $d=2$ adjoining the two vertices already reaches $m$. For $d>2$ it increases excess below $m$. This also explains why the marked test only needs the $d=1$ case. F's two triangles really give two internal edges against the old four.

There is an algebraic reason no output changes. The maxima can differ only at $x=t-1,t$. On zero, one and two remaining vertices the bound is respectively 0, 0 and 1. The common test at $x=t-2$ requires
$$s>2t-2-\lfloor(t-1)/2\rfloor,$$
which implies both corrected requirements $s>2t-2-\lfloor t/2\rfloor$ and $s>t$, including $t=3$. This is the reason G's conclusion applies to **all** calls, even with inherited forbidden orders. I changed the working copies of `verify5.py` lines 204, 253 and `thirteen5.py` line 54. The earlier, weaker density test elsewhere is safe by counting incident edges without subtracting any overlap.

**R8 15–51.** H and R and all twelve rows agree entry by entry with `rank5.py`. F2 is repaired for the constructions, while packing coverage still needs the external certificates, as R8 states. H has 213 circuits, 28 of length six. The B8 totals at $a=1$ are 21,27,29,33,36,41. Q8 at $a=4$ gives 84,90,93,96,100,104. Increasing $a$ by one adds at least six to every circuit length, with hexagon slack fixed and all other Q8 slacks already at least three. The extra Q8 orders for $8,15,\ldots,23$ are $23,47,51,55,56,62,65,68,72,76$. At 22 the modified total is 80, the marked minimum is 23, and identification costs $80-8=72$. At 8 no zero cycle exists. The supplied R5 chapter 10 audit separately verified all 77 rows and 693,804 subsets.

R8 addresses F's mask, range, strictness and last-jump points. A finite family of forbidden sets contains a minimal member below any member. A graph avoiding that member's superset also avoids the member. At 15 the five sets therefore need only 2488, 3384, 4824, 9832. At residues 2 and 4 modulo 6, $T_8=7k/2+1<11k/3$ and $4k-8>H_8+1$ already for $k>6$. The R5 obstruction finds 21 and 42 positive solutions up to the uniform shift, each with four bad hexagons having empty common vertex intersection. This proves impossibility **at** $H_8$ for the clique case starting at 8. It does not assert attainment one later. F's loose tail constant did not need a correction. G's suggestion to close $Q_7(6)$ is addressed by §4. G's direct searches remain alternative evidence. In R5 the last-cell padded search uses degree two at attachments, whereas the baseline first cell can use degree three.

**Inherited rank and threshold bounds.** R5's rank argument first contracts bridges. The loop, double-edge or triangle reduction saves at least half the girth at the cost of one rank. In the triangle case with no long side the three half-sums defining the star arms are nonnegative and preserve pair distances. The packing loads rechecked for the triangle-free kernels give the stated lower bounds. Odd girth requires the parity slack in rank seven. Deleting a longest of at most 21 positive edges gives $W\ge\lceil21T_7/20\rceil$, yielding the six offsets $0,6,8,12,15,19$ for $g\ge6$. The last possibility has cap $a+1$, hence combinatorial girth at least six and a deficit of two on Heawood. Any pair of edges lies on a hexagon, so even both units on one edge fail. This yields 20. At 5 the two-zero test and one-edge contraction, at 4 the triangle-free bound and $K_{4,4}-e$, and at 3 the complete-graph bound give the separate small cases. The formula with six residues starts at 4.

R5's small verifier handles stages five at 8–20, six at 8–27, seven at 14–39 and eight at 24–53, with both endpoints for stages seven and eight from 24 there. The intermediate case analyses supply the smaller positions. The interval verifier bisects **edge counts** at each separate $k$, running 40–699 and 54–699 for stages seven and eight. Using the high end for least remaining cost and the low end for most missing pairs or most possible attachments is conservative. All 1,245,240 interval nodes finish with zero unresolved singletons. In particular 53/54 and 699/700 have no gap.

For the inherited tail $m\ge702$, $N\le3.5m-11$, $n\le4.5m-12$ follow even at the largest residue offset. The two union bounds at $D=44,25$ are below 0.628 and 0.00174, respectively, with successive ratios $\rho(D+2)/D<1$. Loss at most $0.196m^2$ gives $s/m^2>0.30044$ at the lower endpoint and $>0.300$ throughout, hence $t>0.76m$. The dense-core and band inputs force orders through $\lfloor3m/4\rfloor$ since $9m^2/32+m<s$. The outside misses $[\lceil m/4\rceil,m-3]$. A first union of smaller cores reaching this interval cannot jump over it. Keeping a forest on their union of size $x$ leaves girth at least $k$. Moore peeling and the rank-nine bound give $b\le C(x)+N+7+2(d-1)$. Both attachment restrictions apply, hence $l\le u/2$. With $y=\max(x,d-1)<m/4$, the missing complementary order or the complete-graph bound gives $B-s-C(x)\ge y(m-y-2)$. Substitution gives the R5 gap $m/4-20+\lambda$ at two with increment $m-2y-5.5$. Thus $x=0,d\le2$ and even $p\le1.75m-3\le2t-7$ works. At rank seven $q+2<7k/2-7$ and at eight $q+2<4k-8$. The sole residual pre-jump clique in the two residues is handled above. These checks use the earlier Moore, density and marked shrink lemmas as R5 does.

The positions are strictly increasing from 15. Direct substitution at 15–26 suffices because the increments over 12 are $12,18,24,27,32,36,40,42$. More generally padding and the definition of $Q_j$ imply the counting formula strictly below $Q_8$ even with ties. Inclusion of $Q_8$ needs the last jump test, supplied from 24. No small $k$ jump test follows just from strictness.

## Eighth threshold audit

### Witnesses and last cells (R8 53–92, 274–286)

I read the vectors directly from the report. The independent verifier enumerates the cycle space from fundamental cycles and keeps inclusion-minimal nonempty supports. Positive girth makes the zero edges a forest, so any contracted cycle lifts by tree paths. For the seven new Heawood rows the minimum circuit lengths are $8,9,10,11,12,13,14$ in table order. Through marked edges 5 and 13 the minima are 8 and 15. No circuit has length $k+2$. A subdivision has $W-7$ vertices. A bridge adds $W+1$ edges, identification adds $W$ and saves one vertex. Both give $N+8$ added edges. The marked case has a single label. The criterion of §3.3 applies down to seven.

| $k$ | $H_8$ | $Q_8$ | Difference | Total and join | Last excluded $(n,E)$ |
|---:|---:|---:|---:|---|---|
| 6 | 14 | 19 | 5 | explicit | 25,47 |
| 7 | 20 | 21 | 1 | 29, identify 5 | 28,56 |
| 9 | 26 | 26 | 0 | 33, bridge | 35,78 |
| 10 | 29 | 32 | 3 | 39, bridge | 42,94 |
| 11 | 34 | 34 | 0 | 41, bridge | 45,107 |
| 12 | 35 | 35 | 0 | 42, bridge | 47,120 |
| 13 | 41 | 41 | 0 | 48, bridge | 54,139 |
| 14 | 43 | 45 | 2 | 53, identify 13 | 59,157 |

At six I rebuilt the prior graph from the rim and chords in `construct5.py`, added the path, and separately parsed the stage-eight edge list. The clique in the latter supplies 21 edges in addition to the printed 27. Its incidences at 12, 12 and 20 give two labels. The two graphs are simple and have $(25,46),(26,48)$. All 1,081,575 and 1,562,275 eight-subsets respectively have a deficient vertex. This handles disconnected subsets and the borderline theta at $k=6$ directly.

### Clique cases and reversal (R8 90–121)

Padding and deleting surplus edges allow the last cell with exactly $B+N+8$ edges. Two edges from one exterior vertex to the full clique are impossible by adjoining it. After contraction there are $N+1$ vertices and $N+8$ edges. A short exterior cycle is completed with at least three clique vertices. A short root cycle uses one fewer exterior vertex, and its marks can be included among at least three clique vertices. Hence the girth is at least $k$ with root cycles at least $k+1$. Saving one vertex at the root preserves rank and girth, so $N\ge H_8$, disposing of 9, 11, 12 and 13. At seven, $N=20=Q_7(7)$ implies minimum degree three. Off-root degrees alone require 60 incidences versus $2(20+8)=56$.

**Repair R8 94.** For rank at least nine, contracting one root edge (or deleting an isolated root) gives $N\ge4k-8$. This is $31\ge32$ at ten and $44\ge48$ at fourteen, both impossible. The printed comparison with $N+1$ is false at ten. At seven the analogous bound allows equality 20. Reduction to rank nine then forces $W=28$, and deleting a positive nonbridge bounds it by $28-27=1$, impossible on only 24 edges after zeroing bridges. Since the original rank is $7+$ the number of components, rank eight means connected.

If the root is acyclic, all cycles are exterior, so none is bad. Pruning or contracting a tree unit preserves their lengths. For a cyclic root prune hanging trees first and contract a cycle edge. Both ends retain an incidence besides that edge. A bridge between cyclic sides would require cyclic weight at least $k$ times one of $13/3,9/2,14/3,9/2$, all larger than $W$ even at $27/7,38/10,51/14$ in ratio units. Thus no such bridge obscures a split. Suppression and zero-tree expansion preserve the length bound $T_8\le W\le N+7$. A projected circuit of length at most $k+2$ cannot split into two circuits since $2k>k+2$.

A bad circuit missing the restored point survives off-root. In a path interior all bad circuits must use the path, and lengths $k,k+1$ there would force opposite relations on the same two labels after adding one. At a branch, coalesce zero trees first. Both sides of a cyclic split are nonempty. A pair on opposite sides gains one unit and uses the new edge on the root side. Pairs wholly on that side gain zero, pairs on the other side stay exterior. The tests for an exterior bad cycle, a root cycle of length $k$, and an inequality inside an equality class are necessary. Allowing too many labels can only weaken these exclusions.

| $k,W$ | $W-T_7$ | Heawood | Other packing rows | Other vectors | Repairs |
|---|---:|---:|---:|---:|---:|
| 7,27 | 2 | 1,820 | 28 | 157 | 0 |
| 10,36 | 2 | 42 | 0 | 0 | 0 |
| 10,37 | 3 | 3,024 | 1 | 31 | 0 |
| 10,38 | 4 | **119,889** | 20 | 6,739 | 0 |
| 14,50 | 3 | 21 | 0 | 0 | 0 |
| 14,51 | 4 | 2,464 | 0 | 0 | 0 |

Deleting any positive path gives the tabulated caps since $T_7=25,34,47$ respectively. At seven even a triangle costs at most six under cap two. At ten and fourteen $23k/6>38,51$ respectively excludes the short combinatorial cycles. Coalesced loops are impossible by the cap. The other-kernel packing bound $11k/3>51$ at fourteen is strict.

**Reconstruction.** Exact elimination of the 28 hexagons has 21 pivots and common denominator six in my order. Each edge occurs eight times. Enumerating the binary column span and lifting each entry to the smallest allowed parity leaves the stated nonnegative multiset problem. I matched all seven bottom coordinates as integer tuples, including the factor two in the keys, split by floor and ceiling, and allowed equality in the middle. The top rows give lengths by exact division. The report's modular hash would be safe if it retained every matching preimage and checked the exact equations. The actual code was unavailable. For the other 115 rows I verified loads, skipped only the weight-infeasible rows, charged each edge's unused load and charged a packed cycle's excess incrementally once its partial sum exceeded $k$. These terms are monotone with nonnegative lengths and their final sum is exactly $dW-k\sum f_C$. Partial lower bounds allow full cap on every remaining edge. All circuits are checked at leaves. R8's delayed charging and its lower and upper bounds are also valid in principle. My different edge order and charging scheme give different node counts. The three internal node counts in line 121 remain unverified. The vector totals agree for all the non-Heawood rows.

**Second method for the discrepant row.** In `direct38.cpp` choose a centre of Heawood. Its first two levels form a nine-edge tree. Write $a,b$ for the sums on the three and six edges at these levels. Averaged over the 14 centres, $3a+b$ is $10W/14$, since an edge is central twice and second-level four times. Some centre thus has $3a+b\le27$. Each of the four last vertices receives three paths from the centre in distinct arms. Each pair sums to at least ten, so the three distances sum to $15+r$, $r\ge0$, each at most $5+r$. Across all four vertices the distances total $38+3a+b$. Therefore $22\le3a+b\le27$ and the four extras sum to $3a+b-22$. I enumerated the nine tree lengths in $0,\ldots,4$, distributed these extras, tried the three remaining lengths at each last vertex, and checked all cycles generated by an independent walk. The program generates 336 automorphisms with stabilizer 24, so the orbit of the centre has size 14. It minimizes the tree under that stabilizer then restores the entire orbit and deduplicates full strings. This proof of coverage uses no parity lifting or matrix inversion. The 119,889 strings agree individually with the first computation. The separate unit-graph partition test above checks the repair verdict again.

### Small excess (R8 124–141 and 288)

The hereditary class is closed under taking subgraphs, since any violating vertex set in a subgraph would remain a violation in the original graph. Peeling a degree-zero or degree-one vertex never reduces excess. Thus every order $`v\le m`$ has $`e\le v+h_*`$, also if no core remains. It suffices to exclude exactly $`B_0`$ edges by edge deletion.

I read `fast5.cpp` against R5 438–446. Reversing minimum-degree deletions gives the lower envelope $L_{i-1}=L_i-\lfloor2L_i/i\rfloor$ by monotonicity for $i\ge2$. At one vertex the lower envelope is zero. The upper envelope is the minimum of the target, complete-graph bound and applicable excess cap. A new degree $b$ requires every old degree at least $b-1$ and adjacency to all at equality. Testing the neighbour-degree tie rule in the child preserves a canonical deletion sequence. Skipping interchangeable twins is legitimate. Equality of full graph keys implies an actual isomorphism even if refinement colors collide. Every new violation contains the new vertex. Peeling preserves any sought core. At a surviving core of size at most $m$, a smaller core cannot have greater excess since the added vertices contribute at least as many edges as vertices. Above $m$ one may delete the least remaining vertex outside the sought set and continue. This handles disconnected sets.

For deficits $`z_j=\sum(j-\deg v)_+`$, $`z_b\le b`$ is necessary. The old deficits fall by at most $`b`$ and remain at least $`z_{j-1}`$. Add $`(j-b)_+`$ for the new vertex. This update increases with the old deficits and decreases with $`b`$, so maximizing feasible $`b`$ with simulated lower bounds indeed gives an upper bound on future edges. The array cutoff $`\min(n_0,\lfloor2e_0/(n+1)\rfloor)`$ covers every possible future new degree. At 16 the lower envelope going from 20 is $`29,27,25,23,21`$, against upper bound 20 at 16.

For the lift, averaging gives $\lfloor vM(v-1)/(v-2)\rfloor$ and $d_0=e-M(v-1)$ bounds minimum degree from below. Removing a centre of degree $a$ with $i$ neighbours of degree $d_0$ costs **at most** $a+(d_0-1)i$. Further overlaps help. Hence $e-a-(d_0-1)i\le M(v-i-1)$ whenever available, also for every smaller choice of $i$. The degree-list recurrence maximizes the sum of allowed neighbour counts minus $d_0$ per degree $d_0$ vertex. The required incidence total makes a negative maximum impossible. Stopping early when $(d_0+1)v\le2e$ simply keeps a weaker bound.

| $`m,h_*,B_0`$ | Stored | $`n`$ | Lifted cap | Required | Margin |
|---|---:|---:|---:|---:|---:|
| 8,6,32 | 498,336 | 25 | 44 | 47 | 3 |
| 9,4,32 | 293,813 | 28 | 52 | 56 | 4 |
| 11,5,32 | 10,915,110 | 35 | 75 | 78 | 3 |
| 12,4,30 | 10,692,116 | 42 | 93 | 94 | 1 |
| 13,4,31 | 8,260,410 | 45 | 106 | 107 | 1 |
| 14,4,31 | 9,550,810 | 47 | 113 | 120 | 7 |
| 15,4,29 | 68,776,305 | 54 | 132 | 139 | 7 |
| 16,4,29 | 0 | 59 | 153 | 157 | 4 |

Every row matched. For $m=8$ the caps from 20 are $31,34,36,39,41,44$. Compare **39,41,44** against **44,45,47** at 23–25.

### Larger excess and final cuts (R8 143–168)

Take the earliest failure, deleting surplus edges before selecting $S$. Deleting a vertex of degree at most one would preserve or increase the saving. If $N=Q_7$, deleting even a degree-two vertex would give saving at least seven one order too soon. This uses $20,25,34$ at $k=7,9,12$ respectively. At the other orders pad at an original vertex outside $S$ after choosing $S$. Such a vertex exists since the original order exceeds $m-1$. Leaves belong to no cores and no new attachment is created. The degree lower bound of two is used only for original attachments. Maximality closes $S$, so $b+l=E-s$ exactly.

In R5's shrink argument tight unmarked vertices need two neighbours, distinct tight marks need one each, and a twice-credited tight mark needs none. A stalled deletion forces $2x+y\ge i-\mu$ by covering the unmarked vertices. Missing pairs were counted twice only within the tight set. At least $\lceil x/2\rceil$ pairs there are edges, yielding the stated refinement and a concave bound on each parity of $x$. The small missing-pair shortcuts are inherited inputs. With $t\ge k$ and $r_0\le k-1$ one can retain $m-2$ or $m-3$ vertices with the required credits. An attachment edge or common neighbour would then supply the missing two or three vertices. Independence and disjoint outside neighbourhoods give $2l\le u$ and $e(U\setminus T)\ge b-(u-l)=E-s-u$. Decrements need exclude just the current $l$.

I used the R5 recursion with its dense supplement, the corrected independence test, `third` and the two extra support implications. Complementary orders are excluded by union even in disconnected graphs. Recursion takes a largest core below the cutoff within the residual host, so intermediate orders really are absent. The excess tie rule makes the bound strict above the original $t$. Failure to force a split or reaching the depth limit leaves a possibility. For `third` the low-degree alternative costs at most two. Otherwise degree sums require $l\ge3t-2s$, $2(b+l)\ge3u+l$, and with independence $2l\le b$, $3l\le b+l$. With paths excluded each outside vertex sees at most one attachment and $T$ spans at most a matching, giving $(2+[\mathrm{independent}])l\le u$ there. The recursive bounds and incumbent tests thus run in the conservative direction.

I recorded every terminal set with the low excess cases removed, used the empty mask for unresolved profiled pairs and separated the clique. Taking minimal masks can only enlarge the candidate family. The regenerated profiles use the same minimum-degree augmentation, test masked orders through the latest vertex and continue below unmasked core sizes to the smallest forbidden order. At the target I independently enumerated all subsets for the spectrum and covering orders, and all one- and two-deletions for every mark pair, allowing repetition and adding **both** credits when marks coincide. At most 15 vertices require bits 0–15, so the packed fields at shifts 20, 2, 0 do not overlap. The new profiles did not feed into the recursion.

| $k$ | Clique | Sets | Jobs | New | Signatures |
|---:|---:|---:|---:|---:|---:|
| 7 | 1 | 2 | 2 | 0 | 3 |
| 9 | 0 | 2 | 2 | 2 | 2 |
| 10 | 1 | 9 | 6 | 5 | 57 |
| 11 | 0 | 82 | 17 | 17 | 40 |
| 12 | 0 | 14 | 6 | 6 | 2 |
| 13 | 0 | 108 | 41 | 41 | 7 |
| 14 | 1 | 329 | 74 | 74 | 1 |

The 145 new-job occurrences give 138 distinct jobs. All figures match. For each signature I checked the following steps.

1. Orders $3,\dots,d$ in $U$ contradict maximality or reach $m$, and each complementary order to $I$ is forbidden by union. Also forbid $m$ itself. For minimum degree three, $2b+l\ge3u$. In general each attachment needs $\delta-1$ neighbours in $U$. With independence $b\ge(\delta-1)l$. Contract a star edge for each nonisolated attachment. Each edge left has at most one former attachment endpoint, so a lifted cycle uses at most twice as many edges. At girth at least five a parallel pair is impossible. Dropping isolated attachments gives the cap $l+G(u-l,\lceil g/2\rceil)$.
2. For $d=1$ one- and two-deletion support respectively forbid an attachment edge and a path on three vertices. For $d=2$ independence already holds and one deletion suffices for the path. For $d\ge3$ both follow from maximality or avoidance. With paths forbidden, each attachment can have at most one internal neighbour and the other neighbours are disjoint, giving $(\delta-1+[\mathrm{independent}])l\le u$.
3. Under $d=1$ both marks of any attachment edge belong to the unsupported endpoint set. Thus a covering core contains the marks of **all** nonisolated attachments. A component of size at least three realizes every size from two up to its size by connected growth. Adding another component of size $r\ge2$ permits increments zero or $2,\ldots,r$, leaving no gap because the starting interval contains 2 and 3. Thus either a matching suffices or the nonisolated count is below $m-i$. Padding by isolates justifies using the cap at $m-i-1$ for any smaller count. For $d\ge2$ independence already makes this issue vacuous.
4. With internal caps $y,z$ the cross count is at least the maximum of zero, $b-y-z$, $(\delta-1)l-2y$, and, only in the unpadded degree-three cases, $3w-2z$. The complete cut and single-neighbour bounds follow. For $c=qv+r'$ the balanced minimum is $vC(q)+qr'$ by convexity. A larger common-neighbour count than $r-3$ gives $K_{2,r-2}$ and a forbidden $r$-core. Empty sides first force $c=0$.
5. If 7 and 8 are forbidden, two quadrangles intersect in at least two vertices. Adding another to a nonempty union of size at most six cannot exceed eight and cannot give seven or eight. The union stays connected. Keeping a spanning tree on its vertices costs at most $1,2,4$ edges for sizes $4,5,6$. Any remaining quadrangle would already have belonged to the union. Now $\sum_{x\in T}(\deg_{\rm cut}x-1)\le\sum_{x\in T}C(\deg_{\rm cut}x)\le C(w)$ in the remaining graph. This proves the additional cut bound, including the empty-union case.

Only $(7,8,16)$ passes, with $I=\{4,5,6,7,8\}$ and $l=5$ in my run. Mantel equality gives $K_{4,4}$. Two marks, including repeated marks, can be included at every order 4–8. Paths on 2–5 vertices between attachments are therefore forbidden. The outside has girth at least six, each attachment has at least two outside neighbours, and each neighbour is a nonattachment of degree at least three there. The radius-two balls are disjoint, each with at least $1+2+4=7$ vertices, so $l\le\lfloor20/7\rfloor=2$. Even allowing two would need $b\ge38$. The Moore test at 36 edges gives $2(1+2.6+2.6^2)=20.72>20$, agreeing with $G(20,6)=35$ as a cap.

### The separate dense search at six (R8 286–301)

Given $Q_6(6)=16$, an earlier first stage-seven success must have $N=16$ or 17. Deleting adjacent degree-two vertices loses three edges and two vertices, so leaves saving at least six at $N-2<16$. This is impossible. Once stage seven is settled, any stage-eight success by 18 can be padded to 18 and must have minimum degree three by the single-deletion argument. There is no use of stage eight to establish stage seven.

Beyond excess six, $t\le5$ is impossible since $C(5)-5=5$. The possibilities are $t=6,p=0,1,2$ and $t=7,p=0,\ldots,7$. Here $p\le2t-7$ always. Use the inherited girth-six contraction lemma, requiring root girth seven for all $t=6$ and for $t=7,p\le4$. The contraction has $N+8-t$ vertices and $21+N+j-s$ edges. Only $t=7,p=0$ is the full clique. This yields $3(3+8)=33$ calls.

One deficient root is allowed in the sorted target list. Around a vertex the sum of neighbour degrees is at most $v-1$ since second levels are disjoint by girth. A zero-degree vertex cannot be a neighbour. At most one neighbour has degree one, giving $2D\le v$ or $2D<v$ if none. Taking the smallest eligible remaining degrees weakens the test. The old distances five from the completed vertex and four between new neighbours are precisely the one- and two-new-edge restrictions. Interchangeable vertices have identical targets, neighbourhoods and eligibility under the root conditions. If there are $a$ twos, at most two edges between them can meet the root and every such edge must do so. Thus $2a\le (2e-2a)+4$. The root mask intersects the endpoints of each such edge, all vertices of each newly formed 8-cycle, and complements of 6-cycles when root girth seven is required. Old simple paths exhaust new cycles. Checking the first unsatisfied vertex of an exterior subset, or adding the next vertex after all are satisfied, includes disconnected choices. In a full clique the root 7- and 8-cycle label conditions are necessary by completion even though the iff criterion starts at seven.

Only $(N,t,p)=(16,7,0),(17,7,0),(17,7,1)$ reached leaves. I get exactly $119/151$, $5939/7602$, $72/72$ graph/root counts and zero passes. The other 30 calls gave no leaves. I accept the claimed independence from the external small-order graph lists in the sense that this proof can be reproduced without them. The earlier sixth position and contraction results remain inputs.

## Fixed-rank theorem (R8 190–270)

**Statement.** For $j\ge1$ use $A=j+2$, $D=3j+2$, $L=(D+9)^D$, $K=\max(2^{20}A^3,(D+6j+2)L^2)$ and $P=\operatorname{lcm}(1,\ldots,L)$. I accept
$$H_j=k\sigma_j+1-j+a_j,\qquad Q_j=H_j+c_j$$
from $k=K$ inclusive, with nonnegative periodic rational $a_j$, nonnegative periodic integer $c_j$, $a_j+c_j\le6j$, both zero on multiples of $P$. The period is sufficient. Neither minimality nor efficient computation is needed.

**205–211.** Deleting a nonbridge decreases rank by one, pruning leaves preserves rank, and identification across components decreases vertex and component counts by one each. Isolates may be discarded. After contracting bridges, suppress degree-two vertices, treating a sole cycle as the rank-one loop. Replacing higher degrees by zero trees preserves rank. Every new circuit projects to a nonempty closed trail, and conversely contracted circuits lift along the unique tree paths. Zero edges cannot themselves cycle. At integer girth at least three no unit loop or repeated unit edge survives subdivision. Thus $T_j=H_j+j-1$ at the stated girths, and the real optimization can use the same finite cubic family, with the separate loop. The nonnegative orthant and any feasible weight bound give compact sublevels. The optimal face has a rational vertex.

The bouquet bound is $j$. Every positive edge after bridge contraction and zero expansion is a nonbridge. At rank $r\ge2$ one has length at least $\sigma_r/(3r-3)$, proving the deletion inequality. Its inverse multiplier is at least $1+1/(3r-3)$, whose cube is at least $r/(r-1)$. Induction from the loop gives $\sigma_r\ge r^{1/3}$ and in particular $\sigma_{j+1}-\sigma_j\ge1/(3j)$. Rounding up after scaling by $k+3$ costs at most $3\sigma_j+3j-3\le6j$ above $k\sigma_j$ for $j\ge2$. For the single loop the excess is three. A forest outside the clique with at most one bridge incidence cannot sustain minimum degree two, even for a singleton. Every exterior cycle has size at least $k+3$. This proves $Q_j\le k\sigma_j+6j+1-j$.

**215–222.** For $k\ge2^{20}A^3$, $n\le(j+1)k+5j+2\le Am$. At $N=0$ the saving is zero. Delete any surplus edges at the first success. With $b=\lfloor m/(2048A)\rfloor$, if all degrees were at least $b$ at order $v\ge m$, a specified included vertex can be deficient only by missing some specified $b-1$ of $b$ neighbours. Summing over the $b$ exceptions and all vertices costs $vb(m/v)=mb$. Sampling without replacement bounds each avoidance probability by $(1-(m-1)/(v-1))^{b-1}$, with zero probability if too few non-neighbours exist. The bounds $b-1\ge m/(4096A)$ and $(m-1)/(v-1)\ge1/(2A)$ give the exponent in R8. At $m=2^{20}A^3$ the exponent magnitude is $128A$, exceeding $40\log 2+6\log A$ already at $A=3$ and increasing faster. For larger $m$, $2/m<1/(8192A^2)$. Thus the probability is less than one, a contradiction. At most $Am$ deletions cost less than $Am\cdot m/(2048A)$. Peeling the residual graph leaves positive excess.

**224–234.** Maximality gives at least the residual excess to $S$. In particular $s\ge B-m^2/2048-(m-1)>B-m^2/1000>C(0.99m)$, since $m\ge2^{20}3^3$. Missing pairs within $S$ number less than $m^2/1000$. Two neighbours in $S$ would force either an excess increase or order $m$. Thus the contraction is simple. A cycle with $\ell<d$ outside vertices supplies equal excess and larger order off the root, or one extra unit of excess through the root. For $d\le\ell\le m/2$ the requested size $m-\ell$ lies between $m/2$ and $t$. At any intermediate size $i$ a tight vertex has actual degree at most two, so accounts for at least $i-3$ missing incidences. The number of tight vertices is at most $2m^2/(1000(i-3))$. Their neighbours and the two marks cover at most $4m^2/(1000(i-3))+2<i$. Drop an uncovered vertex, keeping the promised degrees. Repeated marks receive two credits. This gives the forbidden order and proves at least the claimed floor-girth bound, also for odd $m$.

With $R=64A^3$, rank at least $R$ gives order at least $4A\lfloor m/2\rfloor-R+1\ge2Am-2A-R+1>Am$. The contraction has $N+d$ vertices and $B-s+N+j$ edges, hence rank at least $B-s+j+1-d$. Consequently $B-s<R+d$. For $d\ge2$ we would have
$$B-s\ge(d-1)(m-2+t)/2>0.995m-1,$$
while $R+d\le m/16384+0.01m$. So $d=1$. At most $2R$ vertices meet missing edges. An exterior cycle of length at most $m-3$ needs at least three clique-side vertices, and two universal vertices suffice among them. A root cycle of length at most $m-2$ also needs at least three since one cycle vertex is the root. At size three distinct marks receive their respective credits and are adjacent to the additional universal vertex. A repeated mark can be joined to two others universal in $S$. For larger sets take two universal vertices outside the marks and fill. The resulting bounds are exterior girth at least $m-2=k$ and root girth at least $m-1=k+1$.

**236.** Rank at least $j+1$ implies $N+1\ge k\sigma_{j+1}-j$, whereas $N+1\le k\sigma_j+6j+2-j$. The gap times $k$ is at least $k/(3j)>6j+2$, including $j=1$. At $d=1$ the exact rank is $B-s+j-1+$ the number of components. It must equal $j$, forcing $s=B$ and connectivity. The argument uses only the same order upper bound and lower bounds on edge count, so one more edge would force rank at least $j+1$. That really excludes a larger saving at the first success.

**240–248.** At $k\ge7$ the root-girth hypothesis is essential. An exterior $(k+2)$-cycle works by itself. A root $(k+1)$-cycle with different labels uses two adjacent clique vertices to complete the order. A root $(k+2)$-cycle with equal labels uses just one. Conversely at least one exterior vertex is needed. Compression preserves exterior degrees because each has at most one incidence into the clique. A forest with an edge would have two leaves, at most one of which could be the root. An isolated exterior vertex is impossible. At least three clique vertices leave at most $k-1$ exterior vertices, too few for either kind of cycle. With two clique vertices each needs an exterior incidence, with one it needs two. The compressed graph therefore has minimum degree two, as does a wholly exterior core. Rank two would require at least $\lceil3k/2\rceil-1$ vertices (theta, or two cycles joined, meeting or separate), strictly greater than $k+2$ starting at seven. At six equality explains the separate check. A minimum-degree-two graph of rank one is a single cycle. This proves the converse, including disconnected candidates. Enough labels are available for the bounded templates below.

With $W$ edges in a connected rooted witness of rank $j$, $N=W-j$. Contracting an incident edge saves a vertex and preserves girth at least $k$, since any shortened cycle lifted through the root. Conversely a bad-cycle-free optimum admits a leaf root. An admissible split saves the same unit in reverse. At equality the contraction is a minimum unrooted graph, and if the root were acyclic it could not have hidden any bad exterior cycle. Thus the bridge-or-split iff holds in the §3.2 range. Lack of a common vertex is a sufficient obstruction when there are bad cycles in every optimum. The presence of a bad cycle by itself is inconclusive.

**252–262.** An optimal rooted graph has no nonroot leaves since removing one preserves the conditions and reduces weight. After suppression the root has degree at least one, all others at least three. From $2e=2(v+j-1)\ge3v-2$ we get $v\le2j$, $e\le3j-1$. This includes a single root loop or a leaf root leading to a loop at rank one. At most $6j-2$ root incidences fit the clique, counting loop ends separately. Positive rooted lengths prevent zero identifications. The differences from $k$ are exactly $0,1,\ge3$ off-root, $1,\ge3$ through equal labels, and $\ge2$ through unequal labels. Each assignment of alternatives gives one homogeneous cone. For unrooted metrics nonnegative lengths suffice.

Including $k,u$ there are at most $D$ coordinates. Nonnegativity makes the cones pointed. Circuit rows have at most one entry of magnitude three, the others at most one, so the quoted norm bound is safe. At a ray in dimension $p$ take $p-1$ independent active equations, including equations for the span when needed. The signed minors give a nonzero integer generator of magnitude at most $(D+9)^{(p-1)/2}\le L$. Cramer's rule on a basic real optimum gives a **common** denominator at most $L$ for its coordinates and hence for the sum. A nonzero cone point normalized by coordinate sum lies in a polytope of dimension at most $D-1$. Eliminating affine dependencies gives at most $D$ rays. The zero point is harmless.

**264–268.** For rooted templates subtract $u$ from one incident edge. Every affected circuit has at least $u$ slack even for a loop, and lengths remain nonnegative. Forgetting the root gives a real metric of the same rank. Thus $V-k\sigma_j\ge0$ on each cone, also for $k=0$. At $u=1$, $V=T_j$ for the unrooted minimum and $V=Q_j+j-1$ for the rooted minimum. Both defects are bounded above by $6j$ by rounding, the clique reduction and $H_j\le Q_j$.

Coefficients on positive $u$ generators sum to at most one. Positive defect of an integral generator is at least $1/L$, so its group's coefficients sum to at most $6jL$. Counting an overlap twice only enlarges the bound. Every remaining generator has $u=0$, zero defect and positive $k$, since otherwise its nonnegative lengths sum to zero. Pick one of step $q$. From **each** remaining coefficient $\alpha$ remove $q\lfloor\alpha/q\rfloor$. The residual point is integral even if the coefficients were fractional, with $u=1$ and
$$1\le k'\le L+6jL^2+DL^2<K.$$
All removed steps sum to a multiple of $q$ and cost exactly slope times step. Copies of the picked ray give the original objective at the original $k$. Without a remaining ray the same small bound would already apply, impossible above the cutoff. Conversely each base with a suitable ray yields its whole progression at large $k$. Enumeration of integer bases with bounded defect is finite because $\sum x_e\le Kj+6j+1$. Invalid small subdivisions or label counts at the base do not matter when the final $k$ satisfies the cutoff. Every step divides $P$, and every base starts before $K$. Taking minima by residue gives periodic defects, whose difference is the integer $c_j$. On multiples of $P$ the optimal rational metric scales in multiples of $k/d\ge3$ for a common denominator $d\le L$. No circuit can have length $k+2$. A bridge proves both offsets zero.

**270.** The conversion $\nu_m(j)=m-1+Q_j(m-2)$ is right. The two range conditions must be simultaneous. A description by progressions does not by itself put the start of pure periodicity at the list's validity cutoff. Koch v4 was not supplied. I checked the comparison against T's quotation only. No step of the fixed-rank proof needs Koch's theorem.

## Does THRESHOLDS.md need correction?

**Yes. Keep the numerical table at lines 184–193.** I compared its 104 entries with the small data, the R5 status table and formulas, and the new positions in R8. The full eighth row is
$$9,9,13,13,19,21,23,26,32,34,35,41,45\quad(k=2,\ldots,14).$$
The main summary formula in lines 30–31, the continuation from 15 in lines 181–182, and the displays at 405 and 425 are consistent. Several other passages do make stronger or contradictory claims. I recommend these edits.

1. **Eighth exceptions.** In lines 415, 454 and 749 use $Q_8\ge H_8+1$ at residues 2 and 4 from 8, with equality except at $10,14$. At ten $H_8=29$ and $Q_8=32$, at fourteen $H_8=43$ and $Q_8=45$. The two discrepancies **from the residue formula** are two and one, exactly as lines 430–431 say. In the exception table split these off explicitly, and restrict the rank-eight obstruction to $k\ge8$. The $k=7$ difference of one occurs in residue 1.
2. **Positions and exact savings.** The counting rule for $0\le q<Q_8$ is unconditional given the positions. For $k\ge6$ strictness proves unit steps through **$Q_7$**, including $Q_7(13)=39$ since $Q_8(13)=41$. Thus $X(53,15)=91+39+7=137$ subject to the same inputs. Update 398–399 and 774–779 consistently. At $Q_8$ keep R5's exact-eight assertion for $k\ge24$. R8 supplies no general exact-eight assertion for $6\le k\le23$. Qualify lines 39–40, 173–176 and 198–199. F's additional 17–23 observation is separate evidence.
3. **Small jumps.** At $k=2,3,4,5$ the rebuilt $X$ values at $Q_8$ are $21,24,32,36$ at orders $12,13,18,19$. Subtracting $B+Q_8$ gives **9,9,9,8**. Thus $Q_9=Q_8$ for the first three. Line 197's example at four is correct but “one more such place” is false. Lines 102 and 785–786 should not call all ninth positions open. Keep the four within-table ties in 195–196. They do not exhaust ties with a ninth threshold.
4. **Fixed-rank theorem.** In lines 99 and 468–469 use “eventually periodic rational offsets from the rational slope, with integer difference $Q_j-H_j$.” For $j=2$ and odd large $k$, $H_2-3k/2=-1/2$. The displayed formulas and bounds in 470–476 are right. At 479 require **root cycles of length at least $k+1$**. A rooted $k$-cycle alone passes the three listed tests vacuously, yet its $k-1$ exterior vertices and three clique vertices including the labels give a forbidden core. In 481–484 use a finite union of cones after choosing alternatives, reduce coefficients on all zero-defect, zero $u$ rays, then replace discarded increments by copies of one ray.
5. **Construction and proof scope.** Lines 41–42, 418–419 and 435–460 should distinguish an unmarked metric from a labelled split. A single bad cycle does not by itself certify a repair. The marked path at 22 is an explicit reason to explain the two operations. The fourth-order integrality correction is in residue 3 mod 4, distinct from the absorption in residue 2. At 548–559 the order and edge increments for a connected rank $j$ attachment of order $v$ are $(v,v+j)$ for a bridge, **$(v-1,v+j-1)$** for identification. State the $k\ge7$ restriction, the exceptional direct checks at six and the possibility of multiple labels. The eighth witness at six uses two clique labels. Distinguish the small nominal expressions $H_j$ from actual least girth orders outside their proved ranges, e.g. $H_6(7)$ as a formula in T 447.
6. **Reduction scope.** At 594–598 closure alone does not force independent attachments for $d=1$. For $m\ge5$ a cycle of order $m-1$ and a triangle sharing just one vertex give a closed maximizing larger cycle, an adjacent pair of attachments and no $m$-core. Use the support tests. Qualify the $O(\sqrt m)$ claim at 611–613 by the small-defect range where $p=O(m)$, and the $H_7>3m$ comparison by its large $m$ range. At 619–624 masked graphs can survive. The outside test and sometimes the ball argument finish the exclusion. The hereditary class still has graphs of every order. The search excludes one target edge count. Attribute the R8 checks separately from G's R5 review.
7. **External and review status.** At 695 and 702 retain both $j$-dependent inequalities for the quoted list, with $\log_2$. The cutoff 65536 alone is insufficient uniformly in $j$. Update references to “no referee” to reflect this conditional review and flag the corrected computation. T 812–813 already warns of missing programs.

## Computation record and limitations

All work products are in `work/`. I left `materials/` unchanged. I used Python 3.13.15 with `-B` and assertions enabled, and `clang++ -O3 -std=c++17 -fno-modules` with temporary outputs under `work/`. Searches were single-threaded with at most two concurrent computational jobs and limits below 600 seconds per run. The largest hereditary call took about 120 seconds. No installation or network was used.

**What was supplied.** I copied `materials/report5_code/` into `work/`. The initial R5 verifier stopped because `materials/exact_1.md` is absent. R8-specific `witness8.py`, `metric8.py`, `hex8.cpp`, `other8.cpp`, `screen8.py`, `profile8.cpp`, `profiles8.txt`, `low8.py`, `dense8.cpp`, `six8.sh` and the referenced logs are absent as well. I cannot attest to the original source code, original profile bytes, historical execution or exact search-node ordering. In particular the R8 §2.4 `cmp` cannot be done. This is distinct from rerunning the available code and verifying the numerical conclusions.

**Recovered inputs.** `basecells.py` ran `fast5` with excess cap 99, which is vacuous for the smaller core sizes here, to compute every $X(n,m)$ for $4\le m\le8$, $m\le n\le20$. The search starts at the preceding deletion-average upper bound and descends to a found graph. A pendant vertex guarantees a gain of at least one. `extra_cells.py` excluded 42 and found 41 at $(19,9)$, excluded 44 and found 43 at $(20,9)$. `star_ref.py` separately checked both witnesses by all nine-subsets. The working `verify2.py` reads the 75 rebuilt cells plus $X(19,9)=41$. The explicit $X(20,9)=43$ is in `verify3.py`. For $r\ge10$ the earlier formulas precede any possible lookup through 20. I first used the weaker averaging fallback at $(19,9)$, then reran with the verified cell. The recorded outputs and jobs matched apart from timings. This substitutes exactly the needed bounds without assuming any new R8 threshold.

**Available R5 runs.** Full results are in `work/log/`. I ran the standard verification path, including all the R5 §6 drivers, with fresh interpreters. The certificate discovery option `--generate` is not used in R8 or needed here.

| Programs | Result |
|---|---|
| `rank5.py`, `roots5.py` | Rooted codes 1,158/12,358/123, packings 115/887/23, obstructions 21/42. Smaller vector counts 8,69,9,55,21 with zero passes. |
| `verify5.py`, `big5.py 40 699` | Stage-seven baseline counts 9,8,11,7,14,5,14. Other endpoint and jump checks clear. Last small jump $(8,53)$. Interval count 1,245,240, none open. |
| `tables5.py` with `spectra5` and `filter5` | Byte comparisons passed for profiles5, extra5, more5, dense5, caps5 with 93,1,8,2,77 rows. |
| `twelve5.py`, `thirteen5.py` | 1,6,1,3,1 branches and 8 masks. Then 82,29,2,2 branches and 19,14,2,2 masks. All 45 rows reproduced. |
| `bounds5.py`, `sparse5.py` with `filter5`, `densecheck5` and `fast5` | Baseline assertions, all above-cap lists, 20 filters and all 14 contraction calls passed. Stored counts 16,662 / 232,860 / 124,194 / 347,299 / 4,322,445 / 764,264. Final caps 40,52,63,71,89,98. |
| `eight5.py` | Cap 65, five sets, four masks with leaf counts 0/0/0/4,237 and no signatures. Residual counts 1,0,0,0,1,0,1,0. |
| `construct5.py`, `cmp`, `audit5`, `controls5.py` | Export matched. 77 rows and 693,804 subsets. 32,768 labelled graphs, 32 boundary tests, 6,469 degree lists, 55 and 2,010 positive contractions, 108 attained positions. |
| `compare_ref.py` | Repeated verify5, thirteen5, bounds5, controls5, sparse5, eight5 and twelve5 with the original three expressions. All outputs agreed after stripping only elapsed times. |

**Replacement checks.** `witness_ref.py` and `arith_ref.py` check the printed rows, subsets, threshold arithmetic and range endpoints. `metrics_ref.py` uses the supplied R5 kernel order and certificate data, `metrics_ref.cpp` generates candidates and the Python test tries the splits. `direct38.cpp` and `labels38.py` are independent of those R5 routines. The non-Heawood node counts for my scheduling at $(7,27),(10,37),(10,38)$ were 739,585 / 116,165 / 152,019,259. The differing orders make the vector totals the meaningful comparison. See `log/metrics_gen.log`, `log/metrics_test.log`, `log/direct38.log` and `log/labels38.log`. `metrics.out` and `direct38.out` retain the strings.

`screen_ref.py` adapts the corrected R5 recursion and implements the outside test. `makeprofile.py` derives `profile_ref.cpp` from `fast5.cpp` with a new masked check and signature computation. See `ref_jobs.in`, `ref_profiles.out`, `log/jobs*.json`, `log/screen_ref.log` and `log/outside.log`. `makesix.py` extends `densecheck5.cpp` to `six_ref.cpp`, run by `six_ref.py` with all 33 outputs in `log/six_ref.log`. `low_ref.py` ran the eight `fast5` exclusions and `sparse5.grow`. See `log/low*.txt` and `log/low_ref.log`. A separate degree-multiset knapsack in `star_ref.py` checked every strict improvement over averaging, 75 trials covering 95,146 degree multisets across rows. These reconstructions share some R5 code and reductions. I rely on the earlier results as specified at the start of the review.

To repeat, run one group at a time from the workspace root using the retained copies. The `low` group regenerates the hereditary searches. The `quick` group uses saved cap lists and the positive witnesses. Logs are written under `work/log/`.

~~~sh
zsh work/reproduce_ref.zsh cells
zsh work/reproduce_ref.zsh baseline
zsh work/reproduce_ref.zsh compare
zsh work/reproduce_ref.zsh metric
zsh work/reproduce_ref.zsh profiles
zsh work/reproduce_ref.zsh six
zsh work/reproduce_ref.zsh low
zsh work/reproduce_ref.zsh quick
~~~

## Summary

- Accept the positions with repairs. No numerical change to the eight-row threshold table.
- At $k=10$ save one vertex before invoking the rank-nine bound.
- Replace the $(10,38)$ certificate with 119,889 girth vectors, 4,284 reaching the split test and zero repairs.
- Accept the fixed-rank theorem in R8's form, including the root-girth hypothesis.
- Correct T's exceptional residues, jump claims, offsets and construction accounting.
- All available dependencies reran. Missing author programs were reconstructed, so the original implementation remains unaudited.
