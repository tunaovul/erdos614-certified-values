> The fifth to eighth thresholds, as GPT-6.3 Astra (OpenAI) wrote them. File names were adapted to this
> repository; the programs and logs this report names are not shipped here (see the folder README). The two
> referee reports on it are in `referees/report5_F/` and `referees/report5_G/`; §4.3 contains one wrong
> inequality, which they found and which changes no result (THRESHOLDS.md, Section 1.1).

# Erdős #614 — thresholds five through eight

- **PROVED** relative to the inputs in §1. The independent checks confirm all requested ranges of the two notes, including the jump upper bound at $k=29$.
- **PROVED.** $Q_5=H_5$ for all $k\ge8$. For $k\ge8$, $Q_6=3k-5+[k\in\{10,14\}]$.
- **PROVED.** For every $k\ge12$, $Q_7=\lceil10k/3\rceil-6+[k\text{ odd}]+[k=14]$. In particular $Q_7(12),Q_7(13),Q_7(14)$ are $34,39,42$.
- **PROVED previously.** $\sigma_1,\ldots,\sigma_9$ are due to Kennard, Wiemeler and Wilking. Section 2 independently checks the last three for use in integer problems.
- **PROVED.** For $g=6a+r\ge4$, $H_8(g)=21a+(0,6,8,12,15,20)_r-7$.
- **PROVED.** For $k=8$ and $k\ge15$, $Q_8=H_8(k)+[k\bmod6\in\{2,4\}]$. Hence there is **no** cutoff for the proposed equality. The extra unit comes from unavoidable cycles of length $k+2$.
- **PROVED.** $Q_6(6)=16$ and $Q_7(7),\ldots,Q_7(11)=20,22,25,29,32$. Section 8 closes the six remaining tests.

### Status by stage and parameter

The domain is $k\ge2$. PROVED includes finite checks relative to the inputs in §1. An OPEN entry concerns exactness even when bounds are proved. No unproved equality is used as input. No case is left at CONDITIONAL status. The symbols $H_4,\ldots,H_7$ in this table refer to the integer formulas in §1 for the indicated ranges.

| $j$ | $k$ | status | $Q_j(k)$ in increasing order or formula | proof |
|---:|---|---|---|---|
|1|all|PROVED|$k$|§1, band|
|2|2,3|PROVED|4,4|§1, table|
|2|$\ge4$|PROVED|$\lceil3k/2\rceil-1$|§1, REPORT2 (1)|
|3|2–5|PROVED|5,4,7,9|§1, table|
|3|$\ge6$|PROVED|$2k-2$|§1, REPORT2 (2) and §8 therein|
|4|2–6|PROVED|6,6,8,10,12|§1, table|
|4|$\ge7$|PROVED|$H_4$|§1, REPORT3 (14)|
|5|2–5|PROVED|7,7,9,11|§1, table|
|5|6,7|PROVED|14,16|§1, REPORT3 §8.1 and accepted $k=7$|
|5|$\ge8$|PROVED|$H_5$|§§3–5.1, REPORT3 (14)|
|6|2–5|PROVED|7,8,11,12|§1, table|
|6|6|PROVED|16|§§7.1, 8|
|6|7|PROVED|18|§1, accepted $k=7$|
|6|$\ge8$|PROVED|$3k-5+[k\in\{10,14\}]$|§§3–5.1, REPORT3 (14)|
|7|2–5|PROVED|8,8,12,13|§1, table|
|7|6|OPEN|$\ge Q_6$|§1|
|7|7–11|PROVED|20,22,25,29,32|§§3, 7–8|
|7|12,13|PROVED|34,39|§§3, 7.2–7.3|
|7|$\ge14$|PROVED|$H_7+[k=14]$|§§2–5|
|8|2–5|PROVED|9,9,13,13|§1, table|
|8|6–7, 9–14|OPEN|$\ge Q_7$|§1|
|8|8, 15–23|PROVED|$H_8+[k\bmod6\in\{2,4\}]$|§§2–3, 8–10|
|8|$\ge24$|PROVED|$H_8+[k\bmod6\in\{2,4\}]$|§§2–5|

## 1. Scope, theorem and errata

In the simple undirected complement a core is a nonempty induced subgraph with minimum degree at least two, possibly disconnected. Write $m=k+2$, $C(v)=\binom v2$, $n=m-1+N$. The saving is $X(n,m)-C(m-1)-N$, where $X$ maximizes edges avoiding an $m$-vertex core. $Q_j$ is the first $N$ giving saving at least $j$, so $Q_{j+1}\ge Q_j$. Adding leaves preserves avoidance and saving. $H_j(g)$ denotes the minimum order for girth at least $g$ and cycle rank at least $j$. Set $T_j=H_j+j-1$ for the corresponding minimum total length at connected rank $j$ with integral lengths, and use $\sigma_j$ for the minimum real length at girth one. Brackets denote indicators.

**Inputs for PROVED statements.** I use the following results without recertifying the original graph searches.

* The band theorem in `../PROOF_ALL_K.md` §§1–2 gives $X(v,r)=C(r-1)+v-r+1+[v=2r-3]$ for $r\ge4,\ r\le v\le2r-3$. This gives $Q_1$. For each table entry above take the first $n$ with $C(n)-f(n,k)-C(k+1)-(n-k-1)\ge j$ from `materials/exact_1.md` §2 and subtract $k+1$. I use the supplied cells through 20, including the additional $X(20,9)=43$ proved in REPORT2 §8.
* REPORT2 §§1–2, 7–8 with REPORT3's errata supply the second and third thresholds, the contraction, interval, growth, rank and density lemmas and the edge bounds. REPORT3 (14) supplies stages four, five and six for $k\ge7,21,28$ respectively, including saving exactly $j$ at the jump. I use its §§2–4, 6.1 and 8 for constructions, rank bounds and reductions.
* I use the accepted $Q_5(7),Q_6(7)$ from `x22_25_9/PROOF.md`. The accepted ranges from the task update and `referees/q56_small/review.md` provide comparisons, namely $Q_5=H_5$ for $k\ge14$, $Q_6=3k-5$ for $k=18$ and $k\ge20$, and $Q_7=H_7$ for $k=24,26$ and $k\ge28$. I also run the independent checks requested in the task prompt, without assuming those additional exclusions. The marked shrink argument and six stage-seven length vectors come from `q7/ep2/PROOF.md` and `q7/PROOF.md` respectively and are verified below. The known real constants are cited in §2.1. No assertion of Koch is used.

**Simultaneous threshold theorem ($J=8$, PROVED).** For $1\le j\le8$ and $k\ge k_0(j)$ the position is the expression on row $j$, with $k_0=(2,3,6,7,7,15,15,15)$. Write $k=6a+r$, $0\le r<6$, and $H_8(k)=21a+(0,6,8,12,15,20)_r-7$. For all $k\ge24$ the first eight jumps are exactly at the following values, and the saving for $0\le N\le Q_8$ is the number of listed values at most $N$.

| $j$ | $Q_j$ in this range | sufficient $k$ for this position alone |
|---:|---|---:|
|1|$k$| 2 |
|2|$\lceil3k/2\rceil-1$| 3 |
|3|$2k-2$| 6 |
|4|$\lceil9k/4\rceil-3+[k\bmod4=3]$| 7 |
|5|$\lceil8k/3\rceil-4+[k\bmod6\in\{1,3\}]$| 7 |
|6|$3k-5$| 15 |
|7|$\lceil10k/3\rceil-6+[k\text{ odd}]$| 15 |
|8|$H_8(k)+[k\bmod6\in\{2,4\}]$| 15 |

**Proof.** The first seven formulas give $H_j$ in the simultaneous range. For stages 2 and 5 the respective extra starting values 3 and 7 follow by substitution of the small cells. For stages 5–8 take the union of the ranges in the status table, proved in §§2–10 and the cited inputs. For $k\ge24$ successive positions are strictly increasing by the displayed formulas (in particular $H_7\le10k/3-13/3<7k/2-7\le H_8$). Between any two consecutive positions the earlier one supplies a lower bound by padding, and the definition of the later one gives the matching upper bound. At the last one use the second endpoint test in §5. This proves the saving assertion. The first four entries use REPORT2 (1)–(3) and REPORT3 (14) with the small cells of §1. The new results determine positions, without a claim of unit jumps at every smaller $k$.

### Errata to REPORT3 requested by referee E — PROVED

1. In §6.2 the point counts are coverage, with only 316,917, 325,054 and 337,914 interval nodes. In $[\alpha,\omega]$, use $\omega$ in the contraction cost $E-\omega$, both decrement tests for that cost, $b_0$, (15) and the bridge cap. Use $\alpha$ in the two deletion conditions, $\lfloor(E-\alpha)/\delta\rfloor$, the forced orders in $S$ and its interval test. Those choices weaken each test throughout the interval. Each decrement rules out just that value.
2. Resolve §7 at its induction steps. Order 9 uses bounds of orders at most 6 and the girth bound. At 11 the forced 6 and 7 in $U$ use table values. At 13 the $P(11,4\ldots6)$ values come from the table. None assumes its own jump.
3. In §5 the direct union bound gives $mD\rho^{D-1}$, by the probability $m/v$ of choosing a specified vertex. The second phase has $m+1$ deletions. Charge at most $D_i-1$ per deletion, so $2m(D_1-1)+(m+1)(D_2-1)\le0.204m^2$. The conclusions are unchanged.

## 2. Rank certificates — PROVED by exact computation

For an order lower bound delete cycle edges down to the target rank. Prune, identify vertices across distinct cyclic components, contract bridges and suppress degree-two vertices as in REPORT3 §3. A connected rank $j$ graph has $v=W-j+1$ when $W$ is its number of unit edges. Expand higher degrees to cubic trees with zero internal lengths. Conversely zero lengths form a forest at positive girth. Contract them, then subdivide positive integer lengths. Every resulting simple cycle lifts to a cycle, and at girth at least three the subdivision is simple. This gives the length/order correspondence, including lower bounds for disconnected graphs. If every cycle through a designated vertex has length at least $g+1$, one more vertex is required. Either an order reduction already paid for it, or set one incident unit edge to zero before suppressing. This works also for the lower bounds below.

### 2.1. Real ratios and the rank-seven rounding

The real constants $1,3/2,2,9/4,8/3,3,10/3,7/2,4$ are known by L. Kennard, M. Wiemeler and B. Wilking, arXiv:2212.08152 (JEMS 2025), Theorem 2.1. This attribution follows the task update. The proof here needs more information than the optimum ratios, including the strict gap off the Heawood graph and the weights on cycles of even integral length. We verify those facts directly.

A cubic rank $j$ kernel has $2j-2$ vertices and $3j-3$ edges. The loop, parallel-edge and triangle reductions of REPORT3 §3 save at least $g/2$ while dropping rank by one. In the triangle case delete a side of length at least $g/2$ if available, otherwise replace the triangle by the distance-preserving star. Starting at rank six with $3g$, these cases give lower bounds of $7g/2,23g/6,4g$ at ranks 7, 8, 9 respectively, using the preceding real result at each step.

For the remaining simple triangle-free kernels, `rank5.py` and `pack5.txt` give the following checks. All certificate entries are integers. The generator can leave repetitions and need not recognize every isomorphism.

| rank | rooted codes | packing rows | ratio certified by those rows | separate graph |
|---:|---:|---:|---:|---|
|7|123|23|$\ge10/3$| — |
|8|1,158|115|$\ge11/3$|Heawood, $7/2$|
|9|12,358|887|$\ge4$| — |

Here are details to audit coverage.

* Fix a shortest cycle of length $r=4,5,6$ as the initial labelled cycle. Girth seven requires at least 22 vertices by the degree-three Moore bound. Complete the vertices successively, joining to later vertices with spare degree. Exclude distances $\le r-2$ from the current vertex and distances $\le r-3$ between two new neighbours. These are exactly the two ways a new short cycle could use the new edges. Future eligible vertices with the same existing neighbourhood are interchangeable, so prefixes within each class suffice. Initial cycle vertices still to come are either already adjacent or too close while the initial cycle is being processed.
* `code` only relabels by refining vertex colours, individualizing a tied vertex when necessary. `reps` discards codes reached by rerooting an already covered graph. The exceptional girth-six graph on 14 vertices is compared explicitly with `H`, the Heawood edge list. In `cycles` take the least vertex first and fix one of the two directions by edge indices. Order the cycles lexicographically by sorted edge-index tuple, then stably by length.
* The rows are in rank order 8 (omitting Heawood), 9, 7. The first integer is $d>0$, the rest are pairs of zero-based cycle index and positive weight. The script checks each edge load at most $d$. Thus $dW\ge g\sum_C f_C$. This verification does not depend on the floating-point program used to find the rows.
* Heawood has 28 hexagons, each edge used eight times. Their sum gives $W\ge7g/2$, attained uniformly. Rank seven is attained by `R` with lengths two on edges 0 and 17 and one elsewhere, girth six and weight 20. Rank nine is attained by the 16-vertex graph with outer octagon, eight spokes and inner step-three octagon, girth six and weight 24. All these edge lists and cycle tests are in `rank5.py`.

For odd $g$ every even-length cycle contributes at least one unit of slack. The parity vectors of all cycles are precisely the binary span of the edge columns. For each rank-seven row of ratio below $7/2$ the script checks that the total packing weight on even cycles is **strictly greater than** $2d/3$ for every vector in that span. Thus the integer lower bound is $\lceil10g/3\rceil+[g\text{ odd}]$ on weight. For ratios at least $7/2$ ordinary rounding suffices for $g\ge7$ and gives at least 18 for $g=5$. The same parity check covers $g=5$ in the other rows. Attainment for every $g\ge7$ follows from §3 and `check7`, using the four additional unmarked metric rows there at $7,8,10,14$ and shortening the marked paths by one in identification constructions.

### 2.2. Integer rank eight

After discarding bridges there are at most 21 positive paths. Deleting a longest one leaves connected rank seven. Consequently $W\ge\lceil21T_7/20\rceil$. For $g=6a+r\ge6$ this gives
$$21a+(0,6,8,12,15,19)_r.$$
At $r=5$ equality would force every positive path to have length at most $W-T_7=a+1$. The expanded cubic graph can have no cycle of at most five edges since $5(a+1)<6a+5$ for $a\ge1$. It must be Heawood. Compared with all lengths $a+1$ there are two units of deficit. Every two edges occur together on a hexagon, checked by `gates`. Even concentrating the deficit on one edge would violate girth. Hence the final entry increases to 20.

At $g=5$, $T_7\ge18$ forces $W\ge19$. Equality would have all lengths at most one, with two zeroes. `gates` checks every pair on every remaining cubic graph of girth five or six and finds a cycle shorter than five. Contracting one Heawood edge attains 20. At girth four the triangle-free edge bound gives order at least eight, attained by $K_{4,4}$ minus an edge. At girth three $H_8=6$ by the complete graph bound and $K_6$ minus two edges.

For $a\ge1$ use the 21 lengths $a+\mathrm{B8}[r][i]$ in the edge order `H`, with the array printed in `rank5.py`. At $a=1$ all are nonnegative, all cycles have length at least $6+r$ and the sums are the required values. Increasing $a$ adds at least six to each cycle length. This proves the claimed formula for $H_8$.

## 3. From lengths to thresholds — PROVED

### 3.1. Attainment

For $k\ge7$ take a connected rank $j$ subdivision of girth at least $k$ without a cycle of length $k+2$. Either join it by one bridge to $K_{k+1}$ or identify an internal vertex on a specified path with a clique vertex. For identification require every cycle through that path to have length at least $k+1$. The number of new vertices is $N=W-j+1$ for the bridge and one less for identification, and the number of new edges is $N+j$. A core of rank at least two in the subdivision would require $\lceil3k/2\rceil-1>k+2$ vertices. A core using other clique vertices and meeting the outside needs at least three clique vertices and at least $k$ vertices off the clique, as in REPORT3 §2. Thus these are valid witnesses.

* Use REPORT3 §2 for stages five and six wherever it supplies the stated value. Use its §8.2 Petersen identification at $k=14$ for $N=38$.
* For $Q_6(10)\le26$ use edges $01,03,04,12,15,23,26,37,45,48,59,68,69,78,79$ on vertices 0 through 9. The corresponding lengths are $3,2,2,2,2,3,1,1,3,1,1,2,4,4,1$. Identify on $68$. Total length 32, girth ten, minimum through that edge eleven, no twelve-cycle. See `roots5.py`.
* For stage seven, `check7` in `rank5.py` verifies the six base rows from `q7/PROOF.md` §2 on `R` at $12,13,20,9,16,11$ respectively. On increasing $k$ by six add the rank-seven real witness of weight 20. On each cycle the slack starts nonnegative, increases by a nonnegative integer step and never hits two, by a divisibility test. Rows at 20 and 16 use identification on edges 5 and 0, numbered from zero. The remaining rows use a bridge.
* These are my additional stage-seven rows at $H_7+1$, with one digit per edge in `R` order. At $k=8$ contract the zero forest. A projected short cycle cannot split into two positive cycles because $2k>k+2$.

| $k$ | lengths | join | $N$ |
|---:|---|---|---:|
|7|`122221111111122221`|bridge|20|
|8|`222220220200222222`|bridge|22|
|10|`332211312221213223`|identify on edge 1|29|
|14|`423333313333113334`|identify on edge 1|42|

* For stage eight use `H` with lengths $a+\mathrm{Q8}[r][i]$ in `rank5.py` for $k=6a+r$, $a\ge4$. Use a bridge in every row. At $a=4$ the weights are positive, every hexagon has nonnegative slack different from two, and every longer cycle has slack at least three. Increasing $a$ leaves hexagon slack unchanged and increases the others. The sum is $T_8+[r\in\{2,4\}]$.

### 3.2. Why the extra unit is necessary

The case that needs more than a metric bound is a clique $S=K_{k+1}$ in an avoiding graph at $N=H_j$, with $C(k+1)+N+j$ edges. It is closed, meaning every outside vertex has at most one edge to it. Write $z$ for the contracted clique. The contraction has $H_j+1$ vertices, girth at least $k$ and every cycle through $z$ has length at least $k+1$ by REPORT3 §4.3. Its rank is at least $j$ and exactly $j$ whenever $H_{j+1}+1>H_j+1$, by the designated bound. This inequality holds in all cases considered below by the lower bounds in §2 and REPORT3. In particular the contraction is connected since its edge count is $N+j$.

Call a cycle of length $k+2$ bad. Such a cycle avoiding $z$ is forbidden. If $z$ is on no cycle, reduction to a bridgeless graph loses at least one vertex and the resulting weight must equal $T_j$. Any bad cycle there survives in the outside graph. If $z$ is cyclic, shorten an incident unit edge on a cycle to zero. The resulting weight is $T_j$ and girth is at least $k$. No positive-length bridge or pruning loss is possible, by minimality. After suppression and cubic expansion this is an optimum metric. Reversing the shortening splits a point into two vertices joined by a unit edge. Every bad cycle in the shortened graph must meet this point. An unaffected cycle survives off $z$. For these arguments, contracting zero trees is harmless on cycles of length at most $k+2$. The projected closed trail cannot decompose into two cycles of lengths at least $k$.

**Rank eight.** Let $k\ge24$ and $r=2,4$. Since $T_8=7k/2+1<11k/3$, only Heawood can occur. Let $A$ be its $28$ by $21$ hexagon incidence matrix. The slack vector $Aw-k\mathbf1$ is nonnegative with sum eight. `obstruction` in `rank5.py` performs the following small exact tests.

1. The smallest nonzero weight in the binary column span is eight, and the vectors of weight eight are precisely the columns. Since $k$ is even, any odd slack therefore forces the entire slack vector to be one column. Subtracting one unit on that edge would solve $Aw'=k\mathbf1$. A rational left inverse is explicitly computed and checked, so the unique solution is constant $k/6$, impossible integrally.
2. For even slack list every multiset of four hexagons, allowing repetitions, with slack twice the multiplicities. Write $w=a\mathbf1+v$. Multiply $r\mathbf1+\text{slack}$ by the left inverse, keep only integral vectors $v$ and check all 28 equations. There are 21 and 42 survivors for $r=2,4$ respectively. All entries of $v$ are zero or one, giving positive lengths. In each survivor the four hexagons are distinct and their vertex sets have empty intersection.

Thus four bad cycles have no common point, also excluding a point interior to a path. This proves the extra obstruction even allowing arbitrary assignments of edges back to clique vertices. In particular the formula $Q_8=H_8$ fails infinitely often once the nonclique cases are excluded.

**Smaller ranks.** The same shortening test is sharpened in `roots5.py` for the following cases. The last column counts shortened vectors for which the necessary conditions on the inverse operation pass.

| rank | $k$ | $T_j$ | integral vectors in the enumerated representatives | pass |
|---:|---:|---:|---:|---:|
|6|10|30|21|0|
|6|14|42|55|0|
|7|8|27|9|0|
|7|10|34|69|0|
|7|14|47|8|0|

Short kernel cycles are excluded by $8/3+1/2$ at rank six and $7/2$ at rank seven. The enumerator uses the last 23 packings of `pack5.txt` or the six rows of `six5.txt`. All capacities and totals are checked. Put $W=T_j$. Each edge length is at most $W-T_{j-1}$ by path deletion, with only zero lengths allowed on bridges. With packing weights $f_C$, capacity $d$ and loads $b_i$, the identity
$$dW-k\sum f_C=\sum_C f_C(w(C)-k)+\sum_i(d-b_i)w_i$$
enumerates all nonnegative integral slacks on positive-coefficient terms. Append $\sum w_i=W$, row-reduce exactly and enumerate free coordinates in the allowed box. The interval pruning on each pivot uses the sum of the separate possible minima and maxima of the remaining terms. Finally check all cycles. There is no tolerance or search cutoff.

Here are the tests on the inverse operation. A cycle through $z$ of length $k+1$ requires the two incident attachments to use the same clique vertex. Distinct endpoints would complete the outside path with two adjacent clique vertices. Length $k+2$ requires different vertices since a single common endpoint completes the path. At an interior split point the positive path must be common to all bad cycles. Shortened cycles of lengths $k$ and $k+1$ through this path would impose contradictory labels. At a branch point, coalesce the zero forest and try each nonempty proper subset of incident paths on the $z$ side of the split. Each short cycle meeting this point uses two incident paths. Its restored length increases by one exactly when one of them goes on the $z$ side. Reject a bad cycle off $z$ or a restored $k$-cycle through $z$. Impose the equalities and inequalities just described, with the inserted edge as another incidence. Take transitive closure of equalities and reject any violated inequality. The code allows arbitrarily many labels. These are necessary tests only, which suffices since no vector passes.

## 4. Exclusion method — PROVED

### 4.1. Reduction and girth

At a proposed threshold $q$, test $(N,\lambda)=(q-1,j)$, excluding $E=C(m-1)+N+\lambda$ edges. To bound the saving at $q$ also test $(q,j+1)$ after the first test. Delete surplus edges. For the first test use the earliest failure and then pad by leaves to the indicated $N$. For the second, minimum degree is at least three by the preceding test. For the first, minimum degree before padding is at least two. These follow by deleting a vertex and comparing savings. There is a core below $m$ by the girth bound (otherwise the padded graph would still have girth at least $m+1$). Choose $S$ maximizing $h=e(S)-|S|$ below $m$, then largest order $t$. Pad at an original vertex outside $S$. Put $s=e(S)$, $d=m-t$, $U=V\setminus S$, $u=N+d-1$, $b=e(U)$. Write $T$ for the $l$ vertices of $U$ attached to $S$, each of degree at least $\delta=2$ or 3 respectively.

Use REPORT3 §§4.1–4.2. The core is closed, $b+l=E-s$, and the contraction has girth at least $d+1$. All sets of order at most $m$ have excess at most $h$ by peeling. Hence $b\le L(u,m,h)$ from its (15), extending the same bound to larger sizes by deletion averaging. For $u<m$ the implementation can use the weaker $m+h$. For each order $i$ occurring in $S$, forbid $m-i$ in $U$, and conversely, by union.

The following is the shrink argument of `q7/ep2/PROOF.md` §1 with a refinement. Given zero, one or two marked vertices, preserve minimum degree two on unmarked vertices, one on two distinct marks and zero on a single mark. For the single mark the adjoining path supplies both ends. If no unmarked vertex can be dropped at size $i\ge4$, every unmarked vertex must have a neighbour tight at its required degree. Let $\mu$ be the number of marks, $x$ the tight unmarked count and $y$ the tight mark count (take $y=0$ unless $\mu=2$). Then
$$2x+y\ge i-\mu,\qquad
p=C(t)-s\ \ge\ x(i-3)+y(i-2)-C(x+y)+\lceil x/2\rceil.$$
Indeed at least $\lceil x/2\rceil$ edges among tight vertices exist because tight unmarked vertices too need a tight neighbour. Only missing pairs among tight vertices were double counted. Minimize the right side subject to these counts, $0\le y\le\mu$ and $x\le i-\mu$. For each parity of $x$ it is concave, so the first and last two candidate values suffice.

Let $r_0$ be the largest $i\le t$ admitting such a failure bound, default three. Every size from $t$ down to $r_0$ supports every allowed choice of marks by successive deletion. For $t\ge5$ REPORT2 §2.4 also gives $r_0=3$ when $p\le t-3$ and permits using 4 when $p\le2t-7$. Therefore the contraction has girth at least
$$g=\max(d+1,m-r_0+1).$$
An outside cycle or a path between two attachments on $i$ vertices with $d\le i\le m-r_0$ extends a corresponding selection of size $m-i$ to a forbidden core. Smaller ones were excluded by maximality. When $d\le2$ and $p\le2t-7$ use also girth $k$, with cycles through the contracted point of length at least $k+1$ if $p\le t-3$, as in REPORT3 §4.3. For $d=1$ the rank is at least $\lambda+p$. This is where §3.2 enters when the simple order bound leaves a clique.

### 4.2. Edge bounds used by the verifier

* `P(v,r)` uses the proved bounds of `verify3.py` through the fourth jump and the table range, then REPORT3 (14) for stages five and six within their proved ranges. Else use $\lfloor vP(v-1,r)/(v-2)\rfloor$. A successfully excluded $(N,\lambda)$ supplies the additional cap $C(r-1)+v-r+1+\lambda-1$ for $v\le r-1+N$ by padding. Only completed tests are recorded. Cached older upper bounds are still valid.
* `G(v,g)` starts with REPORT3 §6.1. For $g\ge7$ add the new order bounds. From rank nine use $T_9\ge4g$, and for $i>9$ use $T_i\ge T_{i-1}+\lceil T_{i-1}/(3i-4)\rceil$ by longest-path deletion. Excluding rank $i$ caps edges at $v+i-2$ for $v\ge1$.
* The extra average-degree Moore tests for $g=2a,2a+1$ respectively are
$$v\ge2\sum_{i=0}^{a-1}(D-1)^i,\qquad v\ge1+D\sum_{i=0}^{a-1}(D-1)^i,\quad D=2e/v.$$
For $D\ge2$ prune to minimum degree two, increasing the average. Start a nonreturning walk on a uniform directed edge, choosing each next edge uniformly except for the reverse. The directed edge remains uniform by summing incoming probabilities. The expected number of extensions of length $i$ is the expectation of the product of the $i$ successive branching factors, since each walk cancels its conditional probability. This is at least $(D-1)^i$ by arithmetic-geometric mean and convexity of $x\log(x-1)$ under degree bias as in REPORT3 §6.1. Count the two disjoint trees at an edge in the even case. In the odd case count from a uniform vertex, with first-step sum giving the factor $D$. For $D<2$ and $v\ge g$ the tests hold trivially. The code clears denominators.
* `bound(v,F)` takes the single-order caps and REPORT3 §6.1 interval bounds on each maximal run $[a,g-1]\subset F$. These are the forest bound, its $2(a-1)=g$ variant and the largest-small-core contraction bound. The last proof works also for runs of length three. It uses $C(y)+G(v-y+1,g-y)$ for a largest core of size $y<a$, or $G(v,g)$ if none.

### 4.3. Small-order recursion

These details describe `verify5.py`. The program seeks contradictions. A returned possibility need not be realizable.

**Subgraphs with excluded orders.** `cb` bounds the edges of a core of order $v$ itself avoiding orders $F$, and `general` those of an arbitrary graph. One may always fall back to `bound`. Otherwise a noncore has a vertex of degree at most one. For a core, either a degree-two deletion costs two, or every single deletion is a core and averaging applies. If $3,5,7,v-3$ are all forbidden the minimum-degree-three alternative is impossible. Indeed deleting any three-vertex path would have to leave some vertex that lost two neighbours. By triangle exclusion it must be a second common neighbour of the endpoints. At a vertex with three neighbours these second neighbours for the three pairs are distinct, since a repetition gives a $K_{2,3}$ and order five. This produces a seven-vertex core.

For each forbidden $r\ge5$ within the host, either there is girth at least $r+1$, or take a largest core below $r$ with order $t$ and edges $s$. Now all orders $t+1,\ldots,r$ are missing. The same closure, path and shrink tests apply with $m$ replaced by $r$. In a host which is itself a core, the contraction on $u+1$ vertices has a cycle, as only its contracted vertex could have degree below two. It has at least $u$ edges. For each $i$ forced in the chosen core by $s>\mathrm{cb}(t,F\cup\{i\})$, and also $i=t$, exclude all $f-i\ge3$ for forbidden $f$ outside, together with the forbidden orders themselves and the short orders below girth. Call this new set $Z$. Bound $b$ by `general(u,Z)` and $l$ by $u$. Under independence $b\ge l$ here. With independence and disjoint attachment neighbourhoods, $l\le u/2$ and $b+l\le u+\mathrm{general}(u-l,Z)$. While seeking an improvement on an incumbent upper estimate for already processed cases, it suffices to discard individual values of $l$ unable to beat it. Taking the maximum over all surviving possibilities gives a cap. Every recursive call in this calculation decreases host order.

**The main search.** `box` applies the contraction, local and interval tests. For the independence condition and for exclusion of a path on three vertices between attachments use REPORT3 §4.2, the girth bound, or the support tests below. With independence $b\le C(u)-C(l)$, and at the outermost level $b\ge(\delta-1)l$. With three-vertex paths excluded, each vertex outside $T$ sees at most one attachment and $T$ induces a matching plus isolates. Hence $b+l\le C(u-l)+u+\lfloor l/2\rfloor$, omitting the last term under independence, and $(\delta-1+[\text{independent}])l\le u$ at the outermost level. When both conditions hold, one can replace $C(u-l)$ by the forbidden-order cap on that many vertices.

A stronger independence test uses all $x$ vertices of degree two in $S$. If an attached edge is possible, all but its two marks must have a degree-two neighbour. Hence $x\ge\lfloor(t-1)/2\rfloor$ and there are at least $\max(0,\lceil(x-2)/2\rceil,2x-x(t-x))$ edges among these $x$ vertices. Delete them and bound the remainder with its forbidden orders. If no $x$ permits $s$, independence follows.

If $T$ is independent and $U$ has girth at least $g'\ge5$, contract one edge from each nonisolated attachment in $U$ and drop any isolated ones. The result is simple and has girth at least $\lceil g'/2\rceil$. A cycle lifts through stars, using at most one additional step per original inter-star edge in total, since each such edge has at most one endpoint in $T$. A parallel pair would have yielded a cycle of length at most four. Hence $b\le l+G(u-l,\lceil g'/2\rceil)$. If order four is missing in $U$, at most $l+C(u-l)$ edges go between $T$ and its complement, by counting pairs of neighbours.

The search reduces an upper bound on $l$ by eliminating individual impossible values, yielding a lower bound on $b$. Force orders in either part by the failure of the bound that additionally forbids that order. Every forced order $i$ on one side forbids $f-i$ on the other for all previously excluded $f$. Iterate, or branch on absence of $i$ versus the additional prohibitions on the other side. At the top only $m$ is initially forbidden. `recurse` repeats this procedure in the residual host with its inherited forbidden set. It takes a **largest** core below $m$ within that host, so it may add all intermediate orders up to $m$ to its forbidden set. Its excess is at most the original $h$, strictly less if its order exceeds the original $t$. No minimum degree is assumed in the residual host. If girth $m+1$ is still possible, or the depth limit is reached, return unresolved. An empty residual with zero required edges is likewise allowed.

**Exact small cores.** `spectra5.cpp` supplies tables of all profiles for $3\le t\le9$, and $t=10,11$ through 18 edges. Enumerate nonincreasing target degrees at least two of sum $2s$. Complete each vertex by adding its remaining neighbours among later vertices. Vertices with the same target and previous neighbours can be permuted, so only prefixes are needed. The subset recursion peels a deficient vertex if there is one, otherwise records a core and tries all single deletions. This lists all core orders $I$. For each unordered mark pair including repetitions, test all one- and two-vertex deletions outside the marks with degree credits supplied at the marks. Three individually removable vertices suffice for every pair at one deletion. Record the two universal support flags, and core orders of subsets containing all endpoints of pairs unsupported at one deletion. The tables use bit sets, one line per $(t,s)$, with forbidden mask zero, leaf count and distinct packed profiles. Missing table entries imply no restriction.

For $d=1$ universal one-deletion support implies independence, and two-deletion support precludes three-vertex paths between attachments. For $d=2$ the one-deletion test precludes those paths. When $d=1$, every edge inside $T$ must have an unsupported mark pair. Thus for any recorded covering core of size $i$ all nonisolated attachments in $T$ attach into that core. As in REPORT3 §7.1, either $T$ induces a matching plus isolates, or it has at most $m-i-1$ nonisolated vertices for $m-i\ge2$. Indeed if a component has at least three vertices one can select every size from two to the total nonisolated count with induced minimum degree one, by growing connected sets and adding further components. Size $m-i$ would complete the covering core. Bound the edge count accordingly. For $w=u-l$ and any forbidden order $r\ge4$ outside, there are at most $\min(lw,l+(r-3)C(w),w+(r-3)C(l))$ crossing edges between $T$ and its complement, as a $K_{2,r-2}$ gives an $r$-core. Add the bounds for the two sides and the crossing edges. When decreasing $l$ already forces an impossible edge count in the residual host, smaller $l$ need not be tested.

## 5. Finite endpoints and completion of the large ranges — PROVED

### 5.1. Finite endpoints

Use $q$ from §§1 and 3, including the extra unit at residues two and four for stage eight. At stage seven use $q=42$ for $k=14$. The following ranges specify the complete checks, with no unresolved cases **in these ranges**.

| stage | $k$ checked in `verify5.py` before the jump | also checked at the jump there | both endpoints in `big5.py` |
|---:|---|---|---|
|5|8–20| — | — |
|6|8–27| — | — |
|7|14–39|24–39|40–699|
|8|24–53|24–53|54–699|

The pre-jump tests at stage six for 10 and 14 and at stage seven for 14 include $N=H_j$. Where `verify5.py` removes a residual clique from the list, it uses exactly §3.2 and the separate `roots5.py` or `rank5.py` certificates. The smaller attempted orders outside this table are discussed separately below.

For `big5.py` start at $t=m-d$, $1\le d\le m-3$, and the full integer range $t\le s\le C(t)$. On $[\alpha,\omega]$ use $c=E-\omega$ in the contraction and as a lower bound on $b+l$. Use $p=C(t)-\alpha$ as an upper bound on missing edges in the shrink test. The weaker girth $d+1$ always applies. Where the strengthened girth $g$ is used, the contraction has rank at least $c-u$ and one can test any rank up to this, here capped at 60. For $d\le2$ and $p\le2t-7$ the program checks $u+1<H_{j+1}(k)$ using the lower bounds of §2. At $d=2$ the rank already exceeds $j$. At $d=1$ a jump test or even one missing edge gives that same contradiction. Otherwise use the designated bound, or the rank-eight obstruction when $N=H_8$ in the two exceptional residues.

For the other intervals use the deletion inequalities of REPORT3 §4.2 at $\alpha$, the upper bound $(E-\alpha)/\delta$ for independent attachments, and §4.3 above to decrease the bound $L$ on $l$ one value at a time using $c$. Apply the local bound with $h\le\omega-t$. Force orders in $S$ by $\alpha>P(t,i)$ and in $U$ by $c-L>P(u,i)$, and apply the interval caps of REPORT3 §6.1 with those same lower bounds. For the bridge cap in $U$ the excess bound is $\omega-t$. All these tests are necessary throughout the interval. Bisect at the integer midpoint unless rejected or a singleton. There are 1,245,240 interval nodes and zero unresolved singletons. No results of small-order recursion are needed by this program.

This independently confirms the lab's `q56` computation for stage five at 14–20 and stage six at 18 and 20–27, and `q7/ep2/PROOF.md` for stage seven at 24, 26 and 28–655. In particular the jump upper bounds at 24 and 29 hold too.

### 5.2. All $k>699$ — PROVED

Here is a direct extension of the sampling argument in REPORT3 §5. It treats both tests of §4.1 for $j=7,8$. Write $q$ for the proposed position, $N=q-1$ or $q$, $\lambda=j$ or $j+1$ respectively. The formulas give
$$m\ge702,\qquad N\le3.5m-11,\qquad n\le4.5m-12.$$
We have $E>2n-4$ and $n<M(m+1)$ by the degree-three Moore bound of REPORT2 §2.3, so the choice of $S$ is available. Also $4.5m<M(k)$ since this holds at $m=702$ and $M(k)$ grows by a factor at least $4/3$ per increment.

While the current order $v>2m$ delete vertices of degree below $D_1=\lfloor0.064m\rfloor$. Then for $2m\ge v\ge m$ use $D_2=\lfloor0.036m\rfloor$. If a deletion were impossible, condition on one vertex belonging to a uniform $m$-subset and fix $D$ of its neighbours. To keep at most one of them requires missing a specified $D-1$ in one of $D$ ways. The probability of any deficient vertex is thus at most
$$mD\left(\frac{v-m}{v-1}\right)^{D-1}\le mD\rho^{D-1}$$
with $\rho=7/9$ and $0.51$ respectively. Here $(v-m)/(v-1)$ increases in $v$, and the two upper endpoints $4.5m-12$ and $2m$ give the stated bounds. Sampling without replacement can only decrease the product for avoiding the specified neighbours. The bound is less than one. Indeed for $D=\lfloor cm/1000\rfloor$ it is at most $1000D(D+1)\rho^{D-1}/c$, less than one at $(c,D)=(64,44),(36,25)$ and decreasing thereafter by the ratio $\rho(D+2)/D$. A positive probability of an $m$-core contradicts avoidance.

The loss through order $m-1$ is at most
$$2.5m(D_1-1)+(m+1)(D_2-1)\le0.196m^2.$$
Even replacing $D_i-1$ by the corresponding linear expression minus one gives this inequality. Peeling vertices of degree below two from the remainder cannot decrease excess. The peeled set left at the end is nonempty by the positive lower bound below, so its excess is bounded by that of $S$. Hence $s\ge h\ge C(m-1)-0.196m^2-(m-1)>0.300m^2$ and $t>0.76m$. Indeed $0.004m^2-2.5m+2>0$ for $m\ge702$, and $s\le C(t)$. By REPORT2 §2.2, $S$ has all core orders from 3 to $\lfloor(t+3)/2\rfloor$. Continue up to $\lfloor3m/4\rfloor$ using the band theorem, since for these further orders $r$ we have $r\le t\le2r-4$ and $C(r-1)+t-r+1\le9m^2/32+m<s$.

Consequently $U$ misses every order in $[\lceil m/4\rceil,m-3]$. The union of its smaller cores has size $x<\lceil m/4\rceil$, either zero or at least three, by REPORT2 §2.1. Keeping a spanning forest inside the union costs at most $C(x)$ edges and leaves girth at least $k$. Peel $d-1$ vertices at cost at most $2(d-1)$ by the Moore bound. At order $N$ the rank is at most eight since $N<4k-8$. Thus
$$b\le C(x)+N+7+2(d-1).$$
We also have $l\le u/2$. For $d\ge3$ both independence and disjoint attachment neighbourhoods follow from maximality. For $d=1,2$ the deletion tests of REPORT3 §4.2 hold since $s>0.300m^2$, $t-\lfloor(t-1)/2\rfloor\le m/2+1$ and $t-(\lfloor(t-4)/4\rfloor+1)\le3m/4+1$.

Put $y=\max(x,d-1)<m/4$. Then
$$s\le C(m-1-y)+y+1-d.$$
For $y=d-1$ use $C(t)$. Otherwise order $m-x$ is missing in $S$ by union, and the band theorem applies since $m-x\le t\le2(m-x)-4$. In particular $C(m-1)-s-C(x)\ge y(m-y-2)$. Substitution into $E=s+b+l$ gives
$$y(m-y-2)\le 1.75m+2.5y+7-\lambda.$$
Here $2(d-1)+u/2\le 2.5y+1.75m$. At $y=2$ the left side exceeds the right side by $m/4-20+\lambda>0$. Each subsequent step up to $m/4$ increases the difference by $m-2y-5.5>0$. Hence $x=0$ and $d\le2$. Finally
$$p\le C(m-1)-s\le7+2(d-1)+u/2-\lambda\le1.75m+3\le2t-7.$$

The contraction therefore has girth at least $k$. It has at most $q+2$ vertices. For $j=7$, $q+2<7k/2-7\le H_8(k)$, and for $j=8$, $q+2<4k-8\le H_9(k)$, directly from the formulas. At $d=2$ the rank is at least $k+\lambda-1>j$. At $d=1$ it is at least $\lambda+p$. This leaves only the pre-jump clique. Its designated point requires order at least $H_j+1$, exceeding $N+1$ unless $j=8$ and $k\bmod6\in\{2,4\}$. Section 3.2 excludes exactly that remaining case. This proves both endpoints for every $k>699$, including the corrected eighth position. Leaf padding and the attainment results give the intervening plateaux asserted in §1.

## 6. Reproduction — PROVED checks and expected results

Run from the directory containing `README.md`. The full sequence takes roughly seven minutes here. Use Python 3.10 or newer for `int.bit_count` in the controls. Keep assertions enabled. Verification uses the standard library with the supplied integer certificates and profiles. Omit `--generate`. The optional search which found some of the packings is unnecessary for verification.

```sh
python3 -B work/rank5.py
python3 -B work/roots5.py
python3 -B work/verify5.py
python3 -B work/big5.py 40 699
python3 -B work/bounds5.py
```

* `rank5.py` prints packing row counts 115, 887, 23 in that order, then `residue,solutions 2 21`, `residue,solutions 4 42` and `rank checks passed`. The separate rooted code counts are 1,158, 12,358 and 123.
* `roots5.py` prints rows `n g W index vectors passes examples` for representatives surviving the packing cutoff. Sum the vector counts by $(n,g,W)$ in printed order to get 8, 69, 9, 55 and 21, with zero passes throughout. The final line starts `Marked witness checked` and lists the 15 edges from §3.1.
* `verify5.py` prints `j k N count list`. Counts are zero in the §5.1 ranges. The baseline stage-seven counts at $k=7,\ldots,13$ are $9,8,11,7,14,5,14$ before any further refinement. Jump lines end in zero, the last one being `jump 8 53 0`. Those residual lists are deliberately allowed, so a successful exit alone does not prove these seven cases.
* `big5.py` prints a progress line every 50 values and ends with `40 699 1245240 0`. The last zero counts unresolved interval singletons. The two stages start at different orders as specified in §5.1.
* `bounds5.py` prints each baseline tuple $(k,N,n,E)$ and its remaining $(t,s)$ pairs. It asserts the counts in §7 and ends with `Baseline bounds checked`.

The following commands regenerate the C++ tables in memory and compare them byte for byte with the files. Compiler outputs stay in `work/`. The last argument of a filtered invocation is a bit mask of forbidden orders. Bit $i$ means order $i$ is excluded. A filtered row is applicable only if every bit in that mask is already forbidden. `filter5.cpp` uses the same degree and prefix enumeration, rejecting a partial graph if a newly added edge is already on a cycle of forbidden order. Such a cycle supplies a core in every completion. The cycle search walks simple paths, closing at the starting vertex, up to the largest masked length. Both programs can reject triangles and quadrangles at neighbour selection when their orders are forbidden. The dense table enters §8.1. The extra filtered rows in `caps5.txt` are optional cross-checks and are not read by the exclusion searches. The baseline program uses `profiles5.txt`, `extra5.txt` and `more5.txt`.

```sh
TMPDIR="$PWD/work" clang++ -O3 -std=c++17 -fno-modules work/spectra5.cpp -o work/spectra5
TMPDIR="$PWD/work" clang++ -O3 -std=c++17 -fno-modules work/filter5.cpp -o work/filter5
python3 -B work/tables5.py
python3 -B work/twelve5.py
python3 -B work/thirteen5.py
```

Expect `profiles5 93 OK`, `extra5 1 OK`, `more5 8 OK`, `dense5 2 OK` and `caps5 77 OK`. The row headers in the last table specify which searches to perform. None of the proofs relies on a missing row being empty. This checks the results, including the full sets of support signatures. For example, `work/filter5 13 13 20 20 2336` gives `13 20 2336 14055` with no surviving signature.

The terminal-set checks give five and four lines of masks respectively, ending in `Q7(12) = 34 checked` and `Q7(13) = 39 checked`. See §§7.2–7.3 for the expected counts. The two successful compiler commands are silent. The imported `verify2.py` and `verify3.py` supply routines only. No separate runs are needed. Times are approximate wall seconds here with Python 3.13.15 and the compiler flags above. They include all subprocesses.

| command above, by file | seconds |
|---|---:|
|rank5.py|7.4|
|roots5.py|1.3|
|verify5.py|27|
|big5.py 40 699|55|
|bounds5.py|2.9|
|compile spectra5.cpp, filter5.cpp|0.6, 0.4|
|tables5.py including spectra5 and filter5|161|
|twelve5.py including filter5|2.6|
|thirteen5.py including filter5|14|

For the six exclusions of §8 compile two more programs and run their driver. These commands take about 0.2, 0.6 and 41 seconds respectively.

```sh
TMPDIR="$PWD/work" clang++ -O3 -std=c++17 -fno-modules work/densecheck5.cpp -o work/densecheck5
TMPDIR="$PWD/work" clang++ -O3 -std=c++17 -fno-modules work/fast5.cpp -o work/fast5
python3 -B work/sparse5.py
```

The compiles are silent. Expect five lines starting `above cap`, the two profiled cases and seven mask rows of §8.1, then `profiles checked`. The 14 calls `work/densecheck5 k v e switch` take about 12 seconds combined and print the counts of §8.2 with `pass 0`. The six invocations `work/fast5 m h r B` have arguments in §8.3, run in about 0.1, 0.5, 0.2, 0.6, 7.6, 1 seconds and print one row per parent order (order, lower and upper edge bounds, calls, stored graphs, neighbour sets reaching the tie test) then `excluded`. The driver sums the stored column, reports the edge caps and finishes with `Six exclusions checked`.

Run `python3 -B work/eight5.py` for §9 (54 seconds). Expect `8 23 65`, `15 47 [2488, 3384, 4824, 9832]`, then eight lines with $k,Q_8$ and the residual counts $1,0,0,0,1,0,1,0$, ending in `Additional eighth positions checked`. Its extra `work/fast5 10 3 20 33` invocation takes about 0.3 seconds and ends with `excluded`.

Finally run the independent checks of §10. The witness export and comparison take under 0.1 seconds, compilation about 0.5–1 second, the C++ audit under 0.5 seconds and the controls about 8 seconds.

```sh
python3 -B work/construct5.py > work/rebuilt5.txt
cmp work/witness5.txt work/rebuilt5.txt
TMPDIR="$PWD/work" clang++ -O3 -std=c++17 -fno-modules work/audit5.cpp -o work/audit5
work/audit5 < work/rebuilt5.txt
python3 -B work/controls5.py
```

Expect a silent comparison and compilation, then `verified 77 rows, 693804 explicit subsets`. The controls report `labelled graphs 32768 boundary tests 32`, `degree lists 6469`, `dense passes 55 2010, attained positions 108` and `Controls passed`. All subprocesses used by this driver are included in that timing. In the positive tests the status 2 from `fast5` must be accompanied by an actual `found` record. No error exit is accepted as an exclusion.

## 7. Small orders and the baseline exclusions

### 7.1. PROVED bounds before further refinements

These are closed integer intervals. The column of counts is in increasing order of $N$ over the indicated tests. Each count measures surviving $(t,s)$ pairs in the baseline proof search. Many graphs can share a pair. `bounds5.py` gives the exact pairs and asserts these counts. Only a zero is an exclusion.

| quantity | lower and upper bounds | tested $N$ | residual counts | remaining $(n,E)$ to test, paired in order |
|---|---|---|---|---|
|$Q_6(6)$|$[14,16]$|14–15|9, 14|$(21,41),(22,42)$|
|$Q_7(7)$|$[18,20]$|18–19|7, 9|$(26,53),(27,54)$|
|$Q_7(8)$|$[19,22]$|19–21|1, 5, 8|$(28,62),(29,63),(30,64)$|
|$Q_7(9)$|$[23,25]$|22–24|0, 3, 11|$(33,75),(34,76)$|
|$Q_7(10)$|$[27,29]$|26–28|0, 2, 7|$(38,89),(39,90)$|
|$Q_7(11)$|$[29,32]$|28–31|0, 5, 8, 14|$(41,102),(42,103),(43,104)$|
|$Q_7(12)$|$[33,34]$|31–33|0, 0, 5|$(46,118)$|
|$Q_7(13)$|$[36,39]$|34–38|0, 0, 2, 9, 14|$(50,134),(51,135),(52,136)$|

For $k=6$ the saving at $N=13$ is four by the supplied table and REPORT3 §8.1 constructs saving six at 16. For $k=7$ use the refereed $Q_6(7)=18$ from `x22_25_9/PROOF.md`. For the other rows start at the sixth positions established here. At that first tested order the preceding saving is at most $j-2$, so a degree-two deletion is also impossible and the test may use $\delta=3$. Later tests use $\delta=2$ with the earliest-failure argument. The upper bounds in the seventh stage all use §3.1. At $k=8,10$ the clique is removed at $H_7$ by §3.2.

### 7.2. PROVED refinement at $k=12$

**$Q_7(12)=34$.** The upper bound uses a bridge and twice the girth-six length vector on `R`, giving weight 40, order 34 and cycle lengths 12 or at least 16. For the lower bound the only missing cell is $(m,N,n,E)=(14,33,46,118)$. The following is a second exhaustive check of the unresolved branches. It needs no assumed information on the other outstanding cases.

In `verify5.solve` the optional `leaves` dictionary changes only what happens when `split` reaches a terminal unresolved branch. Record $(t,s,F_S)$ and continue searching **both** alternatives of each split. This collects all relevant possibilities for a core on $t$ vertices with $s$ edges avoiding the orders in $F_S$. The caller also requires that no uncovered branch be returned by any other part of the search. For each $(t,s)$ it suffices to test the inclusion-minimal forbidden sets, since a graph avoiding more orders also avoids fewer. The first two columns of the following table are exactly the five survivors of the baseline test.

| $t$ | $s$ | distinct terminal sets | inclusion-minimal masks | graph leaves for each mask |
|---:|---:|---:|---|---|
|12|17|1|2336|8,152|
|13|17|6|600, 2768, 3272|0, 306, 1,165|
|13|18|1|1632|15,336|
|13|19|3|336, 2336|0, 26,494|
|13|20|1|2336|14,055|

A graph leaf here has passed the degree and cycle tests. **Zero** passed the subsequent full subset test in every column entry. For example, 2336 represents orders 5, 8 and 11. Thus no eligible $S$ exists. To reproduce after compiling `filter5.cpp` in §6 run `python3 -B work/twelve5.py`. Expect the first four columns above, followed by `Q7(12) = 34 checked`. This script recomputes the branch masks, checks coverage of every terminal set, requires exactly four fields per certificate row (no passing signatures), and regenerates every row of `twelve5.txt` with the C++ executable.

### 7.3. PROVED refinement at $k=13$

**$Q_7(13)=39$.** The bridge row at 13 in §3.1 has weight 45. For the lower bound use $(m,N,n,E)=(15,38,52,136)$. The same terminal-set test as in §7.2 works with three further bounds, applied only by the optional `refine` callback in `thirteen5.py`.

1. **A bound on the outside graph by minimum degree.** Write $D(v,F)$ for `third`. Start with `general`. The graph either loses at most two edges on deletion of a vertex, giving $D(v-1,F)+2$, or has minimum degree three. For each cutoff $r\in F$ use the largest-core split from §4.3 with $r$ in place of $m$, including the girth-only alternative $G(v,r+1)$. Use local letters $t,s,u,l$ for this split and $F_1=F\cup[t+1,r]$. In the minimum-degree-three alternative we have $l\ge3t-2s$ by summing degrees on the chosen side. Write $\rho$ for the contraction edge cap, $B=D(u,Z)$ for the cap on edges entirely outside, and $Z$ for the inherited exclusions including forced complementary orders. To beat an incumbent upper estimate $M$ from earlier alternatives also requires $l\ge M+1-s-B$. If $t+2$ or $t+3$ is in $F_1$, this excludes respectively an edge or a three-vertex path between attachments by union with the chosen core. Under independence $2l\le B$ and $3l\le\rho$. With no three-vertex path $l\le\lfloor u/(2+[\text{independent}])\rfloor$ by disjoint neighbourhoods. Drop values of $l$ with
   $s+u+\mathrm{general}(u-l,Z)+[T\text{ may have edges}]\lfloor l/2\rfloor\le M.$
   If the surviving range is $L_{\min}\le l\le L_{\max}$ replace $\rho$ by $\min(\rho,B+L_{\max})$ and require $2\rho\ge3u+L_{\min}$ by the degree sum outside. As in §4.3 take the maximum of the surviving upper estimates, including the deletion and girth alternatives, then the minimum across cutoffs. Recursion is on smaller orders.
2. **An interval with one extra possible vertex of overlap.** Suppose orders $[r,g-1]$ are missing in $U$, $r\ge7$, $g=2r-3$. If at most one maximal core below $r$ exists, retaining a forest there gives $G(u,g)+C(r-2)$. Otherwise two distinct maximal cores below $r$ intersect in at most one vertex since their union has order at least $g$. Any core of size at most $r-3$ would belong to every maximal one, by union and $(r-3)+(r-1)<g$. Hence the girth is at least $r-2$. The rank-two order bound $\lceil3(r-2)/2\rceil-1>r-1$ for $r\ge7$ implies that the maximal cores are cycles. They are edge-disjoint. Deleting one edge of each kills every cycle below $g$ at cost at most $b/(r-2)$, giving $b\le\lfloor G(u,g)(r-2)/(r-3)\rfloor$. Use the larger of the two caps.
3. **Counting pairs across an independent attachment set.** Use §4.3 to establish independence. Write $a=E-s$, $w=u-l$, $c=a-l-\mathrm{general}(w,F_U)$. At least $c$ edges cross from $T$ to the other $w$ vertices. If $c>0$ require $c\le lw$. For $r\ge4$ forbidden in $U$, every two vertices on one side have at most $r-3$ common neighbours on the other. With $c=qv+y$, $0\le y<v$, the minimum sum of degree-pair counts at $v$ vertices is $P_2(c,v)=vC(q)+qy$ by balancing. Require $P_2(c,l)\le(r-3)C(w)$ and $P_2(c,w)\le(r-3)C(l)$. Use the largest remaining $l$ for the new lower bound on $b$.

These tests leave only $t=14$, with $s=18,19,20,21$. The counts of distinct terminal sets are respectively $82,29,2,2$, reducing to $19,14,2,2$ minimal masks. After compiling `filter5.cpp` as in §6 run `python3 -B work/thirteen5.py`. The four lines starting `t s branches masks` give these data and the mask lists. `thirteen5.txt` contains the complete 37 searches, with no surviving signature. The checker reproduces each line and ends with `Q7(13) = 39 checked`. By padding, this also excludes saving seven at $N=36,37$.

### 7.4. What remains after the baseline — PROVED reduction

At this stage the outstanding rows are $Q_6(6)$ and $Q_7$ for $k=7,8,9,10,11$. The $k=12,13$ rows are closed by §§7.2–7.3. In each remaining cell ask whether a simple graph on $n$ vertices with $E$ edges can avoid a core of order $k+2$. The first positive answer in increasing $N=n-k-1$ gives the true threshold. If all are negative, the upper endpoint is exact. To prove that upper endpoint it suffices by padding to exclude the **last** listed cell. The earlier cells matter for determining the first occurrence if a witness exists earlier. The surviving pairs alone supply no such witness and no disproof of the proposed formula.

The target cells for matching all six constructions are $(22,42)$, $(27,54)$, $(30,64)$, $(34,76)$, $(39,90)$ and $(43,104)$. For the first two the order bound alone need not even exclude a clique. For the next four, a useful distinction is that an order bound for a clique need not handle a core just one edge short of a clique. In either situation the test has to cover the whole range of edge counts on $S$. Section 7.1 lists every baseline count before any such further arguments.

## 8. Closing all six cases — PROVED by finite exclusion

We get $Q_6(6)=16$ and $Q_7(7),\ldots,Q_7(11)=20,22,25,29,32$ respectively. Sections 3 and 7 supply the witnesses. Here we exclude the last cells of §7.4. The small cases use minimum-degree augmentation as in the supplied notes on $X(21,9)$ and $k=7$. The new parts include a bound on degree deficits during augmentation and an edge bound from deleting stars. All six searches are in `sparse5.py` and the two C++ programs described below.

### 8.1. Bounding the maximum excess

Use the original outer choice of $S$ from §4.1, with any necessary padding, taking $\delta=2$. Here is the complete list of surviving pairs **above** the proposed cap $h_*$ on $s-t$, before handling the dense exceptions.

| $k$ | $m$ | $h_*$ | $(t,s)$ above cap |
|---:|---:|---:|---|
|6|8|3|$(6,15),(7,17\ldots21)$|
|7|9|4|$(8,28)$|
|8|10|3|$(9,36)$|
|9|11|3|none|
|10|12|4|$(11,55)$|
|11|13|3|none after the refinement below|

Use §7.1 for the first five rows, with two extra tests at $k=9$. Add `dense5.txt` for $t=10,\ s=30,31$ and apply `third` from §7.3 to both $U$ and $U\setminus T$ in the profiled cases of §4.3. This is the optional `hostcap` argument. At $k=8,10$ the remaining clique is exactly the case excluded by §3.2.

At $k=11$ repeat the terminal-set recording of §7.2 using only $b\le\mathrm{third}(u,F_U)$ as the refinement. The branches with a profile that survive are $(11,13),(11,14)$. All unprofiled terminal sets above the cap have $t=12$. The counts and masks are as follows.

|$s$|terminal sets|minimal masks|
|---:|---:|---|
|22|4|128|
|21|4|128|
|20|5|128|
|19|1|1664|
|18|4|160, 608, 1984|
|17|3|160, 608|
|16|21|144, 168, 200, 224, 296, 328, 352, 416, 584, 608, 1928|

Regenerate all 20 filtered rows. For each surviving signature let $Z=\{13\}\cup\{13-i:i\in I,\ 13-i\ge3\}$ denote the forbidden orders in $U$, with the inequality restricting the differences taken. Try every $l$ from 31 down to zero. Use $b=104-s-l$, $w=31-l$. Bound $b$ by `third` or by 46 if $7,\ldots,10$ are missing, by §7.3(2) with $G(31,11)=36$. Bound both sides of the cut $T,U\setminus T$ by `third` with their orders and $Z$. Apply the independence, matching, disjoint neighbourhood and covering-core rules of §4.3. If the two edge caps leave $c>0$ required across the cut, apply §7.3(3) with the least $r\ge4$ in $Z$. The two common-neighbour bounds work without independence since extra edges preserve cores. No signature permits a value of $l$. This proves the last row.

### 8.2. The two smaller dense cases

Return to the **unpadded** earliest failure. Its possible $N$ are 14,15 for $k=6$ and 18,19 for $k=7$. Padding preserved $S$ and every edge in it. At $k=6$, $t=7$, put $p=21-s=0,\ldots,4$. Contract to a graph with $N+1$ vertices and $N+6+p$ edges. At $t=6$ contract the complete core to get $N+2$ vertices and $N+12$ edges. At $k=7$ the clique gives $N+1$ vertices and $N+7$ edges. In every case girth is at least $k$ and cycles through the contracted vertex $z$ have length at least $k+1$. Every other vertex still has degree at least two by closure and minimality.

`densecheck5.cpp` enumerates these contractions. Its arguments are $k,v,e$ and a switch (zero only for the complete $(m-1)$-core). Nonincreasing degrees sum to $2e$ with only the last allowed below two. If the largest degree is $D$, the first two levels from it require at least $2D$ vertices, $2D+1$ when all degrees are at least two, by girth. Among unfinished vertices with positive demand choose one and add all its remaining neighbours. Test distances to that vertex and between chosen neighbours as in §2.1. Future candidates of equal target and identical current neighbourhoods can be interchanged. The search also drops a branch if any unfinished vertex has fewer eligible neighbours than its demand.

Try every $z$, requiring that it be the low-degree vertex if one exists. For each neighbour, within distance $k-2$ in the graph minus $z$ there can be no second neighbour of $z$. Search for an $m$-core off $z$ by requiring two neighbours at each selected vertex. At the first unsatisfied vertex branch on the first additional neighbour kept, excluding earlier options. With no deficit and room left, branch on the first further vertex kept, allowing disconnected cores. Finding such a core rules out $z$. For the complete $(m-1)$-core only, impose the necessary equal and unequal clique labels of §3.2 by enumerating simple paths between neighbours. The path counter starts at one for the edge out of $z$ and omits the closing edge. Thus counts $k,k+1$ give equality and inequality respectively.

The table counts graph leaves and choices of $z$ passing the degree and distance tests, before testing off-root cores and labels. Lists for $t=7,k=6$ are in increasing $p$. No choice passes the remaining tests.

|$k,t,N$|graph leaves|eligible roots|
|---|---|---|
|6,7,14|3822,291,19,0,0|3294,210,18,0,0|
|6,7,15|79978,9214,612,13,0|96113,7233,430,0,0|
|6,6,14 and 15|0,0|0,0|
|7,8,18 and 19|1502,111071|0,58494|

This finishes the proof that the padded graph in each case must have $h\le h_*$.

### 8.3. A hereditary search at orders 19 and 20

Let $\mathcal A$ consist of graphs avoiding order $m$ in which every core of order less than $m$ has excess at most $h_*$. Both conditions persist on deleting vertices or edges. For each row below, `fast5.cpp` rules out **exactly** $B$ edges at order $r$ in $\mathcal A$, hence also larger counts by edge deletion. The last two columns are for §8.4.

| $m$ | $h_*$ | $r$ | $B$ | total stored graphs | final cap $M(n)$ | required $E$ |
|---:|---:|---:|---:|---:|---:|---:|
|8|3|19|33|16,662|40|42|
|9|4|20|33|232,860|52|54|
|10|3|20|34|124,194|63|64|
|11|3|20|32|347,299|71|76|
|12|4|20|32|4,322,445|89|90|
|13|3|20|31|764,264|98|104|

**Coverage.** In any target graph delete a vertex of minimum degree, breaking ties by smallest sum of its neighbours' degrees. Repeat to the empty graph. For the number of edges at order $i$ the upper envelope $U_i$ is the minimum of $B,C(i)$ and, when $i\le m$, $i+h_*$ by peeling. The lower envelope is $L_r=B,\ L_{i-1}=L_i-\lfloor2L_i/i\rfloor$ by minimum degree and monotonicity of the right side in $L_i$ for $i\ge2$. Set $L_0=0$.

Reverse these deletions. Suppose the current order is $i-1$ with $e$ edges. Try every new degree $b$ with $L_i\le e+b\le U_i$ and $0\le b\le\min(i-1,\lfloor2U_i/i\rfloor)$. Old degrees must all be at least $b-1$ and each vertex of degree $b-1$ must be joined. Try all such neighbour sets. In each remaining list, vertices whose neighbourhoods agree apart from each other are interchangeable, since transposing them preserves the graph. Test the tie rule in the child. These steps retain the reverse of at least one deletion sequence up to isomorphism.

The test `bad` need only find violations containing the newest vertex, as the parent already passed. Peel deficient vertices. At a surviving core of size at most $m$, test its order and excess directly. A smaller core inside it cannot have greater excess since each added vertex has at least two incident edges in the larger core, and each new edge is counted at most twice. Above $m$, branch by deleting one more vertex other than the newest, in increasing label order for the voluntary deletions. For any sought violating subset, peelings preserve it and one can always voluntarily drop the least remaining vertex outside it. This proves coverage even for disconnected graphs. A graph key is the complete upper triangle after a permutation. The refinement, hashing of neighbourhood colours and limited individualizations only select permutations. Identical keys certify isomorphism regardless of collisions among the colours.

**Degree deficits.** To speed up the search, track $z_j=\sum_x(j-\deg x)_+$, initially computed from the current degree histogram. In a forward extension of degree $b$ we must have $z_b\le b$. Adding $b$ edges reduces the old vertices' deficit at $j$ by at most $b$ and leaves at least $z_{j-1}$, since each vertex gains at most one. The new vertex contributes $(j-b)_+$. Thus
$$z'_j\ \ge\ \max(z_j-b,z_{j-1})+(j-b)_+.$$
Starting at the current graph simulate the remaining orders $i$ using the **largest** $b\le \min(i-1,\lfloor2U_i/i\rfloor)$ with simulated $z_b\le b$, and replace the deficits by the right side simultaneously. Inductively these are lower bounds on actual deficits and the chosen $b$ is an upper bound on the actual extension degree. Indeed the right side increases with the deficits and decreases with $b$. It suffices at current order $v$ to store through $\min(r,\lfloor2B/(v+1)\rfloor)$ since no later degree can exceed it. Discard if even the sum of simulated additions leaves fewer than $B$ edges. This bound does not require the simulated degrees to be realizable.

### 8.4. From the small search to the target order

Set $M(r)=B-1$. At each $v=r+1,\ldots,n$ start with $e=\lfloor vM(v-1)/(v-2)\rfloor$ by averaging deletions. Decrease $e$ only after refuting that edge count, stopping at the first count retained. This gives the cap $M(v)$.

Minimum degree must be at least $d=e-M(v-1)$. For a vertex of degree $a$ with $i$ neighbours of degree $d$, deleting that vertex and these neighbours costs at most $a+(d-1)i$. Each edge to the centre has already been counted. Thus if
$$a+(d-1)i<e-M(v-i-1),\qquad 1\le i\le\min(a,v-r-1),$$
there are fewer than $i$ such neighbours. Write $s_a$ for the resulting cap, initially $a$. If $n_d$ vertices have degree $d$, their total appearances in neighbourhoods equal $dn_d$. In particular
$$\sum_x(s_{\deg x}-d[\deg x=d])\ge0.$$
Maximize the left side over all degree lists of length $v$, sum $2e$, entries in $[d,v-1]$. The recursion `F` takes one degree $a$ at a time, deducting $a-d$ from the remaining surplus $2e-dv$. Empty lists require zero surplus. The infeasibility sentinel $-100000$ dominates any possible finite contribution here. Reject only for negative maximum. If $2e\ge(d+1)v$ the program can simply retain $e$. The last two columns of §8.3 now give a contradiction in all six cases. This completes the proof by leaf padding.

## 9. A smaller eighth-stage cutoff — PROVED

In fact the formula
$$Q_8(k)=H_8(k)+[k\bmod6\in\{2,4\}]$$
holds at $k=8$ and throughout $k\ge15$. The additional calculations below concern positions only.

**Witnesses.** At 8 and 15–23 use the same row $a+\mathrm{Q8}[r]$ as in §3.1, with one exception. At 22 the bridge row contains a 24-cycle on edges $1,2,6,7,9,10,15,17$. Increase the length on edge 1 by one and use identification on that path. The order cost of the increase is exactly offset by identification. At 8 contract the zero forest. Section 10 checks every row, including the identification.

**Obstruction.** In §3.2 the proof for $r=2,4$ actually works from $k=8$ in these residues. Indeed $7k/2+1<11k/3$ for $k>6$, $4k-8>H_8(k)$, and `obstruction` checks the stronger bound $0\le v_i\le1$ in both lists of solutions. Thus even with $a=1$ every length of an optimum metric is positive. This applies to the optimum in the exclusion, irrespective of zeroes allowed in the larger witness.

**Additional checks.** Run `eight5.py` in a fresh interpreter. No newly proved upper bound is inserted into `P` for this check.

* At 8 test $(n,E)=(31,66)$, $N=22$. Since $Q_7(8)=22$, a vertex of degree at most two would leave saving at least seven at 21. Use $\delta=3$ and the two `hostcap` tests of §8.1. Only the clique survives above $h_*=3$. Exclude it by the strengthened obstruction. The §8.3 search at $(m,h_*,r,B)=(10,3,20,33)$ gives $M(20)=32$, hence $M(31)=65$ by §8.4.
* At 15 test $N=46$. Collect terminal sets with the same refinement as at 11 in §8.1. There are no other surviving branches. Only $(t,s)=(16,22)$ occurs, with five sets and minimal masks 2488, 3384, 4824, 9832. The four calls to `filter5` give 0, 0, 0, 4237 graph leaves respectively, all with empty signature lists. Only emptiness matters here. At order 16 the packed order fields need not be decoded.
* For $k=16,\ldots,23$ the ordinary test of §4 at $N=Q_8-1$ leaves only a clique at 16, 20 and 22 and nothing at the other five parameters. Each such clique is impossible by the obstruction. Together with §5 this proves the claim.

## 10. Attempts to falsify the bounds

### 10.1. Independent construction check — PROVED

`construct5.py` exports 77 descriptions to `witness5.txt`. The verifier `audit5.cpp` reads only those data and uses no project headers, Python routines, cycle lists or search certificates. Each row gives type, rank, base $k$, period, identification index ($-1$ for no identification), path count and one quadruple per path (endpoints, base length, increment). Use vertex 0 for the outside end of a bridge and the first interior vertex of the specified path for identification. Rows include the stage-four through stage-eight constructions used here, the supplemental unmarked metrics, the three real-ratio witnesses and the two explicit $k=6$ graphs of REPORT3 §8.1.

* Type D lists ordinary edges. Check simplicity and counts, then test every $(k+2)$-set directly for minimum degree, 693,804 tests in all.
* For types M and Q check the connected rank, sum of lengths, order and increments. Zeroes at the base must form a forest. For metric rows M enumerate all nonempty subsets of original edges with no vertex of degree one. Such a set contains a cycle and every cycle is included among the tests. Its base weight must reach the claimed girth and its weight increment must reach the period. This works also for zeroes that later become positive.
* For threshold rows Q contract constant zeroes, check simplicity after subdivision and split the identification path into two paths at the junction when applicable. A selected internal vertex needs both path neighbours. Thus every core is represented by a subset of whole paths, including length-one edges when both ends are selected. The verifier enumerates **all** nonempty path subsets in Gray code order. It counts vertices as the number of distinct endpoints plus the total number of interiors. If no used endpoint has degree one, the count may never equal $k+2$. The difference is affine along the progression. Test the initial value and exclude a nonnegative integer root by division. This checks disconnected cores too.
* When there are additional clique vertices, at least three clique vertices are required, since only one can use outside edges. Allow the junction to have degree one among paths. Require at least $k$ vertices off the clique, subtracting the identified junction when present. Require also that their count grows by at least the period. This precludes all mixed cores of the forbidden size. The clique alone is too small. With a bridge, $W-j+1$ new vertices and $W+1$ new edges give saving $j$. Identification subtracts one from both counts.

For continuing rows the claimed orders are affine on the periods used (4 for stage four, 6 for five, 5 for six, 6 for seven and eight). The exceptional base values are checked individually. This independently checks the defining property without needing to infer avoidance just from a list of short cycles.

### 10.2. Controls on the exclusions — PROVED test results

I attempted to produce false exclusions in four ways. These are diagnostics, separate from the coverage arguments.

1. Enumerate all 32,768 labelled graphs on six vertices directly from their edge bits. Find cores by a full subset loop. Test the general and core caps on the actual missing orders, and all marked pairs of every six-vertex core against the shrink prediction. For $4\le m\le7$, $0\le h_*\le3$ compare `fast5` with the true maximum in its hereditary class, both at the maximum and one higher. All 32 boundary decisions agree.
2. Independently enumerate sorted degree lists for the edge counts rejected beyond averaging in §8.4 and §9. Recalculate every possible star size by testing all smaller sizes. All 6,469 lists violate the necessary incidence inequality. This checks the dynamic program even at the two one-edge margins in §8.3.
3. Reduce the required edge count in the contraction searches $(6,15,20,0)$ and $(7,19,25,0)$ by one. The numbers passing rise from zero to 55 and 2010 respectively. A pass is only a necessary-condition survivor.
4. Test the actual attained order instead of one less, requiring the full clique to survive `solve`. This exercises the unmodified rules for the first pair considered, $(m-1,C(m-1))$. The option `first_only` returns immediately upon finding a survivor and is never used in an exclusion. All 108 controls pass, at stages five through eight on $7$–$20$, $7$–$27$, $7$–$39$ and $\{8\}\cup[15,53]$ respectively.

These checks would not detect every error in a reduction. In particular the earlier input tables remain assumptions of this report.

## Summary

* Relative to §1, all positions through stage six are proved for $k\ge2$.
* The six requested small positions are $Q_6(6)=16$ and $Q_7(7\ldots11)=(20,22,25,29,32)$.
* The first eight formulas hold simultaneously for $k\ge15$, with saving determined through $Q_8$ inclusive for $k\ge24$.
* The eighth position exceeds $H_8$ by one exactly in residues 2 and 4 modulo 6 in this simultaneous range.
* The real constants are known. The integer obstruction comes from cycles of length $k+2$.
* Open here are $Q_7(6)$ and $Q_8$ at $6,7,9,\ldots,14$.
