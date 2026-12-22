# Ninth threshold

**PROVED with COMPUTED finite certificates.** For every $k\ge3200$,
$$\boxed{Q_9(k)=4k-8}.$$
The saving is exactly 9 for $4k-8\le q\le4k$, so $f(n,k)=F-9$ throughout that interval. Both the integer correction to $4k$ in total length and the further threshold correction vanish (period one). The key is an 11-dimensional family of optima. One integral direction moves all its tight cycles by one, even when $k$ is odd. The explicit construction below uses two theta graphs joined by a matching.

**PROVED with COMPUTED finite exclusions.** For $17\le k\le23$, the saving at $Q_8(k)$ is exactly 8. This is independent of the asserted locations of the earlier thresholds.

All code and output files named here are in `work/`. Run scripts from the parent folder using `python3 -I` with assertions enabled. No external theorem is needed.

## Reduction — PROVED

Write $m=k+2$, $B=\binom{m-1}2$. A core is a nonempty set inducing minimum degree at least two. On $m$ vertices complementary degrees sum to $k+1$. Taking complements changes the problem to maximizing edges in a simple graph with no core of order $m$. The saving at $n=m-1+q$ is this maximum minus $B+q$, by subtraction. Adding a pendant vertex preserves avoidance, so the saving is nondecreasing. It is zero at $q=0$.

Let $T_r(k)$ denote the least total integral length for connected cycle rank $r$ and girth at least $k$. Use nonnegative lengths, testing simple circuits, including loops and pairs of parallel edges. Use the same definition over the reals with girth 1 for $\sigma_r$. The next reduction adapts REPORT8 §3 with a different cutoff.

**PROVED.** If $k\ge 3200$, $1\le q\le 4k$ and saving at least 9 is possible, then $q\ge T_9(k)-8$, assuming $\sigma_9\ge4$. Saving 10 is impossible in this range.

For rank at least $r$ and girth at least $k\ge 3$ the order is at least $T_r(k)-r+1$. Delete nonbridges until the rank is $r$ (rank is edges minus vertices plus components), remove isolated vertices and prune leaves. Identify components at one point, contract bridges, suppress degree two by summing along paths and expand higher degrees by zero trees into cubic vertices. For rank one keep a loop. Before suppression the connected edge count is order plus $r-1$. The operations introduce no shorter circuits. In particular a circuit on expansion projects to a nonempty closed trail, which contains a circuit. Conversely zero edges form a forest, and each simple circuit after contraction lifts to a simple circuit by the unique paths in the distinct visited trees. After subdivision this gives a simple graph by girth, of order equal to weight minus $r-1$. The same reductions work for real total length. A cubic kernel has $2r-2$ vertices and $3r-3$ edges by summing degrees. The minimum exists since there are finitely many kernels at fixed rank, and one can restrict to the compact sublevel of a feasible bouquet cost. All positive edges can be taken to be nonbridges. Deleting a longest one gives
$$\sigma_{r-1}\le(1-1/(3r-3))\sigma_r.$$
In particular $\sigma_r\ge r^{1/3}$ starting from 1 and cubing $1+1/(3r-3)$. More generally the ratio $\sigma_r/r^{1/3}$ is nondecreasing by the same calculation. Also $\sigma_{10}\ge108/26$ under the stated assumption.

Take exactly $B+q+j$ complement edges for $j=9$ or 10 by deletion. Since $n\le 5m$, while order $v\ge m$ we can delete a vertex of degree less than $b=\lceil 8\log m\rceil$ (natural logarithm). Otherwise, in a uniform $m$-set the expected number with at most one selected neighbour is at most
$$mb(1-(m-1)/(v-1))^{b-1}\le mb(0.81)^{b-1}<1.$$
Condition on inclusion, choose $b$ neighbours and allow any one exception when requiring the rest absent. For the last bound, $0.81<\exp(-1/5)$ gives the upper bound $\exp(1/5)(8\log m+1)m^{-3/5}$, below one at 3200 and decreasing thereafter. Delete down to order $m-1$, losing at most $4mb$ edges. Peel degree at most one without decreasing edges minus vertices. This leaves a core since excess is positive.

In the original graph take a core $S$ below order $m$ maximizing excess, then order. Write $s=e(S), t=|S|, d=m-t$. Thus $s\ge B-4mb-(m-1)>B-m^2/12$, since $32\log m+5<m/12$ at 3200 and thereafter by differentiation. Thus $t>0.90m$. Outside vertices each have at most one neighbour inside by adjoining one. Contract $S$ to $z$, discarding its internal edges. A simple cycle using $\ell$ outside vertices cannot have $\ell<d$, by adjoining them (a root cycle adds $\ell+1$ edges, an exterior one at least $\ell$). Nor can $d\le\ell\le 2m/5$. Shrink $S$ to size $m-\ell$, keeping the two marks of a root cycle, if present, with one degree credit per occurrence, even when coincident. Maintain degree at least two counting credits. At each size $i>m-\ell$, at most $2(m^2/12)/(i-3)$ vertices can be tight (credited degree two), by counting missing pairs. Their neighbours number at most twice that bound, less than $i-2$ because $i>3m/5$. Drop an unmarked vertex outside those neighbours. Joining the remaining set to the cycle's exterior vertices gives the forbidden core.

The contracted graph has order $q+d\le 5m$ and girth at least $\lfloor 2m/5\rfloor$. As $\sigma_{400}\ge4(400/9)^{1/3}>14$, rank at least 400 would require order at least $14\lfloor 2m/5\rfloor-399>5m$. Rank is at least $B-s+j+1-d$. As $B-\binom t2=(d-1)(m-2+t)/2$, this forces $d=1$, $B-s<400$. In particular $S$ has at least four universal vertices. Now all cycles using up to $m-3$ outside vertices are impossible. Complete them with $m-\ell$ vertices in $S$ including two universal vertices besides any marks. At size three with distinct marks use one extra universal vertex, since each mark has a credit. Thus girth is at least $k$ and root cycles have length at least $k+1$. Rank 10 would require $q+1\ge 108k/26-9$, impossible. So $s=B$, $j=9$ and the contraction is connected of rank 9. Contract one edge incident to $z$. Girth stays at least $k$ since only cycles through $z$ can shorten, and contraction preserves rank. This gives $q\ge T_9(k)-8$.

**PROVED (bridge).** A connected rank-$r$ graph $D$ of girth at least $k\ge7$ without a $(k+2)$-cycle gives $Q_r(k)\le |D|$ by a single bridge to $K_{k+1}$. The edge increment is $|D|+r-1+1$. Any mixed core needs a cycle outside (a forest with just one possible extra incidence cannot work) and at least three clique vertices. A core entirely in $D$ of order $m$ would have to be one simple cycle. Indeed rank at least two needs $\lceil 3k/2\rceil-1$ vertices by the preceding longest-edge bound for $r=2$, and total rank one with minimum degree two forces connectedness and degree two throughout.

## Small circuits — PROVED

Here and below we normalize girth to 1 for the real problem. A theta graph consists of three internally disjoint paths with the same two endpoints. We will certify the successive lower bounds
$$1,\quad 3/2,\quad 2,\quad 9/4,\quad 8/3,\quad 3,\quad 10/3,\quad 7/2,\quad 4.$$
For rank two use the longest-edge inequality. At any subsequent step a loop costs at least 1 above the preceding bound. A parallel pair costs at least $1/2$ by deleting the longer member. In a simple cubic graph with a triangle, let the lengths be $a,b,c$. Replace it by a star with the same pairwise distances on its three corners. The three distances are $\min(a,b+c)$ and its permutations, and the arm lengths are half the sums of the two adjacent distances minus half the opposite distance. They are nonnegative. Suppress the bivalent corners. Each new circuit using the star lifts by a shortest arc between two distinct corners, giving a single simple circuit. Even if the two outside neighbours coincide, the circuit in the suppressed graph is then a parallel pair. Its lift closes at that single outside vertex without repeating any other vertex. The cost drops by at least $(a+b+c)/2\ge1/2$ and the rank drops by one. These arguments suffice through rank three, since four cubic simple vertices force a triangle. For ranks four through seven and nine the remaining cases are the triangle-free simple graphs, treated below.

Rank eight follows from rank seven by the longest-edge bound. At equality there are no positive bridges, since contracting them saves cost. In fact every one of the 21 edges has length $1/6$ by the same deletion bound, so ordinary girth is at least six. Such a cubic graph on 14 vertices is the Heawood graph. To see it, grow two binary trees of depth two from the ends of any edge, avoiding that edge. They exhaust the vertices without collisions by girth. Each of the four leaves on one side joins only leaves opposite, one in each sibling pair. These cross edges give a single 8-cycle, since the simple 2-regular bipartite graph has no 4-cycle. Sibling leaves have disjoint neighbourhoods and are forced to be opposite on this cycle. This specifies the graph up to isomorphism. Conversely this construction has girth six (it is bipartite and sibling leaves have no common cross neighbour).

At rank nine, equality with a parallel pair would require both lengths $1/2$. Suppressing the ends after deletion gives a rank-eight cubic graph with an edge of length at least $1/2$, impossible. Here the third edges at the ends lead out of the pair since the graph is connected on 16 vertices. A triangle at equality has perimeter 1, no side longer than $1/2$, and star arms summing to $1/2$. All three extended arms have length $1/6$ after suppression. Hence the three spokes out of the triangle are zero, the sides $1/3$. This works at any Heawood vertex by the star distances, and the tree description with any designated central edge proves vertex transitivity. Integral equality in this case requires and suffices that $6\mid k$.

## Kernel enumeration — PROVED method, COMPUTED lists

Run `python3 -I work/graphs.py 6 8 10 12 14 16`. The outputs are `g6.txt` through `g16.txt` (even orders in work/), counts in `graphs.out` (last order run separately). Counts are 1, 2, 6, 22, 110, 792. Each consecutive pair of hexadecimal digits is one edge with zero-based labels. Reference numbers below count lines from 1 unless otherwise specified.

Compare labellings by the list of sorted neighbour triples, minimized lexicographically. A minimum labelling introduces new vertices in consecutive order as the rows are scanned, since any gap can be closed by a swap improving the first affected triple. Start with vertex zero. When completing row $i$, choose any eligible subset of later already introduced vertices and fill with fresh ones. Existing unprocessed vertices have no edges between them yet. Excluding full vertices and common neighbours of the current vertex exactly enforces the degree and triangle tests. Running out of rows before all vertices are introduced violates connectedness.

For pruning, try starting the labelling at other or the same vertices and recursively order all fresh neighbours in every permutation, using only rows with all three neighbours known. A strict improvement of the completed prefix can never be reversed. At the end every start is tested and the search includes the minimum labelling, hence only the minimum adjacency list remains per isomorphism class. The generation choices are determined by that list. Intermediate pruning cannot discard it.

## Real optima — COMPUTED certificates and PROVED implications

Run `python3 -I work/pack.py 6 8 10 12 16`. Results in `pack.out` and `pN.txt` for the five orders N. The latter files in graph order have denominator $d$, edge numerators $x_e$ in graph order, then a colon and nonzero circuit coefficients $a_C$ as index=value. Circuits are sorted by size then lexicographically by sorted edge indices, both indices starting at zero. The routine walks from each least vertex along unused vertices larger than it, closing only back to the start and choosing the direction by first and last edge. This enumerates precisely simple circuits once.

The optimizer uses integer dictionary pivots, starting with a subset of circuits, adding violated ones and restarting in a different order if needed. Only certificate verification is needed for the proof. The checks on every row are
$$d>0,\quad x,a\ge0,\quad x(C)\ge d,\quad b_e=\sum_{C\ni e}a_C\le d,\quad \sum x=\sum a.$$
Thus $x/d$ attains the lower bound $\sum a/d$ obtained by adding weighted cycle inequalities. The minima by order are $9/4,8/3,3,10/3,4$. Combined with the local reductions this proves the lower bounds used above. At order 16 exactly 23 kernels attain 4, with next value $73/18$. The 23 lines in `pack.out` give graph number, reduced common denominator and length numerators for one optimum each. In particular $\sigma_9=4$.

## Classification and integer realizations — PROVED with COMPUTED certificates

Use the cubic representatives, up to relabelling. Zero trees may give repetitions after contraction. Suppression and zero-tree expansion recover all reduced metric graphs. Inessential zero-weight trees can be added, and an optimum cannot waste positive length on a bridge or a pendant tree.

In addition to the triangle case, the complete list is as follows. The dimension is at girth one. The divisor $h$ is necessary for integral equality at girth $k$, and sufficient for large $k$.

| graph number in g16.txt | dimension | $h$ | interior denominator $D$ |
|---|---:|---:|---:|
|1|2|2|6|
|2|3|2|20|
|3|3|2|12|
|9|11|1|50|
|33|1|2|16|
|50|4|2|28|
|4, 5, 10, 26, 31, 32, 38, 39, 51, 52, 61, 77, 79, 88, 89, 90, 91|0|4|4|

**COMPUTED.** `python3 -I work/catalog.py` writes `catalog.txt` and `catalog.out` (stdout). To discover the faces, `faces.py` takes a feasible optimum and moves along directions with sum zero keeping all presently tight inequalities feasible, opening some of them if possible. It stops with a positive weighting of the remaining rows. `lattice.py` and `interior.py` compute the affine parametrization and choose a simple interior point. All the necessary data are in the catalogue. Run `python3 -I work/check.py` (output `check.out`) to check both the original packing files and all the data below independently of those routines. It enumerates circuits a second way. The binary sums of fundamental cycles of a spanning tree are precisely the even edge sets, since we can cancel all non-tree edges and an even forest is empty. Minimal nonempty supports are precisely individual simple cycles, since any nonempty even graph contains one. The check on order 16 thus uses just $2^9$ subsets per graph before minimality filtering.

**PROVED interpretation.** The U row gives $D$ followed by a feasible vector $U$ of sum $4D$ and girth $D$. Form rows $R$ from its tight circuits (in the specified circuit order) followed by singleton rows of its zero entries in edge order. The W row gives $L$ followed by strictly positive weights on these rows summing to $L$ at each edge. Hence at total $4k$ every such circuit is tight and every such singleton still zero, by summing inequalities and using equality at $U$. Their rank, checked by integer row elimination, is 24 minus the dimension in the table. All other inequalities are strict at $U/D$, so the dimensions are exact.

The P row gives $h$ followed by $P$. The V rows $V_i$ correspond in order to the free edge indices $i$ on row F. **All** optimum length vectors at girth $k$ are
$$x=\frac{k}{h}P+\sum_{i\in F}t_i V_i,$$
retaining the nonnegative vectors with $x(C)\ge k$ on the remaining circuits. This is an explicit bounded parameter test ($0\le t_i\le 4k$). Indeed $P$ solves the row equalities at $h$, and the $V_i$ solve the homogeneous system, restricting on F to the identity, with $P$ zero there. Thus they span by rank. All entries in these data are integral. The integral realizations take **integer** $t_i$ and require $h\mid k$ because $\gcd(h,P_1,\ldots,P_{24})=1$ (here numbering the entries from 1). This proves necessity even for boundary points with extra zero edges.

For sufficiency, write $k=aD+bh$ with $a$ nearest to $k/D$ and $|b|\le\lfloor D/(2h)\rfloor$ since $h\mid D$. Use $aU+bP$. With $M$ the largest of $|P_e|$ and $|P(C)-h|$ over all edges and circuits, it suffices that $a\ge3+\lfloor D/(2h)\rfloor M$. Indeed positive entries of $U$ stay positive and every non-tight circuit has length at least $k+3$. The last column of `check.out` on each face row is $D(4+\lfloor D/(2h)\rfloor M)$, a sufficient cutoff at most 6450. Projection after zero contraction cannot introduce a bad cycle, by the lifting argument. In the triangle case the multiples of $k/6$ also avoid $k+2$ for large $k$.

## A single construction for all residues — PROVED with COMPUTED checks

Use graph 9. The following endpoints are hexadecimal, two digits per edge. The lengths are in the same order.

```
E   01 02 03 14 15 26 27 38 39 46 4a 58 5b 6c 7b 7d 8e 9a 9f ad bf ce cf de
U   20  5  5  5  5 10  7 10  7 10  7 10  7  7  8  9  7  8  9  9  9  8  9  9
P   -2  0  1  1  0  1  0  1  0  1  0  1  0  0  0  0  0  0  0  0  0  0  0  0
```

**PROVED direct check.** View the graph as two thetas and a matching of six edges. The first theta has paths $01,02641,03851$ of $U$-lengths $20,30,30$. The second has paths $d7bf,da9f,decf$ each with edge lengths $9,8,9$. The matching has length 7 per edge and joins the six internal vertices of each theta to those of the other. A simple cycle crosses the matching an even number of times.

* With no crossings, take two paths in one theta. Only the two pentagons have length 50. Each has $P$-sum $-2+3=1$. The other cycles have length at least 52.
* In cyclic order $2,6,4,5,8,3$ on the first theta's perimeter, consecutive internal vertices are 10 apart, with $P$-sum 1 on each such segment. Any path between internal vertices that uses edge $01$ has length at least 30. The matched list in order is $7,c,a,b,e,9$. Consecutive entries are on different paths of the second theta, one near $d$, the other near $f$. Their shortest distance is 26, attained by going via either end. Thus a cycle with two crossings and consecutive first-theta endpoints has length at least $14+10+26=50$. Equality forces $P$-sum 1, since all matching and second-theta edges have $P$-value zero. Each of the six segments gives two such cycles by joining it to one of those two simple paths with its two matching edges. The theta vertex sets are disjoint, so the join is a single simple cycle.
* At separation two in the cyclic list, the path lengths on the two sides are at least 20 and 18, and for opposite entries at least 30 and 8. Either way the sum including crossings is at least 52. With four or more crossings, simplicity requires at least two internal-vertex paths on each side. This costs at least $28+20+16=64$.

All $U$-cycle lengths are even, since the only odd edges are the matching and the edges incident to $d$ or $f$ in the second theta. Also $-2\le P(C)\le6$ by inspection. This explains the signed correction and the gap to the other cycles.

Take $k=50a+b$, $-25\le b\le24$, and lengths $aU+bP$. Of 399 simple circuits, 14 have $U(C)=50$, all with $P(C)=1$, and the others have $U(C)\ge52$. Always $|P(C)-1|\le5$ (COMPUTED, `check.py`, `check.out`). Thus already for $k\ge3200$, $a\ge64$ makes every length positive, and the non-tight cycles have excess at least $2a-125\ge3$. This accommodates odd $k$ because $P$ changes every tight length by exactly one. The total is $200a+4b=4k$. Subdivision gives $16+4k-24=4k-8$ vertices, $4k$ edges, rank 9. The bridge gives $B+4k+1=B+q+9$ complement edges. Together with the reduction and the metric bound this gives the claimed answer.

## The seven eighth jumps — PROVED with COMPUTED finite exclusions

For $17\le k\le23$ the saving at $q=Q_8(k)$ is exactly eight. This proof uses no earlier threshold theorem. In particular it need not locate $Q_8$ exactly. It suffices to use the respective **upper bounds** $q=55,56,62,65,68,72,76$ verified by the constructions below. The proof uses the star test and credited removals suggested by REPORT8 §§1 and 2.3, with proofs included here.

**COMPUTED.** Run `python3 -I work/free.py k` separately for the indicated integers $k$. Outputs are `free17.out`, `free18.out` (18 and 19 in one run), `free20.out` through `free23.out`. Counts are for $E=B+q+9$. The columns after $H$ count $(t,s)$ before and after preliminary tests, spectrum search nodes, full assignments passing initial tests, assignments with a degree cap, and final survivors.


```
 k    q    n   E   H    pairs   after    nodes   full  capped  left
17   55   73 217   7      715     203    22771    675      68     0
18   56   75 236   9      833     199     8675      0       0     0
19   62   82 261   9      995     235    13987      0       0     0
20   65   86 284  11     1145     242    12503      0       0     0
21   68   90 308  12     1328     265    11493      0       0     0
22   72   95 334  13     1530     280    12145      0       0     0
23   76  100 361  14     1752     308    12639      0       0     0
```

### Edge caps — PROVED

Here “an $r$-core” always means a core on $r$ vertices, with the degree condition still two. The following justifies the algorithm, including the directions of the relaxations. Write $C(v)=\binom v2$. For any hereditary restriction let $M(v)$ be a valid edge cap. The restrictions used also persist on deleting edges. To extend caps to order $v$, start with $\min(C(v),\lfloor vM(v-1)/(v-2)\rfloor)$ by deletion averaging. Test trial counts $e$ downwards. In `star`, $d=e-M(v-1)$ is a degree lower bound. Reject $dv>2e$. We can skip the extra test for $d\le0$ or spare $p=2e-dv\ge v$. At a vertex of degree $a$, the number $l$ of neighbours of degree $d$ satisfies
$$ e-a-(d-1)j\le M(v-1-j)\quad(1\le j\le l)$$
by deleting that vertex and $j$ such neighbours. Take the largest permissible $l\le a$ and subtract $d[a=d]$ to get margin $m_a$. The margins must sum over vertices to at least zero by counting edges towards vertices of degree $d$. If $m_d<0$ then
$$v m_d + p\max_{d<a\le\min(v-1,d+p)}(m_a-m_d)/(a-d)\ge0$$
is necessary, with $p=0$ impossible. This is the integer comparison in the code.

Use this in two settings.

* `hereditary` starts with $\min(C(i),i+h)$ up through order $m$, when all subsets that small have excess at most $h$. This follows by peeling if no $m$-core exists and the maximum excess on smaller cores is at most $h\ge0$. The first $h$ at which the extended bound reaches $E$ is $H$ in the table.
* `X(v,r)` caps graphs avoiding an $r$-core. For $r\ge4$, use $C(v)$ below $r$, $C(r-1)+1$ at $r$ by dropping a vertex of degree at most one, then extend by the star test. For $r=3$ use $\lfloor v^2/4\rfloor$, since each edge has endpoint degrees summing to at most $v$, so the degree square sum is at most $ve$ and at least $4e^2/v$.

The girth cap `G(v,g)` uses the rank bounds already proved (after rank nine iterate the longest-edge inequality, stopping by rank 79). If $\sigma_j g>v+j-1$ even with the lower bound for $\sigma_j$, there are at most $v+j-2$ edges. For $g>v$ use the forest bound, and for $g\le3$ allow all pairs. For $g=2r+1$ or $2r$, average degree $D\ge2$ must satisfy, respectively,
$$ v\ge1+D\sum_{i=0}^{r-1}(D-1)^i,\qquad v\ge2\sum_{i=0}^{r-1}(D-1)^i.$$
For completeness, peel leaves and isolates, increasing or maintaining average degree. On the remaining graph start with a uniform directed edge and continue uniformly without immediate reversals. Each edge stays uniform at each step. The mean logarithm of the number of choices is at least $\log(D-1)$ by convexity of $x\log(x-1)$ for $x\ge2$, using the degree-biased distribution at a head. The expected reciprocal probability of a walk is the number of possible walks, so by the arithmetic-geometric mean inequality there are at least $2e(D-1)^i$ walks of $i+1$ edges. In odd girth count endpoints at distances up to $r$ from each starting vertex, including that vertex. In even girth count both trees to depth $r-1$ from the two ends of each starting edge, excluding that edge. All endpoints in each count are distinct by girth. Averaging gives the bounds, which remain true with the original order and average.

### Simultaneous forbidden sizes — PROVED

Let $Z$ be forbidden core orders. For any $r\in Z$ pick a largest core $J$ of size $j<r$, if one exists, in a graph on $v$ vertices. Otherwise use girth $r+1$. Each outside vertex has at most one neighbour in $J$. In the contraction every cycle needs more than $r-j$ exterior vertices, by union. Thus outside girth is at least $r-j+1$ and root girth at least $r-j+2$. The exterior also avoids $Z$, sizes $3,\ldots,r-j$ and all $b-i\ge3$ for $b\in Z$ and core orders $i$ present within $J$, including $i=j$. This follows by taking disjoint unions of vertex sets. `shift` adds these differences for one $i$.

* `zcap` uses each single forbidden size, and for each run $[a,b]$ takes $r=b$ and maximizes $C(j)+G(v-j+1,b-j+1)$ over $3\le j<a$, also allowing the no-core alternative $G(v,b+1)$. A run may be truncated at $v$.
* `glue` also bounds the union of all cores smaller than $g$ for selected $g$ from 7 through 9. For possible sizes $L=\{3,\ldots,g-1\}\setminus Z$, start the order bound at $\max L$ if nonempty. A further core of order $x\in L$ adds at most $x$ vertices, at most $x-1$ if $x+y\in Z$ for every $y\in L$ since it must intersect even the first core. Take the largest increment bound. Repeatedly advance the upper order to the largest permitted new order within that increment, stopping if impossible. This bounds the union by induction, since each union is itself a core. For terminal bound $j<v$ retain just a spanning forest inside the actual union. The graph then has girth at least $g$. At most $\mathrm{zcap}(j,Z)-j+\lfloor j/\min L\rfloor$ edges were lost for a nonempty union. Indeed each component contains a whole small core, and the induced graph on the union can be padded to $j$ with leaves without changing excess or introducing core orders.
* Both recursions below use the following attachment count. Put $w=v-j$ and let $l$ exterior vertices be attached to $J$. If no two are adjacent or have a common exterior neighbour, we may use $l\le w/2$ for $w\ge2$. To handle isolated vertices of the exterior, move their attachment edges to make them pendant on an exterior vertex. If all exterior vertices are isolated and attached, retain one attachment and make the rest pendant on that vertex. For $w=1$ allow the one possible pendant edge. No cores are created, and the attached vertices now have disjoint nonempty neighbourhoods away from the attached set. This operation keeps the total edge count and any hereditary small-excess condition. If $P(a)$ caps edges on $a$ exterior vertices with the inherited restrictions, the edges outside $J$ including attachments are at most
$$\min\{l+P(w),\ w+P(w-l)\}.$$
The second bound counts at most $w-l$ edges from attachments into the other exterior vertices. Even different valid caps may be used in the two terms.
* `small` / `sm` recursively bounds edges avoiding $Z$ in smaller graphs. At forbidden order $v$ delete a vertex of degree at most one. Otherwise also use deletion averaging. When $v-1\in Z$ and the whole graph is a core, each vertex has a degree-two neighbour (else drop it), so the set of $x$ degree-two vertices has $2x\ge v$ and spans at least $\max(\lceil x/2\rceil,x-\lfloor x(v-x)/2\rfloor)$ edges. Bound the rest recursively. For each chosen $r$ also perform the largest-$J$ split above with recursive caps on $J$ and its exterior. At $g=r-j+1\ge4$ we can contract a unit root edge or delete the isolated root to get at most $1+G(w,g)$ edges before shortening. For $r-j\ge3$ adjacency and common neighbours of attachments are impossible and the preceding two-term cap applies. All recursive orders decrease.
* `second` is a depth-two recursion with both $Z$ and the excess bound $h$ through order $m$. The initial bound is the smaller of `zcap` and `hereditary`. All forbidden orders used are at most $m$. Perform the largest-$J$ split for selected $r$, also looping over the edge count $s$ in $J$, from $j$ to $\min(j+h,\mathrm{zcap}(j,Z))$. Transfer differences from each $i$ for which additionally forbidding $i$ would bring this last edge cap below $s$. Recursively bound the exterior and add at most $w$ attachments, improved as follows.

To shrink a core of order $j$ with $C(j)-s$ missing pairs, use the same degree credits as in the large-$k$ reduction. At size $i$ if no unmarked removal is possible, each unmarked vertex sees a tight vertex. The tight set of size $x$ has ordinary degrees at most two. Hence $2x\ge i-2$. At most $2x-L(i,x)$ edges are incident to the tight set, where
$$L(i,x)=\max\{0,\lceil(x-2)/2\rceil,x-\lfloor x(i-x)/2\rfloor\}$$
Indeed at least $x-2$ members see another member. This accounts for the middle term by subtracting double counting from the degree sum. For the last term, twice the incident edge count is the degree sum plus the crossing count, at most $2x+x(i-x)$. This reasoning allows ordinary degrees below two at credited marks. Thus the edge upper bound is $2x-L(i,x)+C(i-x)$.

Thus `sh(j,s)` can decrease the current size while its missing-pair lower bound in case of failure exceeds $C(j)-s$. If it reaches $a$, every cycle in the contraction needs more than $r-a$ exterior vertices. For an exterior cycle use no marks. For a root cycle apply the two credits at the original endpoints of its attachments. If $r-a\ge3$, also apply the two-term cap above. The loop reducing `lim` implements it by splitting the remaining range $l\le\mathrm{lim}$ into equality and the smaller range. The shift and recursive exterior restrictions persist under the pendant adjustment, since no cores are created. For the upper bound on $s$ one may also use the smaller-graph recursion at $j$. All early exits in the maximizations discard branches already bounded by the running worst case or stop seeking improvement when that case reaches the prior cap.

### Extra recursion on small graphs — PROVED

`deep(v,Z)` also bounds edges for graphs avoiding $Z$. Ignore forbidden sizes greater than $v$. Use the preceding smaller-graph cap and deletion averaging, and if $v$ is forbidden also allow only one edge above the recursive cap at $v-1$. Otherwise, writing $M(i)$ for the recursive bounds at smaller orders, try edge counts $u$ downwards until one passes or $u\le M(v-1)+1$. For $\delta=u-M(v-1)\ge2$ the graph has minimum degree at least $\delta$. Test the following necessities.

1. Apply the star test. For each forbidden $r$ we also need
$v\left(\binom{v-1-\delta}{r-1}+\delta\binom{v-1-\delta}{r-2}\right)\ge\binom vr,$
by counting sets with a deficient vertex using just $\delta$ of its neighbours. At $\delta\ge3$ and forbidden $v-2$, every pair has a common degree-three neighbour or it can be dropped. This gives $C(v)\le3v$. At $\delta=2$ and forbidden $v-1$ reuse the degree-two set bound with $M$ on the rest.
2. For each tested $r$ with $G(v,r+1)<u$, require some largest core $J$ below $r$ as before. Use $w=v-j$ exterior vertices, $j\le s\le M(j)$, attachment count $l$, exterior edges $b=u-s-l$. Transfer restrictions by union, as for the depth-two recursion, now using the recursive bound at $j$ with the additional forbidden size to decide whether that size is forced. Require the girth bound on $u-s$ after shrinking. Use recursive caps on $b$ before and after transfers. We need $2b\ge w\delta-l$ and $l\ge j\delta-2s$ by degree sums.
3. With $y_1,y_2$ the recursive caps for unattached and attached vertices separately, the crossing count must be at least
$\max(0,b-y_1-y_2,(\delta-1)l-2y_2,\delta(w-l)-2y_1).$
When shrinking reaches $r-2$, attachments are independent and one takes $y_2=0$. This also holds if $j=r-1$ and every possible size $x$ of the tight set fails $s\le2x-L(j,x)+M(j-x)$, by the one-removal argument with marks from an attachment edge. If shrinking reaches $r-3$ the crossing count is at most $w-l$. Apply the pair and path tests below on the cut with the transferred forbidden orders. The default pair multiplier when no order at least four is forbidden is $v-1$, harmless since both sides have fewer than $v$ vertices.

All calls to this same recursion have strictly smaller order. It is used on $S$ during the spectrum search, and for a last bound on the unattached part of $U$ when of order at most 24.

### Top-level search — PROVED

Suppose that at $q_*=Q_8(k)\le q$ the saving is at least nine. Take exactly $B+q_*+9$ complement edges by deletion. Minimum degree is at least three, since deleting a vertex of degree at most two would leave saving at least eight at $q_*-1$. Choose $S$ by excess then order below $m$ as in the first reduction. The bound $H$ ensures existence even if we first pad to $n$ vertices with leaves, since padding changes no cores. Take all $q-q_*$ leaves at an original vertex outside $S$, available since $q_*\ge1$. Now there are $E$ edges and every vertex outside $S$ attached to $S$ still has degree at least three. Put $t=|S|,s=e(S),h=s-t,d=m-t$, and use $U$ for the $u=n-t$ remaining vertices. As before $S$ is closed. Although $S$ need not be a largest core below $m$, union with any core in $U$ or a path between attachments cannot lower excess. Consequently the contraction and shrinking arguments above still hold. For $t=m-1$ with at least four guaranteed universal vertices the contraction has girth $k$ by the size-three completion proof, and rank at least nine is impossible since $4k-8>q+1$.

Let $T$ be the $l$ vertices in $U$ with a neighbour (their mark) in $S$. Write $w=u-l$, $b=E-s-l$, $z=e(U\setminus T)$ and let $c$ count edges crossing from $T$ to $U\setminus T$. Each member of $T$ has at least two neighbours in $U$. In the absence of both attachment adjacency and three-vertex paths in $U$ between distinct attachments (case 0), $3l\le u$ and $c\le w$. Shrinking to $m-3$ guarantees this case. Otherwise the other possible cases are

1. $T$ independent, such a path present, $d=1$,
2. the same with $d=2$,
3. an edge within $T$, necessarily $d=1$.

For each $i=3,\ldots,\min(t,m-3)$ we may forbid $i$ as a core order in $S$ or $m-i$ in $U$ since simultaneous presence is impossible. Branch on these alternatives with sets $A,Z$ respectively. Initially use $m$ and the small orders forbidden by shrinking in $Z$, plus orders forced there by the single-order cap in $S$. Apply the preceding caps at each node. Allow the entire range of $l$ consistent with the bounds, and discard only when there is no choice. For $z$ use the caps in order $w$ as well.

For $T$ independent we have $2l\le c$, $c\ge b-z$. At exterior girth $g\ge5$ contract one incident edge in $U$ at each attachment, possible by minimum degree. The contracted edges are disjoint stars as components, since $T$ is independent. The remaining $b-l$ edges form a graph of girth at least $\lceil g/2\rceil$ on $w$ vertices. A circuit lifts through its star trees to a single simple cycle, with no more than half of its edges contracted since each contracted edge used a different attachment on the lifted cycle.

For any $r\ge4$ in $Z$ the crossing bipartite graph has no $K_{2,r-2}$ in either direction. Thus summing degree pair counts on one side gives at most $r-3$ times the pair count on the opposite side. Balanced degrees minimize the sum by shifting one unit between any two differing by at least two. This gives `maxcross`.

When $8\in Z$, the sum of the pair counts at vertices in $T$ is at most $\max\{3C(w),5C(w)-4C(w-2)\}$ for $w\ge2$. Indeed either each pair opposite has at most three common neighbours, or one pair has at least four. In the latter case any disjoint pair opposite has at most one, since otherwise we could take disjoint squares, choosing the first pair's two neighbours last. Every pair has at most five by the $K_{2,6}$ exclusion.

When $7\in Z$ the analogous sum is at most $3C(w)+\lfloor w/2\rfloor$. The pairs with four common neighbours (the maximum) are a matching. Two sharing a vertex would support squares with disjoint pairs on the other side, giving a seven-vertex union.

When both 5 and 8 are forbidden, no pair has more than two common neighbours. If the balanced lower bound exceeds $C(w)$, take a square. Let its two vertices in $T$ have crossing degrees $a,b$. On deleting them, any remaining square must use one of the two original opposite vertices or else it is disjoint from the first square. Thus the pair sum at the other $l-2$ vertices is at most $C(w)+2w-3$, since at most $2w-3$ pairs can have multiplicity two. Also the original pair sum is at most $2C(w)$. `squares` tests all $a,b$ using the balanced lower bound with at least $c-a-b$ remaining edges.

Here are two more crossing tests (`cross_bad`). At minimum degree two in the crossing graph, the numbers of directed non-backtracking walks of length three from the $w$-side and length four from the same side are at least
$$c(c/l-1)(c/w-1),\qquad c(c/l-1)^2(c/w-1),$$
by the previous walk argument, uniform now in the appropriate direction at each step. If 6 is forbidden, any two length-three paths between the same endpoints must share an internal vertex, else they form a single 6-cycle. Their internal pairs must all agree in one coordinate (fix two differing in the other). There are at most three choices in the other coordinate by $K_{2,4}$, at most one if 4 is forbidden. These walks are paths by bipartiteness. This gives the multiplier 3 or 1 on $lw$. If 4 and 8 are forbidden, the length-four walks are simple. Two distinct ones with the same endpoints must intersect internally to avoid an 8-cycle. Coincident middles force equality by absence of squares, and a first internal vertex cannot equal the other's last internal vertex since that would give a square. Thus all agree on the first edge or all on the last. After removing it the length-three paths are internally disjoint by absence of squares. Three of them give a core on eight vertices, so the upper bound is $2w(w-1)$. For either test we reject a lower bound on $c$ only if impossible also on deleting a vertex of degree at most one from either side, recursing with lower bound reduced by one. Thus leaves do not affect the logarithmic argument. All tested lower bounds increase with $c$ in the range used.

### Simultaneous deletions — PROVED

Cases 2 and 3 each give two marks for which **no** unmarked vertex can be deleted from $S$ while maintaining credited degree two. Otherwise the three- or two-vertex path fills the forbidden order. Every unmarked vertex therefore sees an **unmarked** degree-two vertex of $S$, since marked vertices in the original core have credited degree at least three. Let $D$ be all $x$ vertices of degree two there, $y=t-x$. Then $2x\ge t-2$, $x<t$ since $h>0$, and the incident edge bound $2x-L(t,x)$ applies with the remaining $y$ vertices capped by their forbidden set $A$.

The components on $D$ are paths, including singletons, or cycles. Enumerate their size partition $L$ (here a list) of length $p$. Each block of size $j$ costs at most $j+1$ incident edges. After deleting any subcollection of total size $a$ with $b'$ blocks, at least $s-a-b'$ edges remain, bounded by the order $t-a$ cap avoiding $A$, even if no longer a core. In particular $s-x-p\le C(y)$. The $z'$ singletons must be marked, so $z'\le2$.

A block is individually deletable leaving a core unless it is a path with both ends going to the same vertex of degree three. Call these exceptions bad. A bad block has size at least two. Bases of distinct bad blocks are distinct, have degree at most one on the $y$ vertices, and together with their respective blocks give disjoint cycles. Thus for $b'$ bad blocks, $s-x-p-b'$ is at most the order $y-b'$ cap avoiding $A$, and all nonempty subset sums of the bad sizes increased individually by one must avoid $A$. At least $y-2+z'$ high-degree vertices must see unmarked degree-two vertices. Singleton blocks cannot help, and each bad block reaches at most one high-degree vertex. Hence
$$ b'\le 2(p-z')-(y-2+z').$$
These are precisely the relaxations in `patterns` and `drops`, including rejection of any deletable block of size $j$ with $t-j\in A$.

For every good block of size $j$ with $j+d\ge3$, a vertex in $U$ has at most $j+d-2$ neighbours in $T$ marked **outside** that block. Otherwise delete the block and take this vertex as center with $j+d-1$ such neighbours. The resulting order is $t-j+1+j+d-1=m$. The center has at least two leaves, and each leaf also has its mark. Summing over any $a\ge2$ of these disjoint blocks counts each neighbour in $T$ at least $a-1$ times. Thus the sum of the $a$ smallest bounds divided by $a-1$, rounded down, gives a common degree cap $P$ into $T$. Take the best such bound for each possible partition and bad subset, then the largest over possibilities. Require $c\le wP$ and, in the adjacent case, $2b-2z-c\le lP$ by summing the internal degrees of $T$.

This proves coverage of the tests. The zero terminal counts exclude saving nine at the first occurrence of saving eight. All finite bounds here are deterministic integer calculations.

### Attainment and input audit — PROVED with COMPUTED checks

`python3 -I work/witness.py` (output `witness.out`) tests the seven Q8 rows from REPORT8 §1 directly on all 213 Heawood circuits. For $k=6a+r$ add $a$ to each entry of row $r$ (starting at zero). At 22 also increase edge 1 (zero-based) by one and identify its first interior vertex with a clique vertex. In the other six cases use the bridge. All lengths are positive, all cycles have length at least $k$, none have length $k+2$, and at 22 all cycles through that point have length at least 23. In the identification construction, a mixed core using any additional clique vertices must use at least three clique vertices including the identified point, and must have an exterior cycle (counting that point as available). A nonempty forest on that side would have a deficient vertex away from the point. The cycle uses at least $k$ vertices besides that point if present, or at least $k$ if absent. Thus no mixed core fits. Cores confined to the subdivision are handled as in the bridge proof. In both constructions the added order is $q$, and the added edge count $q+8$.

### Checks against small examples — COMPUTED

`python3 -I work/controls.py` (output `controls.out`) reads the displayed rank-nine construction back from this file and tests all 50 initial residues. It checks the main edge caps against direct core-order sets on every labelled graph of orders 3 through 6 and samples of orders 7 through 11. It also tests crossing inequalities on all labelled bipartite graphs with fixed sides of sizes 3 and 5. These controls do not replace the proofs of the bounds.

An initial control exposed the exceptional single pendant at exterior order one in `second`. The code now allows it. The seven target computations are unchanged by this fix. Their depth-two calls start on at least 55 vertices, removing at most 24 in each of two splits, so every exterior there has order at least seven. In `sm` the half-order bound is used only if $r-j\ge3$, already giving at least three exterior vertices.
