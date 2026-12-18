# Erdős #614 — the second and third thresholds

- **PROVED** relative to the supplied band theorem and two-solver tables, for every $k\ge4$ the saving $F-f$ equals 1 on $k\le q<Q_2$ and 2 at $Q_2=\lceil3k/2\rceil-1$.
- **PROVED** the dense-core implication DC holds. The proof chooses the largest order below $m=k+2$, uses the entire forbidden interval above it, then changes cores if the first one is sparse.
- **PROVED** the corrected Moore comparisons and the factor $1/2$ in the averaging bound are given below. The finite second-threshold proof needs no table cells beyond 18 vertices.
- **PROVED** the first $q$ with saving at least 3 is $5,4,7,9$ for $k=2,3,4,5$, respectively, and $2k-2$ for $k\ge6$. The saving there is exactly 3.
- **PROVED** the extra $k=7,q=12$ computation in the blind attempt can be replaced by a separate check enumerating only cores of orders seven and eight.
- **PROVED** the method also gives the blind attempt's $G_{\rm weak}$ for $k\ge4$ and $\Delta$ for $k\ge8$. These are separate arguments with lower edge thresholds.
- **PROVED** the proposed fourth saving is attainable at $Q_4$ for $k\ge7$. For $k\ge498$ the saving is exactly 3 from $2k-2$ up to $Q_4-1$ and exactly 4 at $Q_4$.

## 1. Statements, conventions and inputs

**PROVED relative to the inputs below.** Each status heading covers its statements, calculations and proofs until the next status. The proofs are unreviewed and are not formal certificates. No external lookup or installation was used. The computer part of the proof checks integer inequalities and enumerates small cores for one point. The graph searches underlying the supplied tables have not been repeated.

Write $C(v)=v(v-1)/2$, $m=k+2$, $N=q=n-k-1$, $F=q(n+k-2)/2$. A core is a nonempty set of vertices inducing minimum degree at least two. Write $e(X)$ for the induced edge count. Let $X(v,r)$ denote the maximum number of edges on $v$ vertices without a core of order $r$. We work with simple undirected graphs. Complementary degrees on an $m$-set sum to $m-1=k+1$. Thus the original maximum-degree condition on every such set is equivalent to the complement $H$ having no $m$-core. Since $C(n)-F=C(m-1)+N$,
$$F-f=X(n,m)-C(m-1)-N.$$
Write $\sigma(H)=e(H)-C(m-1)-N$. Adding a leaf preserves avoidance and $\sigma$, as no core contains a leaf. Thus the maximum saving is nondecreasing in $N$.

Set
$$J(m)=\lceil3m/2\rceil-4=Q_2(k),\quad D(m)=m-1+J(m),\quad L_3(m)=2m-6.$$

**Theorem 1.** For $m\ge6$ and $m-2\le N\le J(m)$,
$$X(m-1+N,m)=C(m-1)+N+1+[N=J(m)].\tag{1}$$

**Dense-core implication DC.** More specifically, for $m\ge10$, $m-1\le N\le J(m)$, an $m$-core-free graph with at least $C(m-1)+N+2+[N=J(m)]$ edges must contain a core $S$ of order $m-1$ with $e(S)>(m-1)^2/4$. Section 3 shows how to force this core and why the dense case is itself impossible.

**Theorem 2.** For $m\ge10$ and $J(m)< N\le L_3(m)$,
$$X(m-1+N,m)=C(m-1)+N+2+[N=L_3(m)].\tag{2}$$
The table gives (2) also for $m=8$, and the point $N=11$ for $m=9$. Section 8 supplies the remaining $m=9$ point. Brackets denote indicators.

**Inputs.** The sole general extremal theorem assumed is the lab's band and boundary theorem, §§1–2 of `materials/Erdos614_uniform.md`. For every integer $r\ge4$ and $r\le v\le 2r-3$ it states
$$X(v,r)=C(r-1)+v-r+1+[v=2r-3].\tag{3}$$
All other lemmas used below are proved here. For table values use §2 of `materials/exact_1.md`, also reported in §2 of `materials/certified_values_WRITEUP.md`. That write-up §4.1 reports agreement of two solvers on the cells below. No input from a graph search above 20 vertices is used. The growth and dense-order arguments below develop Lemmas A and B in §6 of `materials/Erdos614_uniform.md` and the strengthened growth lemma in §4 of `materials/plateau2_1.md`.

The base cases of (1) beyond the boundary are the following consecutive rows of $X(v,r)$.

| $r$ | $v$ | values |
|---:|---|---|
|6|10|17|
|7|12–13|22, 24|
|8|14–15|29, 31|
|9|16–18|37, 38, 40|

Here are the extra cells used in the inequality verifier, beyond (1) and (3). Each list starts at the first displayed $v$. For Theorem 1 only, restrict the first row to $8\le v\le18$, each of the next four rows to $v\le18$, and omit the last row. This gives exactly 38 additional cells for Theorem 1. The full lists are used for the later checks.

| $r$ | $v$ | $X(v,r)$ |
|---:|---|---|
|4|6–20|7, 9, 11, 13, 16, 18, 21, 24, 27, 30, 33, 36, 39, 42, 46|
|5|8–20|13, 14, 16, 18, 21, 24, 28, 29, 32, 35, 39, 42, 46|
|6|11–20|18, 20, 22, 24, 25, 27, 29, 32, 33, 35|
|7|14–20|25, 27, 29, 31, 33, 36, 37|
|8|16–20|32, 34, 35, 37, 38|
|9|19|41|

The small-threshold comparison uses these tables through the first saving of 3. The verifier reads the $f$ rows, subtracts from $C(v)$, and prints which extra cells the bounds consult.

**An independent base check.** Section 1 of `materials2/blind_plateau2.md` reports a saving of 3 at $k=7,q=12$, i.e. $X(20,9)=43$. The older table stops at 19. We prove this cell separately using §4 and §8. In particular the numerical upper bounds for other cases extrapolate for $r=9$ from 19 by averaging, without using 43.

## 2. Elementary tools — PROVED

### 2.1. Cores, contraction and missing orders

Any union of cores is a core, since each vertex keeps two neighbours in a constituent core. A cycle gives a core on its vertex set. Every core contains a cycle, as a finite nonempty forest has a vertex of degree at most one. Adding a vertex with two neighbours in a core gives another core. Call a core *closed* in a graph if every vertex outside it has at most one neighbour in it. Starting from any core of order below $m$ in a graph avoiding order $m$, repeat the addition until it is closed. The order increases by one each time and cannot reach $m$. This applies within induced subgraphs too.

Contract a closed core $S$ to one vertex $z$, discarding internal edges. There are no parallel edges, and precisely $e(S)$ edges disappear. A cycle through $z$ of length $i$ consists away from $z$ of a path on $i-1\ge2$ vertices with both ends attached to $S$. Unite that path with $S$ to get a core of size $|S|+i-1$. Each end gains its second neighbour in $S$, internal vertices have their two path neighbours, and $S$ is a core already.

**Interval lemma.** Suppose a graph of order $v$ has no core with order in $[a,g-1]$, where $3\le a<g$ and either $a=3$ or $2(a-1)<g$. Let $Q$ be the union of all cores of order below $a$, and $x=|Q|$. Then $x=0$ or $3\le x<a$. Every core not contained in $Q$ has order at least $g$. If $Q$ is nonempty it is closed and the contraction has girth at least $g-x+1$. Also, writing $B(v,g)$ for any valid upper bound on edges in girth at least $g$, the original graph has at most
$$B(v,g)+C(a-2)\tag{4}$$
edges.

Indeed if $a=3$ the union is empty. Otherwise the union of two cores below $a$ has size at most $2(a-1)<g$, so it must still be below $a$. Iteration proves the assertion on $x$, and the interval gives the next assertion. If $Q$ is nonempty, adding a vertex to it would produce a core outside it of order at most $a<g$, so it is closed. A cycle avoiding the contracted vertex has length at least $g$ and the lifting argument gives the asserted bound for the others. To prove (4), keep a spanning forest inside $Q$, deleting only the other internal edges. The number deleted is at most $C(x-1)$ when $x>0$. Indeed in a component of order $b$ the number removed is at most $C(b)-b+1=C(b-1)$, and summing gives at most $C(x-1)$ by $C(i)+C(j)\le C(i+j)$ for nonnegative integers. Every cycle of length below $g$ was contained in $Q$, so the remaining graph has girth at least $g$. This proves (4) even if $Q$ was disconnected.

### 2.2. Elementary density bounds

A triangle-free graph on $v$ vertices has at most $v^2/4$ edges. Summing $\deg i+\deg j\le v$ over edges gives $\sum_i\deg(i)^2\le ve$, and Cauchy's inequality gives $\sum_i\deg(i)^2\ge4e^2/v$. In a graph without a four-cycle at most one path of length two has a given ordered pair of endpoints. Thus $\sum_i\deg(i)(\deg(i)-1)\le v(v-1)$, and the same lower bound on squared degrees gives
$$e\le v(1+\sqrt{4v-3})/4.$$
In girth at least five the endpoints must also be nonadjacent, so the right side in the path count decreases by $2e$ and $e\le v\sqrt{v-1}/2$. Avoiding a four-core excludes a four-cycle, which suffices for the four-core bound.

**Dense orders.** A graph on $t\ge7$ vertices with $s>t^2/4$ edges has cores of every order $3,\ldots,\lfloor(t+3)/2\rfloor$. The two preceding bounds give orders 3 and 4 since $1+\sqrt{4t-3}\le t$ for $t\ge6$. For $5\le r\le\lfloor(t+3)/2\rfloor$ average over all $(2r-3)$-sets. If order $r$ is absent, (3) bounds the mean by $C(r)$, and each edge is sampled with probability $C(2r-3)/C(t)$. Thus $s\le C(t)r(r-1)/((2r-3)(2r-4))<t^2/4$, since $2r(r-1)<(2r-3)(2r-4)$ for $r\ge5$. This is a contradiction.

### 2.3. Girth and cycle rank

Let $\beta=e-v+c$ where $c$ is the number of components including isolates. This counts the edges outside a spanning forest. If the girth is at least $g\ge3$, the respective lower bounds on $v$ for $\beta\ge2,3,4$ are
$$A_2=\lceil3g/2\rceil-1,\qquad A_3=2g-2,\qquad A_4=\lceil9g/4\rceil-3.\tag{5}$$
For ranks 2 and 3 increase the corresponding bound by one if all cycles through a designated vertex have length at least $g+1$. We will also use the following equality fact. At $g=8$, $v=15$ and $\beta\ge4$, the rank is exactly 4 and the graph is a subdivision of $K_{3,3}$ with all its subdivided four-cycles of length 8.

**Proof.** Delete edges on cycles until the desired rank $b\in\{2,3,4\}$ is reached. This preserves the vertex set, lowering rank by one at each deletion. Prune isolated vertices and leaves, which preserves rank. For a connected surviving component of rank one the graph is a cycle, by minimum degree two and the degree sum. If several components survive, add their bounds. Explicitly at total rank 2 use $2g$, at rank 3 use $3g$ or $g+A_2$, and at rank 4 use $4g,2g+A_2,2A_2$ or $g+A_3$. These imply the stated lower bounds, including both refinements, and give strictly more than 15 in the rank-4 equality question. This argument proceeds in increasing rank.

In a connected survivor of rank $b\ge2$, suppress degree-two vertices, keeping the positive length of each resulting edge. The resulting connected multigraph has at most $2(b-1)$ vertices by summing degrees minus two, and at most $3(b-1)$ edges. A loop or repeated edge does not obstruct drawing a planar underlying simple graph. For $b\le3$ there are at most four vertices, hence planarity. For $b=4$ the only possible nonplanar case is $K_{3,3}$. Here are the details. A simple graph on at most five vertices with at most nine edges embeds in $K_5$ minus an edge, drawable by placing the two nonadjacent vertices on opposite sides of a triangle. On six vertices a vertex of degree at most two can be deleted, joining its two neighbours if needed, leaving at most nine edges on five vertices. Subdividing that joining edge or drawing a parallel path restores the vertex in a plane drawing. Otherwise all six degrees are three and the graph is simple cubic. Its complement is two triangles or a six-cycle. The first gives $K_{3,3}$ and the second gives two triangles joined by a matching, drawable as nested triangles. In the nonplanar case all nine edges have already been used, leaving no loops or repetitions.

In the planar case draw the original survivor before suppression. It has $b+1$ faces, as follows by starting with a spanning tree with one face and inserting the remaining edges, each splitting a face. Every face boundary walk contains a cycle because minimum degree two rules out an immediate reversal, including at the closing vertex. A walk without immediate reversals in a tree cannot close, as a vertex farthest from the starting vertex would force a reversal. The sum of boundary lengths counts each edge twice, whence $2e\ge(b+1)g$. Since $v=e-b+1$ this proves (5) for planar survivors. For the two refinements, if the designated vertex disappeared there is already one extra vertex. If there is a cut vertex, two sides together with that vertex each contain a cycle, since a tree with at least two vertices needs two leaves and only the cut vertex could be a leaf. This gives at least $2g-1$ vertices. Otherwise each face boundary is a cycle. Indeed a repeated vertex on the same face would allow an arc inside that face from one occurrence to the other, closing at the vertex and separating two nonempty groups of its incident edges. Deleting the vertex would disconnect the graph. At least two faces then contain the designated vertex, so $2e\ge(b+1)g+2$, proving the refinements.

For $K_{3,3}$ the nine choices of two rows and two columns give nine four-cycles, each edge used four times. Hence $4e\ge9g$ before suppression, proving the last bound. At $g=8,v=15$ the planar case needs at least 17 vertices. The nonplanar calculation is tight and no pruning occurred, so every subdivided four-cycle has length 8. If the original rank was greater than 4, it has minimum degree at least two since the surviving subdivision spans. It must have a degree-two vertex by the breadth-first bound below, as $15<M(8)=30$. Each such vertex is on a cycle in the spanning subdivision. Delete an incident cycle edge first, then reduce to rank 4. Pruning now loses a vertex, impossible. This proves the equality assertion.

**Breadth-first bound.** Minimum degree at least three and girth at least $g$ require at least
$$M(2i)=2\cdot2^i-2,\qquad M(2i+1)=3\cdot2^i-2$$
vertices. In the even case grow two rooted trees away from the endpoints of an edge to depth $i-1$, omitting the starting edge. Every vertex before the last level has at least two new children. A repeated vertex would give a cycle of length at most $2(i-1)+1$. The two trees give at least $2(1+2+\cdots+2^{i-1})$ vertices. In the odd case grow from one vertex with at least three first neighbours and at least two children thereafter to depth $i$. A repetition gives a cycle of length at most $2i$. The count is at least $1+3(2^i-1)$. Consequently when $v<M(g)$ one can repeatedly delete vertices of degree at most two, since the same obstruction applies to every remaining subgraph. For $g\ge4$ and $v\ge3$ this gives $e\le2v-4$ by stopping at three vertices with at most two edges.

### 2.4. Growth with specified attachments

Let $S$ be a core of size $t\ge5$, missing $p=C(t)-e(S)\le2t-7$ edges. Then it has cores of all orders $3,\ldots,t$. For any two marks $a,b$ in $S$, possibly equal, and any $4\le r\le t-1$, one can select $r$ vertices containing the marks so that each unmarked vertex has at least two neighbours in the selection. Each mark needs at least one neighbour there if they differ, and none if they coincide. If $p\le t-3$, this works from $r=3$.

First, $C(t)-(2t-7)>t^2/4$ because $t^2-10t+28=(t-5)^2+3>0$, giving a triangle. Any starting set of size $i$ between 3 and $t-2$ can grow one vertex with at least two neighbours in the current set. Otherwise at least $(t-i)(i-1)\ge2(t-3)$ edges are missing, the minimum occurring at an endpoint by concavity. This proves the unmarked assertion, using $S$ itself at the last size. Growth preserves all marked conditions too.

For distinct marks a common neighbour gives a start of size 3. If $p\le t-3$ it exists since its absence costs at least $t-2$ missing edges. Otherwise, in the absence of a common neighbour the two neighbourhoods excluding each other have disjoint positive sizes $y,z$. With no edge between them at least
$$2(t-2)-y-z+yz=2t-5+(y-1)(z-1)$$
edges are missing. A joining edge therefore gives a four-vertex path with the marks at its ends.

For equal marks a triangle through $a$ works. If its neighbourhood of size $y\ge2$ is independent, at least $t-1-y+C(y)\ge t-2$ edges are missing, impossible under the stronger assumption. Under the weaker assumption take a neighbour $v$ of $a$. A triangle containing $v$ together with $a$ works. If none exists, the $z\ge1$ neighbours of $v$ other than $a$ are independent and disjoint from the closed neighbourhood of $a$. Counting nonedges at $a,v$ and in the two independent sets gives at least
$$C(y)+C(z)+(t-1-y)+(t-1-y-z)\ge2t-3+C(y)-2y\ge2t-6,$$
a contradiction. The inequalities use $C(z)-z\ge-1$ and $C(y)-2y\ge-3$ for integers. This proves the lemma.

**Consequence.** If this core is closed in an $m$-core-free graph and $t=m-1$ or $m-2$, the contraction has girth at least $g=m-2$. An outside cycle of length $i\le m-3$ would combine with an $(m-i)$-core in $S$. A cycle through the contracted vertex of length at most $m-3$ gives an outside path on $2\le j\le m-4$ vertices. Choose $m-j$ vertices in $S$, marking the two attachment points. Use all of $S$ if $m-j=t$. The path ends gain one neighbour each, distinct marks gain one each, and coinciding marks gain two. The union is an $m$-core. If $p\le t-3$ the same calculation includes $j=m-3$, so cycles through the contracted vertex have length at least $g+1$.

### 2.5. Numerical upper bounds

The verifier uses two bounds $P_i(v,r)$ for $X(v,r)$ with $i=2,3$. Apply the first applicable rule.

1. Use $C(v)$ if $v<r$, then $\lfloor v^2/4\rfloor$ if $r=3$, then (3) if $v\le2r-3$.
2. For $r\ge6$ and $v\le D(r)$ use (1) with $N=v-r+1$. At stage 2 this is always an induction hypothesis with $r<m$.
3. Only at stage 3, for $r\ge10$ and $v\le3r-7$, use (2) with $N=v-r+1$. In the proof of (2) this is always for $r<m$.
4. Use the extra table cells in §1, with the stated stage cutoffs. Otherwise for $r=4$ take the floor of the four-cycle bound.
5. In every other case use $\lfloor vP_i(v-1,r)/(v-2)\rfloor$. This holds by summing the edge counts after deleting one vertex in all $v$ ways, counting every edge $v-2$ times.

These rules terminate because the last rule decreases $v$. The occurrence of (1) or (2) in its own stage is justified by strong induction on the forbidden order, never by a conjectured extrapolation.

## 3. Proof of Theorem 1 — PROVED

### 3.1. The split

The base $6\le m\le9$ is given by (3) and §1. Let $m\ge10$ and assume (1) at all smaller orders at least 6. The point $N=m-2$ is (3). For $m-1\le N\le J(m)$ put $\epsilon=[N=J(m)]$ and assume $H$ avoids $m$ and
$$e(H)\ge E=C(m-1)+N+2+\epsilon.$$
There is some core of order below $m$. Otherwise the girth is at least $m+1$. We have $n<5m/2<M(m+1)$ and $2n-4<E$, contradicting the peeling bound. The latter inequality follows from $E-(2n-4)=C(m-1)-2m+8-N+\epsilon>0$ using $N\le(3m-7)/2$. For the former, $M(11)=94$ and each unit increase of girth multiplies $M$ by at least $4/3$, faster than the linear bound grows.

Choose a core $S$ of maximum order **among orders below $m$**, not just inclusion-maximal. Put
$$t=|S|=m-d,\quad U=V(H)\setminus S,\quad u=N+d-1,\quad s=e(S),\quad b=e(U).$$
There are no core orders in $[t+1,m]$. In particular $S$ is closed, so
$$s+b\ge B=E-u=C(m-1)+3-d+\epsilon.\tag{6}$$
If $d\ge4$, the contraction has girth at least $d+1$. An outside cycle of length at most $d$ can be united with $S$, and one through the contracted vertex of length at most $d+1$ can be lifted. Thus with $w=u+1$,
$$s\ge E-\lfloor w\sqrt{w-1}/2\rfloor.$$
For $10\le m<200$ the verifier checks that this exceeds $C(t)$ for $t<7$, and $t^2/4$ for $t\ge7$, for all $N$ and $3\le t\le m-4$. For $m\ge200$ the subtracted term is less than $(2.5m)^{3/2}/2\le0.14m^2$, while $E>0.49m^2$. Hence $d\ge4$ requires $t\ge7$ and $s>t^2/4$.

### 3.2. Excluding dense cores

Suppose $t\ge7$ and $s>t^2/4$. We prove impossibility also for **any closed** core of order $m-1$ or $m-2$, without maximality in those two cases. Put $R=m$ for $d=1,2$, and $R=t+1$ otherwise. Then $[R,m]$ is forbidden. Set $h=\lfloor(R+2)/2\rfloor$. The dense-orders lemma gives all core orders $3,\ldots,h$ in $S$, with one possible exception when $d=2$ and $m$ is even. Then $h=m/2+1$ and $t=2h-4$. We have $C(h-1)+t-h+1<t^2/4$ because $m^2-10m+24>0$, so (3) supplies that order too.

For $R-h\le j\le m-3$, the order $i=\max(3,R-j)$ belongs to $[3,h]$ and $i+j\in[R,m]$. Hence $U$ has no such $j$-core. Put $L=R-1-h$, so $2L\le m-3$. If $L<2$ there are no cores below $L+1$, and all possible orders $3,\ldots,m-3$ are excluded. Otherwise apply the interval lemma with $a=L+1,g=m-2$. In both cases the union $Q$ of the small cores in $U$ has size $x\le L$, and every core not contained in it has order at least $m-2$.

Suppose $x>0$. Then $x\ge3$. Contracting $Q$ in $U$ gives a graph on $w=N+d-x$ vertices of girth at least $g=m-1-x$. Order $r=R-x$ is absent in $S$ by taking the union with $Q$. Since $r\ge h+1$ and $x\ge3$, $4\le r\le t\le2r-4$. By (3) and (6), the contraction has at least
$$E-u-C(r-1)-t+(r-1)-C(x)\tag{7}$$
edges. This is at least $2w-3$. For $d=1,2$ it equals $x(m-2-x)+2+\epsilon$ and
$$x(m-x)+2+\epsilon\ge3m-7+\epsilon\ge2N+1\ge2N+2d-3.$$
Here $3\le x\le\lfloor(m-3)/2\rfloor$ and the middle inequality uses the extra unit at $N=J(m)$. For $d\ge3$ start at $d=1$ keeping $m,N,x$ fixed and use the expression with $R=t+1$ at every step of this algebraic comparison. Increasing $d$ by one raises (7) by $t-x-2$ with $t$ the old order. This is at least two because the final order is at least seven and $x\le t-\lfloor(t+3)/2\rfloor$ at that final order. The required $2w-3$ increases by two.

**Corrected Moore check (E1).** What is needed is $w<M(m-1-x)$. For $10\le m<200$ the verifier checks this for each $1\le d\le m-7$, $3\le x\le R-1-h$ at the largest $N=J(m)$. It also checks (7) there. These are the worst cases because $w$ and $2N-\epsilon$ are nondecreasing in $N$. For example $m=10$ gives at most $w=10$ when $g=6$, and $M(6)=14$. The stronger claim $M(\lceil(m+1)/2\rceil)>5m/2$ fails at $m=10,\ldots,15$. It holds from 16 onward since $M(9)=46$ works at 16 and 17, and increasing $m$ by two raises $M$ by a factor at least $4/3$. Thus in the tail $w<5m/2<M(g)$ as $x\le(m-3)/2$. Now $w\ge3$ and $g\ge4$, so peeling gives at most $2w-4$ edges, a contradiction.

Therefore $x=0$ and $U$ has girth at least $m-2$. For $d\ge3$ peel $d-3$ vertices of degree at most two. Here $u<M(m-2)$ since $M(8)=30>25$, and the same growth comparison works with $5m/2$. The remaining $N+2<2m-6$ vertices have rank at most two by (5), giving
$$E-u-C(t)\le b\le N+3+2(d-3).$$
At $d=3$ the left side is $2m-5+\epsilon>N+3$ by $N\le(3m-7)/2$. Each further increase of $d$ raises that side by $t-2>2$ with $t$ the old order. This excludes $d\ge3$.

For $d=2$ we have $b\le u+1$ by (5). Thus
$$p=C(t)-s\le2u+1+C(t)-E=N+3-m-\epsilon\le m-5=t-3.$$
The last inequality uses $N-\epsilon\le J(m)-1\le2m-8$. Section 2.4 gives girth at least $m-2$ after contracting $S$. On $N+2<2m-6$ vertices this gives at most $N+3$ edges, whereas $E-C(t)=N+m+\epsilon$.

For $d=1$, $b\le N+1$ similarly, so $p\le N-1-\epsilon\le2m-9$. The contraction has girth at least $m-2$ and $N+1<2m-6$ vertices. Its rank is at least $E-s-N=p+2+\epsilon$, and at most two. Thus $p=\epsilon=0$. By §2.4 the cycles through the contracted vertex have length at least $m-1$. The designated-vertex refinement in (5) gives $N+1\ge\lceil3(m-2)/2\rceil=J(m)+1$, contradicting $\epsilon=0$.

### 3.3. The sparse maximum-order case

Only $d=1,2,3$ and $s\le t^2/4$ remain. We force cores of every order $a,\ldots,h$ in $U$, where
$$
(a,h)=\begin{cases}
(4,\lceil(m+2)/2\rceil)&10\le m<200,\\
(\lceil m/4\rceil,\lfloor13m/20\rfloor)&m\ge200.
\end{cases}
$$
For the finite part start at $s_0=\lfloor t^2/4\rfloor$. If $s\le s_i$, then $b\ge B-s_i$. For each $3\le r\le m-3$ with $P_2(u,r)<B-s_i$, there must be an $r$-core in $U$, so $S$ avoids order $m-r$. Replace $s_i$ by the minimum of itself and all such $P_2(t,m-r)$. This is a valid upper bound for $s$. In all 28,785 triples the verifier finds $B-s_i>\max_{a\le r\le h}P_2(u,r)$ immediately or after one strict reduction.

For $m\ge200$ we have $u\le1.5m-1.5$ and $b\ge C(m-1)-(m-1)^2/4\ge0.245m^2$. For any $r$ in the interval, $r\ge50$. If $u\le D(r)$ then $P_2(u,r)\le r^2/2+u+2<0.22m^2$. Otherwise average over the $D(r)$-subsets. The bound at $D(r)$ is $C(r-1)+J(r)+2\le r^2/2$, and $D(r)\ge2.4r$, $D(r)-1\ge2.38r$. **Corrected averaging (E2)** gives, if $r$ is avoided,
$$ b\le\frac{C(u)}{C(D(r))}\frac{r^2}{2}
=\frac{u(u-1)r^2}{2D(r)(D(r)-1)}
\le\frac{u(u-1)}{2\cdot2.4\cdot2.38}<0.197m^2.$$
This is impossible and proves the interval claim.

By the interval claim, $S$ avoids all core orders in $[m-h,m-a]$. Set $L=m-1-h$, so $2L\le m-a$. As before the union $Q$ of the cores of order at most $L$ in $S$ has size $x\le L$. Every core in $S$ outside this union (meaning not contained in it) has size at least $m-a+1$.

If $x=0$, the girth in $S$ is at least $g=m-a+1$, and $2t<3g-2$. For $m<200$ this is checked in the script, and in the tail $g\ge3m/4$. By (5) there is at most one independent cycle. Since $S$ has minimum degree two, $s=t$ and $S$ is one cycle.

If $x>0$, then $3\le x\le L$ and $Q$ is closed in $S$ as $x+1\le m-a$. Contracting $Q$ leaves $w=t-x+1$ vertices and girth at least $g=m-a+2-x$. We have $w<2g-2$, so (5) yields
$$s\le C(x)+w+1,\qquad b\le P_2(u,m-x).$$
The second inequality uses the fact that $Q$ itself is a core. Their sum is strictly below $B$. For $m<200$ the verifier checks $g\ge3$, $w<2g-2$ and the strict inequality for each $x$. For $m\ge200$, $x\le0.35m$, so $2g-2-w\ge m-2a+2-x>0$ and $u\le D(m-x)$. Hence the sum is at most
$$ C(x)+t-x+2+C(m-x-1)+u-(m-x-1)+2
  =C(m-1)-x(m-1-x)+u+5-d.$$
This is less than $B$ since $x(m-1-x)\ge3(m-4)>u+2$. We have proved $s=t$.

**Switching cores.** From (6),
$$b\ge A=B-t=C(m-2)+1+\epsilon>P_2(u,m-2).$$
For $m<200$ the last comparison is checked in the script. In the tail $u\le1.5m$ lies in the band for $m-2$, and $C(m-3)+u-m+3<A$. Thus $U$ has an $(m-2)$-core. This already excludes $d=3$ by maximality of $t$.

Grow this core **inside $U$** to a closed core $K$ there. Write $l=|K|\in[m-2,t]$. At most $C(u-l)+(u-l)=C(u-l+1)$ edges in $U$ are not internal to $K$, so
$$e(K)\ge y=A-C(u-l+1)>l^2/4.$$
Moreover if $d=1$ and $l=m-2$, then $y+2>(m-1)^2/4$. The verifier checks both comparisons in the finite range. In the tail $u-l+1\le m/2+3$, so $y\ge C(m-2)+1-C(m/2+3)>(m-1)^2/4$ by expansion.

If $l=m-1$ we have the desired dense core. If $l=m-2$ and a vertex anywhere in $H-K$ has two neighbours in $K$, adjoining it forces $t=m-1$ and gives a dense $(m-1)$-core by the extra comparison. In the remaining case $K$ is closed in **all of $H$**, and §3.2 excludes this dense $(m-2)$-core. This proves DC$(m)$ in the induction step. The dense $(m-1)$ case of §3.2 now contradicts the assumed edge count.


## 4. Attainment, including the third threshold — PROVED

**Bridge construction.** Join a disjoint clique $K_{m-1}$ and graph $B_0$ by a single edge. Suppose $B_0$ has girth at least $k=m-2$ and has no $m$-core. Then a core meeting both sides uses at least three clique vertices. A single clique vertex would have at most one neighbour, and with two the one away from the bridge would have at most one. The outside part must contain a cycle, since in a nonempty forest there is an isolate or there are two leaves, and only one vertex can gain one neighbour across the bridge. Hence a mixed core has order at least $3+k>m$. Neither side alone supplies an $m$-core. With $N$ vertices in $B_0$ the saving is $e(B_0)-N+1$.

Use the cycle $C_k$ for saving 1 and add leaves to extend the range. For $k\ge7$ use a theta with three internally disjoint paths of lengths $\lfloor k/2\rfloor,\lceil k/2\rceil,\lceil k/2\rceil$ for saving 2. It has $J(m)$ vertices and $J(m)+1$ edges. Its cycles have lengths $k$ or $k+1$. In the theta alone any core uses whole paths because each internal vertex has degree two, so is a cycle or the entire theta, whose order exceeds $m$ for $k\ge7$. This argument does not assume that the restriction of a mixed core to the theta is itself a core. For $k=4,5,6$ the required saving 2 follows from the exact cells. This completes the lower bounds on $X$ for (1).

**Third saving.** Here is the construction described in §5 of `materials2/referee_review.md`, with its verification. Subdivide $K_4$ with opposite edges of equal positive lengths $x,y,z$ (length counts edges). Choose
$$
(x,y,z)=
\begin{cases}
((k-1)/2,(k-1)/2,1)&k\ge7\text{ odd},\\
(k/2,k/2-2,2)&k\ge8\text{ even}.
\end{cases}
$$
The lengths sum to $k$, are at most $k/2$, and none equals $k/2-1$. The graph has $2k$ edges and $2k-2$ vertices. In a core all used paths are whole. At branch vertices we therefore see a nonempty subgraph of $K_4$ with minimum degree two on its used vertices. It uses three vertices and is a triangle, or uses all four and has four, five or six edges. With four edges each degree is two and it is a four-cycle. With five it omits exactly one edge. Thus the possible core orders are
$$ k,\qquad 2(k-x),\qquad 2k-1-x,\qquad 2k-2,$$
with $y,z$ substituted for $x$ too. In the five-edge case we omit the $x-1$ internal vertices of a path. The cycles have length at least $k$. The four-cycle order could equal $k+2$ only for $x=k/2-1$, and the five-edge order only for $x=k-3>k/2$. The other two orders differ from $k+2$ since $k\ge7$. The bridge construction gives exactly the third saving. For $k=6$ this particular family fails. Positive triples summing to 6 with maximum at most 3 are permutations of $(1,2,3)$ or $(2,2,2)$, both using 2. The table still gives the third saving at $q=10$.

**Small deviations.** The actual savings starting at $q=k$ and ending at the first 3 are respectively $(1,1,2,3)$, $(1,3)$, $(1,2,2,3)$, $(1,1,2,2,3)$, $(1,1,2,2,3)$ for $k=2,3,4,5,6$. These follow by subtracting the baseline from the exact complements, with earlier points covered by (3). At $k=4$ the entire proposed subdivision would have order $2k-2=k+2$. At $k=5$ its only possible triple up to order is $(2,2,1)$, and omitting a length-two edge gives $2k-1-2=k+2$. Thus the natural construction hits the forbidden order. It is the table upper bound on $X$ that rules out **every** competing construction at $q=6,8$ respectively. The corrected third thresholds are 7 and 9.

## 5. A common exclusion argument for Theorem 2 and stability — PROVED

The next argument is separate from the induction proving (1). It uses the following three settings. Write $h_0=\lceil k/2\rceil=\lfloor(m-1)/2\rfloor$, and $E=C(m-1)+N+\lambda$. In each setting suppose $H$ is $m$-core-free and $e(H)\ge E$.

| setting | $N$ | $\lambda$ | extra hypothesis |
|---|---|---|---|
| T | $2m-7,2m-6$ | $3+[N=2m-6]$ | $m\ge10$ |
| W | $2\le N\le m-3$ | $2-h_0$ | $m\ge6$, $H$ has minimum degree at least two |
| D | $m-2\le N\le J(m)$ | $3-h_0$ | $m\ge10$, $H$ has minimum degree at least three |

First run the proof for T only, inducting on $m\ge10$. The only stage-3 bound using (2) is on an order $r$ with $10\le r<m$. Thus at $m=10$ no instance of (2) is needed. The two endpoint exclusions imply all intermediate upper bounds by adding leaves up to $N=2m-7$. Together with §4 this proves (2) at that induction step. Only after that induction do we use the argument for W, then D. The proof of D will use W at parameter $m-2$.

In T or D there is a core of order below $m$. Otherwise the girth is at least $m+1$, and $n<3m<M(m+1)$ by §2.3 and growth from $m=10$. The resulting bound $2n-4<E$ follows from
$$E-(2n-4)=C(m-1)-2m+6-N+\lambda\ge C(m-1)-4m+15-h_0>0$$
using $N\le2m-6$. Choose a maximum-order core below $m$. As in §3 we will allow **any** closed core when $d=1,2$. For W there is a core of order $m-1$. For $m\ge7$, if this order were absent, (3) and (1) at $m-1$ would give
$$e(H)\le C(m-2)+N+1+2,\qquad \sigma(H)\le5-m<2-h_0.$$
Indeed the new outside size $N+1\le m-2\le J(m-1)$ for $m\ge7$. For $m=6,N=2$, the supplied $X(7,5)=10<12$ gives the claim. For $m=6,N=3$ we need $e(H)\ge13$ on eight vertices. Suppose order five is absent. Since $X(8,4)=11$ a four-core exists and is closed. Of the four outside vertices the $l$ attached ones are independent, since an attached edge would give a six-core. The total is at most $6+6-C(l)+l$. To reach 13 requires $l=1$ or 2, a complete four-core and at least five outside edges. Both parts then have triangles, whose union is a six-core, impossible. We use only $d=1$ for W.

Retain $S,t,d,U,u,s,b$ from §3. Set $R=m$ if $d=1,2$, and $R=t+1$ otherwise. All orders in $[R,m]$ are absent. The set $T_U$ of outside vertices having a neighbour in $S$ accounts for all crossing edges, exactly one each. In particular
$$b\ge E-s-|T_U|,\qquad B=E-u=C(m-1)+\lambda+1-d.\tag{8}$$

### 5.1. Independence and near-complete cores

If $d\ge2$, $T_U$ is independent. An edge inside it makes a core together with $S$ of size $t+2$, forbidden by $R$. For $d=1$, put $j=\lfloor(t-1)/2\rfloor$. Independence also holds if
$$s>C(t-j)+2j.\tag{9}$$
Indeed if there is an attached edge, every vertex of $S$ except possibly its two attachment points must fail to be removable while leaving a core. Removing any other vertex that leaves a core would allow the attached edge to complete an $m$-core. Each nonremovable vertex is adjacent to a degree-two vertex of $S$. Covering $t-2$ vertices needs at least $\lceil(t-2)/2\rceil=j$ such vertices. Delete $j$ of them to see $s\le C(t-j)+2j$. This proves (9).

If $T_U$ is independent and $l=|T_U|$, then $b\le C(u)-C(l)$. In D also $b\ge2l$ since each attached vertex has at least two neighbours outside $S$ and these incidences count distinct edges. Furthermore $2b\ge3u-l$, so $b\ge6u/5$ by $l\le b/2$.

For $d\le2$ we next exclude $p=C(t)-s\le2t-7$. Section 2.4 gives girth at least $g=m-2$ in the contraction.

* In W the contraction has $N+1\le g$ vertices and hence rank at most one. Its rank is at least $\lambda+p$, so $p\le h_0-1\le t-3$. The strengthened conclusion in §2.4 now forbids cycles through the contracted vertex, and outside alone there are at most $g-1$ vertices. A forest with a nonempty outside part has a vertex of degree at most one outside the contracted vertex, contradicting minimum degree two, since outside degrees are unchanged.
* In D the contraction has $u+1\le J(m)+2<2g-2$ vertices. Its edge count is at most $u+2$ by (5), whereas summing degrees of the $u$ outside vertices gives at least $3u/2>u+2$, since $u\ge8$.
* In T with $d=2$ the contraction has $N+2\le2g$ vertices. Peel down to $2g-3$ vertices at cost at most six edges since $2g<M(g)$ for $g\ge8$. At most $2g-2$ edges remain by (5). Thus there were at most $2g+4$ edges, while $E-C(t)=N+g+\lambda\ge3g>2g+4$.
* In T with $d=1$ the contraction has $N+1$ vertices and rank at least $\lambda+p$. If $N=2g-3$, there are $2g-2$ vertices, below $A_4$ since $g\ge8$. Hence $p=0$ and the rank is three. The designated-vertex refinement for rank three gives at least $2g-1$ vertices, impossible. If $N=2g-2$, the rank is at least four on $2g-1$ vertices. By (5) this requires $g=8$. The equality assertion gives rank exactly four, so $p=0$. Every vertex is on an 8-cycle, contrary to the stronger through-vertex girth in §2.4.

### 5.2. What the finite exclusion must show

For T and D we claim that **every closed core of order $m-1$ or $m-2$ must have all degrees two**, and that a maximum order below $m$ with $d\ge3$ is impossible. In D we temporarily leave the possibility $d=3,s=t$ to §6. For W we claim all remaining values of $s$ are impossible. A core of order $t$ and $s=t$ has all degrees two, and so is a union of cycles. In what follows we only need $s=t$, not connectedness. In fact the finite argument can be stated simply as follows.

| setting | $d$ | integer interval for $s$ to exclude |
|---|---|---|
| T | 1, 2 | $[t+1,C(t)-(2t-7)-1]$ |
| T | $\ge3$ | $[t,C(t)]$ |
| W | 1 | $[t,C(t)-(2t-7)-1]$ |
| D | 1, 2 | $[t+1,C(t)-(2t-7)-1]$ |
| D | 3 | $[t+1,C(t)]$ |
| D | $\ge4$ | $[t,C(t)]$ |

In this table and below $d\le m-3$. We prove exactly these exclusions, without any need for connectedness when $s=t$.

**Finite proof for $m<300$.** The function `gir(v,g)` gives the following bound $B(v,g)$ for girth at least $g$. For $g\le3$ use $C(v)$. For $v<g$ use $\max(0,v-1)$, the forest bound. Otherwise use $v,v+1,v+2$ respectively for the first applicable strict comparison $v<A_2,A_3,A_4$, by (5) and $e\le v-1+\beta$. If none applies, use the minimum of the following applicable bounds, with floors.

* $v^2/4$ for $g\ge4$.
* $v\sqrt{v-1}/2$ and $P_3(v,4)$ for $g\ge5$.
* $2+B(v-1,g)$ if $v<M(g)$, by deleting a vertex of degree at most two.

The function `impossible` scans the forbidden orders in $[3,v]$. For each maximal consecutive run $[a,g-1]$ with $a=3$ or $2(a-1)<g$, it rejects an edge lower bound greater than $B(v,g)+C(a-2)$ by (4).

Here are the exact rules for `test`, which verifies a whole interval $s\in[l,h]$ at once. Empty intervals require no test.

1. For $d\ge4$ reject if $E-h>B(u+1,d+1)$, by contracting $S$ as in §3.1.
2. Use $b_0=E-h-u$. If $d\ge2$ or $l$ satisfies (9), let $L$ be the largest $0\le L\le u$ with $C(u)-C(L)+L\ge E-h$. If none exists one may reject immediately. The code stops at zero in this case, giving $b_0>C(u)$. Otherwise set $b_0=E-h-L$. This is valid since the actual attachment count must satisfy the inequality. In D under this independence condition also take the maximum with $\lceil6u/5\rceil$. Reject if $b_0>C(u)$.
3. The mandatory orders on the two sides, allowing the empty contribution 0, include
$$I=\{0,t\}\cup\{3\le i<t:l>P_3(t,i)\},\quad
K=\{0\}\cup\{3\le i<m:b_0>P_3(u,i)\}.$$
For each $j\in[R,m]$, forbid $j-i\ge3$ in $U$ for every $i\in I$, and $j-i\ge3$ in $S$ for every $i\in K$, by taking disjoint unions. Reject if a mandatory order in $K$ is forbidden in $U$, or if `impossible` rejects either side, using $b_0,l$ as the respective lower bounds.
4. Otherwise split at $\lfloor(l+h)/2\rfloor$, testing both disjoint subintervals. A surviving singleton fails the verifier except for the special case below.

For W only these tests are performed at $N=m-3$. For a smaller $N$, after fixing $S$ one can append leaves adjacent to $S$ to reach this endpoint, preserving $s$, closure, avoidance and $\sigma$. The test for W does not use minimum degree of the enlarged graph. All other W arguments refer to the original graph. For D each $N$ is checked.

**One singleton.** The only exception is T with $(m,N,d,s)=(10,14,1,12)$, with orders 3, 4 and 6 forbidden in $S$, a condition explicitly required by the verifier. Indeed $b\ge28$ forces orders 7, 6 and 4 in $U$ by the table. A graph on nine vertices with twelve edges avoiding 3 and 4 has girth at least five and rank at least four. If the girth were six or greater, (5) would require at least 11 vertices. Fix a five-cycle. It is chordless and each of the four remaining vertices has at most one neighbour on it, since two would give a triangle or four-cycle. They induce a forest of at most three edges. Equality in $12\le5+4+3$ forces all four to attach. For any edge of that forest the two attachment points must be distinct and nonadjacent around the cycle, once again by girth. The longer arc of length three together with the attached path of length three is a six-cycle, a contradiction.

This completes the finite interval proof. It uses no assertion of optimality about a graph not covered by the stated inputs or induction.

### 5.3. Analytic interval proof for $m\ge300$

We now prove all exclusions of the table in §5.2 in the remaining range. In all settings $N\le2m-6$ and $\lambda\ge2-m/2$. For $d\ge4$ we have $t\ge7$ and $s>t^2/4$. In fact $u+1<3m$, the contraction has girth at least five, and
$$s\ge E-(3m)^{3/2}/2>0.33m^2$$
since $E\ge C(m-1)+2-m/2$ and $(3m)^{3/2}/2\le0.15m^2$. This also implies $t>0.8m$.

**Sparse case.** Suppose $s\le t^2/4$, so $d\le3$ and $u\le2m-4$. Then
$$b\ge B-s\ge C(m-1)-m/2-(m-1)^2/4\ge0.245m^2.$$
Put $a=\lceil0.30m\rceil$ and $h=\lceil0.68m\rceil$. For $a\le r\le h$, if $u\le3r-7$, the stage-3 bound is at most $r^2/2+2m+3<0.241m^2$, including the trivial case $u<r$. Otherwise average over all $(3r-7)$-sets. Since $r\ge90$ and $r<m$, (2) at the smaller parameter gives
$$X(3r-7,r)=C(r-1)+2r-3\le1.012r^2/2.$$
Also $3r-7\ge2.92r$ and $3r-8\ge2.91r$. Absence of order $r$ would give $b\le1.012u(u-1)/(2\cdot2.92\cdot2.91)<0.24m^2$. Thus every order from $a$ to $h$ occurs in $U$.

Orders $[m-h,m-a]$ are therefore forbidden in $S$. Write $x$ for the size of the union below this interval. The interval lemma applies since $2(m-1-h)\le m-a$. It gives $x\le m-1-h\le0.32m$. After deleting at most $C(x-1)$ edges if $x>0$, or none if $x=0$, the girth in $S$ is at least $m-a+1\ge0.70m$. By (5) the remaining graph has at most $t$ edges. If $x>0$, order $m-x$ is forbidden in $U$, and $u\le3(m-x)-7$ since $m-x\ge0.68m$. When $u\ge m-x-1$ we have
$$s+b\le t+C(x-1)+C(m-1-x)+u-(m-1-x)+3
=C(m-1)-x(m-1-x)+u+5-d.$$
Since $x\ge3$ and $x\le0.32m$, the loss $x(m-1-x)\ge3(m-4)$ exceeds $u+4-\lambda$, contradicting (8). When $u<m-x-1$ replace the bound on $b$ by $C(m-1-x)$, giving
$$s+b\le C(m-1)-x(m-1-x)+t-x+1<B$$
by the same $3(m-4)$ bound. Thus $x=0$ and $s=t$. For W this is impossible since $b\ge B-t=C(m-2)+\lambda-1>C(m-3)\ge C(u)$. For D this is exactly the residual case reserved for §6. For T only $d=3$ needs attention here. It gives $b\ge C(m-2)+2+[N=2m-6]$. Since $T_U$ is independent and $b>0$, at least one vertex is unattached, strengthening the bound by one. Now $u=N+2$, and by (1) at order $m-2$ the upper bound if order $m-2$ is absent is
$$C(m-3)+u-m+4=C(m-2)+u-2m+7.$$
Here $u=2m-5$ or $2m-4$, so this bound is strictly exceeded. The resulting $(m-2)$-core contradicts maximality of the order $m-3$.

**Dense case.** Suppose $s>t^2/4$. For $d\le3$ the order $t$ is at least $m-3$, and for $d\ge4$ we already have $t>0.8m$. Use $R$ as in §5 and $h=\lfloor(R+2)/2\rfloor$. The dense-orders argument of §3.2 uses only $t,d,m,R$ and (3), so supplies every order from 3 to $h$ and forbids $[R-h,m-3]$ in $U$. Let $x$ be the size of the union below that interval, $x\le R-1-h$. Deleting at most $C(x-1)$ edges when $x>0$ gives girth at least $g=m-2$ in $U$. On at most $2g$ vertices, (5) gives rank at most three since $2g<\lceil9g/4\rceil-3$. For $d>3$ delete $d-3$ vertices of degree at most two first, leaving $N+2\le2g$ vertices. This is possible since $u<3m<M(m-2)$ for $m\ge300$, by the growth bound for $M$. Therefore with $D_0=\max(0,d-3)$ we have
$$ b\le u+2+D_0+\begin{cases}0&x=0,\\C(x-1)&x>0.\end{cases}\tag{10}$$

If $x>0$, order $R-x$ is absent in $S$, and $4\le R-x\le t\le2(R-x)-4$ as in §3.2. For $d=1,2$ this gives
$$b-C(x)\ge x(m-2-x)+\lambda\ge3(m-5)+\lambda.$$
This exceeds $u+2$ since $u\le2m-5$ and $\lambda\ge2-m/2$. For $d\ge3$ use $R=t+1$ and the same comparison with $d=1$ as in (7). The lower bound on $b-C(x)$ increases by $t-x-2\ge2$ per unit step, whereas $u+2+D_0$ increases by at most two. This contradicts (10) in every case. Thus $x=0$.

For $d\ge4$ the lower bound $b\ge B-C(t)$ at $d=4$ is $3m-12+\lambda>u+3$ since $u\le2m-3$. Each further step increases it by $t-2>2$, contradicting (10). For the remaining orders $b\le u+2$.

* In W, $p\le u+2-\lambda\le m-3+h_0\le2t-7$, already excluded.
* In D, for $d=2,3$ independence gives $b\ge6u/5>u+2$. For $d=1$, (8) and (10) imply $s\ge C(t)+\lambda-u-2\ge C(t)-2m$. This implies (9), since $j=\lfloor(t-1)/2\rfloor$ gives $C(t)-C(t-j)-2j=j(2t-j-5)/2>2m$. Thus $b\ge6u/5$ again.
* In T with $d=3$, $b\ge B-C(t)=2m-4+[N=2m-6]=u+1$. If there were at most one unattached vertex, independence of $T_U$ would give $b\le u-1$. Thus at least two vertices are unattached, raising the lower bound in (8) by two to $u+3$, impossible.
* In T with $d=2$, $p\le C(t)+u+2-B=u+3-\lambda-(m-2)\le2t-7$. In T with $d=1$, $p\le N+2-\lambda=2m-8$. This implies (9) by the preceding inequality for $j$, and $b\ge B-C(t)=\lambda>0$ gives at least one unattached vertex. Consequently $p\le2m-9=2t-7$. Both bounds were excluded in §5.1.

This finishes all interval exclusions. For W there is no case left. In particular, **$G_{\rm weak}$ holds for $k\ge4$**. Every core on $k+1+N$ vertices, $2\le N\le k-1$, avoiding order $k+2$ has $\sigma\le1-\lceil k/2\rceil$.

## 6. The surviving small edge counts — PROVED

In T and D every closed core of size $m-1$ or $m-2$ has exactly as many edges as vertices, by §§5.1–5.3. For later use, if an $(m-2)$-core has any vertex with two neighbours in it, adding that vertex produces a closed $(m-1)$-core with at least $m$ edges, impossible. Thus **every** $(m-2)$-core is closed in $H$ and has $m-2$ edges. Every $(m-1)$-core is automatically closed and has $m-1$ edges.

### 6.1. T and the third threshold

Take a maximum order below $m$. Necessarily $d=1$ or 2, $s=t$. Put $\eta=[N=2m-6]$. By (8),
$$b\ge A=C(m-2)+2+\eta.$$
For $d=2$ independence implies at least one unattached vertex, so $b\ge A+1$. In both cases $A+[d=2]>P_3(u,m-2)$, checked for $10\le m<300$. For $m\ge300$, $2m-7\le u\le2m-5$ and (1) at $m-2$ gives $P_3(u,m-2)=C(m-2)+u-2m+7$, which gives the strict inequality by substitution. Thus $U$ contains an $(m-2)$-core $K$. By the observation at the start of §6, $K$ is closed even in $H$, and $e(K)=m-2$.

For $d=1$, at most $u-|K|$ edges join $K$ to the rest of $U$, so
$$ b\le m-2+C(u-m+3)\le m-2+C(m-3)=C(m-2)+1<A.$$
For $d=2$, both $S$ and $K$ are closed with $t=m-2$ edges each. Between them there is a matching by closure on both sides. Its endpoints in $S$ are independent by §5.1 applied to $K$. In any graph with every degree two, an independent set has at most half the vertices, by counting the two incident edges per vertex in that set. The matching therefore has size at most $\lfloor t/2\rfloor$. Put $w=u-t$. Among the other $w$ vertices the sets attached to $S$ and to $K$ are both independent. If the larger has size $l$ then at least $C(l)$ pairs are absent and at most $2l$ edges go to the two cores. Hence
$$e(H)\le2t+\lfloor t/2\rfloor+C(w)+3<E,$$
since $2l-C(l)\le3$ for every nonnegative integer. For the strict comparison one may use $w\le m-3$ and $E\ge C(m-1)+2m-4$. From $C(m-1)-C(m-3)=2m-5$ the lower bound for the gap is exactly $(2m-5)+(2m-4)-2(m-2)-3-\lfloor(m-2)/2\rfloor=2m-8-\lfloor(m-2)/2\rfloor>0$. Thus the upper bound holds at both endpoints. If any earlier $J(m)<N<2m-7$ had saving at least 3, appending leaves would contradict the first endpoint. Attainment follows by appending leaves to the theta up to $2m-7$ and using the subdivision in §4 at $2m-6$. This proves Theorem 2 by the induction specified in §5.

### 6.2. D and the degree-two statement

Take a maximum order below $m$. By §5 we have $1\le d\le3$, $s=t$. Thus
$$b\ge A=C(m-2)+2-h_0.$$
For $d=1$, $m-2\le u\le2m-8$, and $A\ge P_3(u,m-2)$. Indeed the band bound is $C(m-3)+u-m+3=C(m-2)+u-2m+6$, and $u\le J(m)\le2m-4-h_0$. The case $u=m-2$ gives a core directly since $H[U]$ has minimum degree at least two by closure and the hypothesis on $H$. If equality in the bound is possible with $u\ge m-1$ and $U$ has no $(m-2)$-core, apply W with forbidden order $m-2$ and parameter $k'=m-4$. The outside size there is $u-(m-3)\in[2,m-5]$ and $H[U]$ is itself a core. W bounds its saving by $1-\lceil k'/2\rceil<0$, whereas $b$ is at least the band value. This too forces an $(m-2)$-core.

For $d=2,3$ independence of $T_U$ and $A>2u-3$ imply at least three unattached vertices, since all edges otherwise meet at most two vertices. Thus $b\ge A+3$. We have $A+3>P_3(u,m-2)$ except possibly at $(m,N,d)=(11,13,3)$. The verifier checks both inequalities for $10\le m<300$. In the tail $u\le J(m)+2\le1.5m-1.5$ and $A\ge C(m-2)+2-m/2>2u-3$. The band bound there is $C(m-2)+u-2m+6\le C(m-2)+4-h_0<A+3$. For the exception $u=15,A=33,P_3(15,9)=36$. If $b\le36$ then $b=36$ and exactly three vertices are unattached. The other twelve form an independent set. Of the 36 possible crossing edges at most three are missing, since at most three edges are internal to the unattached triple. At least nine of the twelve are complete to the triple. Eight of those and the triple give an 11-core, a contradiction.

Thus $U$ always contains an $(m-2)$-core, excluding $d=3$ by maximality. For $d\le2$ the core is closed with $m-2$ edges by §6, so
$$ A\le b\le m-2+C(u-m+3)<A.$$
The final strict inequality is checked for $10\le m<300$. For the tail use $u\le J(m)+1$, giving $u-m+3\le m/2+1$ and $m-2+C(m/2+1)<C(m-2)+2-m/2$ by expansion.

This proves **$\Delta$ for $k\ge8$**. Every core with $k\le N\le Q_2$, no $(k+2)$-core and $\sigma\ge3-\lceil k/2\rceil$ has a vertex of degree two. The original DC implication alone would not give either lower-edge stability statement. The extra exclusions above are required. This proof does not establish $\Delta$ for $4\le k\le7$.

### 6.3. Consequence for the near-clique statement

This also proves NC of §4 of `materials2/blind_plateau2.md` for $k\ge8$. Suppose a core $H$ avoids order $k+2$, has $k\le N\le J(k+2)$ and $\sigma(H)\ge2$. Repeatedly delete a degree-two vertex and then peel all vertices of degree zero or one. In a step $e-v$ drops by at most one, since the first deletion costs two edges and each further deletion costs at most one. Thus at step $i$ the current graph has $\sigma\ge2-i$, extending the formula $\sigma=e-v-C(k+1)+(k+1)$ to all orders. If it still has at least $k+3$ vertices and $i\le h_0-1$, W forces its new outside size to be at least $k$, and D supplies another degree-two vertex. It cannot stop at order $k+2$ because a nonempty peeled graph is a core. After $h_0$ steps there can be at most $k+1+J(k+2)-h_0=2k$ vertices. At that point W still excludes outside sizes $2,\ldots,k-1$, since $2-h_0>1-h_0$. Hence within $h_0$ steps at most $k+1$ vertices remain. At most $k$ vertices would give $e-v\le C(k)-k$ even for the empty graph, contradicting $\sigma\ge2-h_0$ since $C(k)-k-C(k+1)+(k+1)=1-k$. So the surviving core has exactly $k+1$ vertices with at most $h_0-2\le(k-2)/2$ missing edges, as required.

## 7. Fourth threshold — PROVED in the ranges stated here

Put
$$H_4=\lceil9k/4\rceil-3+[k\equiv3\pmod4].$$
This is the fourth proposed threshold in `PROMPT.md`. We give a construction at $H_4$ for every $k\ge7$, an exclusion before $H_4$ in the near-complete case, and the full next plateau and jump for $m\ge500$ ($k\ge498$).

### 7.1. Constructions

Subdivide $K_{3,3}$ with lengths in a three-by-three matrix, indexed by the two parts. Write $k=4a+r$, $0\le r<4$. Start each entry at $a$ and add the entries of the following matrix, in residue order.
$$
0,\qquad I_3,\qquad
\begin{pmatrix}2&1&0\\1&1&0\\0&0&1\end{pmatrix},\qquad
\begin{pmatrix}0&1&1\\1&1&1\\1&1&1\end{pmatrix}.
$$
The total lengths $W$ are $9a+0,9a+3,9a+6,9a+8$. The subdivision has $W-3$ vertices and rank four. The four-cycle lengths are sums over two rows and two columns. For $r=0$ they equal $k$, for $r=1$ they are $k,k+1$ since two rows and columns contain one or two diagonal positions, and for $r=3$ they are $k,k+1$. For $r=2$ the extras, indexed by the omitted row and column, are
$$\begin{pmatrix}2&2&2\\2&3&3\\2&3&5\end{pmatrix}.$$
Thus those using the top-left path have lengths $k+1$ or $k+3$ and the rest have length $k$.

The six-cycles omit a perfect matching. Their lengths are at least $6a,6a,6a+2,6a+5$ respectively. For $r=2$ a matching takes at most four extra units and for $r=3$ at most three. All these lower bounds exceed $k+2$ in the indicated range $k\ge7$. All cycles in the subdivision arise from four- or six-cycles. A core with rank at least two has at least $\lceil3k/2\rceil-1>k+2$ vertices by (5). A nonempty graph of minimum degree two and rank at most one must be a single cycle. Thus no core has order $k+2$.

For $r=0,1,3$, $W-3=H_4$, and one bridge to the clique as in §4 gives saving four. For $r=2$, $W-3=H_4+1$. Identify one internal vertex $z$ of the top-left path with a clique vertex, using no bridge. There are $W-4=H_4$ new vertices and $W$ new edges. Any core using vertices of both graphs away from $z$ must use at least three clique vertices, since a clique vertex other than $z$ needs two clique neighbours. Its outside vertices, together with $z$, must contain a cycle by the forest argument in §4. A cycle avoiding $z$ needs at least $k$ outside vertices, and one through $z$ needs at least $k+1$ vertices including $z$. Hence there are at least $k+3$ vertices in a mixed core. This proves the construction also in this residue class.

### 7.2. Two sharper rank bounds

If a graph of girth at least $k\ge7$ has rank at least four and every cycle through a specified vertex has length at least $k+1$, then
$$v\ge H_4+1.\tag{11}$$
Use the rank-four reduction of §2.3. The disconnected cases there require at least $k+A_3$ or $2A_2$ or the other displayed sums, all at least $H_4+1$. The planar connected case needs $\lceil5k/2\rceil-3\ge H_4+1$ by the same face count. In the $K_{3,3}$ case let $W$ denote the sum of the path lengths. For any nine integer weights with all two-by-two sums at least $k$, we have
$$ W\ge \lceil9k/4\rceil+[k\equiv3\pmod4].$$
Indeed the total of the nine sums is $4W$. For $k\equiv3\pmod4$ rounding alone allows a total excess of one. However, for each fixed omitted row the three sums have even total, as each entry in the other two rows occurs twice. Each omitted row then needs at least one unit of excess over $3k$, ruling out one unit overall. If the specified vertex was pruned add one to the order $W-3$. Otherwise choose a path containing it, taking any incident path for a branch vertex. Every two-by-two sum using that path is at least $k+1$, so reduce its weight by one. Even a zero weight is allowed in the numerical inequality just proved. Hence the original $W$ is at least one larger than that bound. This proves (11).

For rank at least five we have the weaker but useful bound
$$v\ge27k/11-4.\tag{12}$$
Reduce to rank five and prune as before. Identify one vertex across components until connected. This does not create new cycles, increases no order and preserves total rank. Contract all bridges, which likewise preserves rank and cycle lengths. The resulting connected bridgeless graph has minimum degree at least two, and after suppressing degree-two vertices has at most eight vertices and twelve edges by the degree sum. Some path has length at least $e/12$, with $e$ counted before suppression. Delete its edges and internal vertices. The graph stays connected because the path is on a cycle. This also works for a path returning to its starting vertex. Rank decreases by one. The remaining graph has at least $\lceil9k/4\rceil-3$ vertices by (5), hence at least $9k/4$ edges since its rank is four. Thus $11e/12\ge9k/4$. Before the deletion the order was $e-4$, proving (12).

In particular if a closed $(m-1)$-core has $p\le m-4$ missing edges, §2.4 and (11) give $\sigma(H)+p\le3$ for $N<H_4$ and $k\ge7$. Indeed the contraction has rank at least $\sigma(H)+p$ and order $N+1$.

### 7.3. General exclusion at large orders

**Claim.** For $m\ge500$, $2m-6\le N\le H_4$,
$$X(m-1+N,m)=C(m-1)+N+3+[N=H_4].\tag{13}$$
For the lower bound use §4 with leaves, and §7.1 at the jump. For the upper bound it suffices by padding to take $N=H_4-1,H_4$. Suppose an $m$-core-free graph has
$$ e(H)\ge E=C(m-1)+N+\lambda,\qquad \lambda=4+[N=H_4].$$
Use the split notation of §3. Choose a maximum order below $m$, which exists since $n<3.25m<M(m+1)$ and $E>2n-4$. For this argument we also treat **every closed core** with $1\le d\le6$ independently of maximality, using $R=m$ for all six. For $d\ge7$ use only the maximum-order choice and $R=t+1$. In either case $[R,m]$ is forbidden. We shall show that $d\ge7$ is impossible and that all the indicated closed cores have $s=t$.

The following numerical bounds will be used. For both endpoints, $2.25m-9\le N\le2.25m-6$, hence $n<3.25m$. We have $H_4+5<27k/11-4$ by $k\ge498$. For $d\le6$, $u=N+d-1<2.25m$. For $d\ge7$, contract $S$ and use girth at least $d+1$ as in §3.1. This gives
$$s\ge E-(3.25m)^{3/2}/2>0.36m^2,$$
so $t>0.8m$ and $s>t^2/4$.

**Sparse side, $d\le6$.** Suppose $s\le t^2/4$. Put $a=\lceil0.20m\rceil$, $h=\lceil0.60m\rceil$. For $a\le r\le h$ we have $r\ge100$. If $v\le3r-7$, the bound from (2), (1), (3) or the complete graph as applicable gives
$$X(v,r)\le r^2/2+v+3<0.19m^2\qquad(v\le2.25m).$$
If $v>3r-7$, averaging at that size using (2) gives
$$X(v,r)\le\frac{1.01v(v-1)}{2\cdot2.93\cdot2.92},$$
since $3r-7\ge2.93r$, $3r-8\ge2.92r$ and $C(r-1)+2r-3\le1.01r^2/2$. This is below $0.06m^2$ for $v\le m$ and below $0.30m^2$ for $v\le2.25m$.

If $s\ge0.19m^2$, the orders $a,\ldots,h$ occur in $S$. Their complements $[m-h,m-a]$ are absent in $U$. Since $2(m-1-h)\le m-a$, the interval lemma gives a union of size $x\le0.40m$. Deleting at most $0.08m^2$ edges leaves girth at least $m-a+1\ge0.80m$. By peeling there are at most $2u$ remaining edges, since $M(\lceil0.80m\rceil)>3.25m$ by §2.3. Thus $s+b\le0.25m^2+0.08m^2+4.5m<B$ by (8), impossible.

So $s<0.19m^2$, giving $b\ge B-s>0.30m^2$ since $B\ge C(m-1)-1$. Now $U$ supplies every order $a,\ldots,h$ and $S$ has the forbidden interval. The same union has size $x\le0.40m$ in $S$, and the girth after deletion gives at most $t$ edges by (5). If $x>0$ then $s\le t+C(x-1)$, so $b>0.41m^2$. At the same time $U$ avoids order $r=m-x$. For $x\ge0.21m$ we have $0.60m\le r\le0.79m$. The preceding averaging bound applies for $u>3r-7$, and otherwise $r^2/2+u+3<0.32m^2$. Both are impossible. If $x<0.21m$, then $u\le3r-7$ and $u\ge r$. Thus
$$ s+b\le C(m-1)-x(m-1-x)+u+5-d<B,$$
because $x(m-1-x)\ge3(m-4)>u+4-\lambda$. This excludes $x>0$ and proves $s=t$.

**Dense side.** Set $h=\lfloor(R+2)/2\rfloor$. When $R=t+1$ all orders $3,\ldots,h$ follow from §2.2. When $R=m$, use §2.2 up through $\lfloor(t+3)/2\rfloor$. For any remaining $r$ up to $h$ we have $t\le2r-4$ and $C(r-1)+t-r+1\le m^2/8+m<t^2/4$ since $t\ge m-6$. Hence (3) supplies the remaining orders. As in §3.2 this forbids $[R-h,m-3]$ in $U$, so the union below that interval has size $x\le R-1-h$. Deleting at most $C(x-1)$ edges for $x>0$ leaves girth at least $k$. Peel $\max(0,d-6)$ vertices at cost at most two each as $M(k)>3.25m$. The remaining order is at most $H_4+5$, hence rank at most four by (12). We get
$$b\le u+3+\max(0,d-6)+\begin{cases}C(x-1)&x>0,\\0&x=0.\end{cases}$$

For $x>0$ set $r=R-x$. Here $r$ may exceed $t$ when $d\le6$. In that case $s\le C(t)\le C(r-1)$ and the trivial bound is needed. In all cases $s\le C(r-1)+\max(0,t-r+1)$, by (3) when $r\le t$, since $r\ge h+1$. For $d\le6$ this gives
$$b-C(x)\ge x(m-2-x)+\lambda-\max(0,d-1-x)\ge3(m-5)+\lambda-2>u+3.$$
For $d\ge7$ compare using $R=t+1$ from $d=1$ as in (7). The bound on $b-C(x)$ at $d=1$ is $x(m-2-x)+\lambda$, and it increases by $t-x-2\ge2$ at each step, using $t>0.8m$ and $x\le t-\lfloor(t+3)/2\rfloor\le(t-2)/2$ at the final step. The upper bound increases by at most two. Thus $x=0$. Now $b\le u+3+\max(0,d-6)$. At $d=4$, $B-C(t)=3m-12+\lambda>u+3$ and the same comparison as $d$ increases, with increment $t-2$, excludes all $d\ge4$.

We remain with $d\le3$, $b\le u+3$ and girth in $U$ at least $k$. Put $l=|T_U|$ and $w=u-l$. If $d=3$, a path on three outside vertices with both ends attached gives an $m$-core together with $S$. Thus each vertex in $U$ has at most one neighbour in $T_U$. For $d=1,2$ the same conclusion holds for the following reason. We have $p=C(t)-s\le u+3+C(t)-B\le2.25m+3$. At most four vertices of $S$ have degree at most three, since five would cost at least $5(t-4)-10>2.25m+3$ missing edges. Avoid those vertices, all their neighbours and the two attachment marks, at most 18 vertices. Delete $3-d$ other vertices. Every low-degree vertex keeps all its neighbours and every vertex of degree at least four loses at most two. Thus the remaining $m-3$ vertices form a core containing the marks, again forbidding such a three-vertex path.

Consequently $T_U$ induces at most $l/2$ edges, there are at most $w$ edges from it to the rest of $U$, and that rest has at most $2w$ edges by peeling. Hence
$$b\le l/2+3w=u/2+5w/2,\qquad b\ge B-C(t)+p+w.$$
For $d=3$, $B-C(t)=2m-7+\lambda\ge2m-3$. For $d=1,2$ if $p>2t-7$, then $B-C(t)+p\ge2m-4$. In each of these cases $b\le u+3$ gives $w\le u-2m+7\le0.25m+7$, hence $b\le1.75m+18<2m-4$, impossible.

We are left with $d=1,2$ and $p\le2t-7$. By §2.4 the contraction has girth at least $k$, and by (12) its rank is at most four. If $d=2$ it has at least $N+\lambda+k$ edges on $N+2$ vertices, impossible. If $d=1$ its rank is at least $\lambda+p$, so $p=0$ and $N=H_4-1$. But then (11) with the contracted vertex designated gives $N+1\ge H_4+1$, a contradiction. This proves the dense exclusion.

**Removing three cores.** Every closed core of order in $[m-6,m-1]$ has as many edges as vertices. In fact every core in that range is already closed. Otherwise growing it in $H$ until closed would strictly increase edges minus vertices, which starts nonnegative, a contradiction. A first such core exists by the maximum-order analysis. Delete it and then repeat on the remaining graph as follows. Each deletion costs at most the number of vertices then present, by closure and the internal edge count. After deleting $i=1,2$ cores the remaining order $v$ is at most $(3.25-i)m+6i$ and at least $n-i(m-1)\ge m-6$. The two deletions together cost at most $5.5m+6$. Therefore after either step there are at least
$$E-5.5m-6\ge m^2/2-4.75m-10$$
edges. To force a core of order $m-6$ we use the more precise count after each step. After one, $e\ge E-n=C(m-1)-m+1+\lambda$, and $v\le2.25m+6$. After two the displayed bound suffices with $v\le1.25m+12$. In both cases $v\le3(m-6)-7$, so the bound if order $m-6$ were absent is
$$ C(m-7)+v-(m-7)+3\le m^2/2-8.5m+38+v.$$
At the first step this is at most $m^2/2-6.25m+44$, at the second at most $m^2/2-7.25m+50$. Each is strictly below the corresponding edge lower bound for $m\ge500$. Thus we can indeed remove a second and third such core. After three removals at most $0.25m+18$ vertices remain and the total cost is at most $6.75m+18$. But $C(0.25m+18)+6.75m+18<E$ for $m\ge500$. This final contradiction proves (13).

**Scope.** For $7\le k<498$ §7.1 gives the construction and (11) gives the stated restricted upper bound before $H_4$. The proof of (13) is not asserted in that range. The supplied older tables already give the first saving of four at $q=8,10,12$ for $k=4,5,6$ respectively.

## 8. Completing the third threshold at $k=7$ — PROVED

This section proves $X(20,9)\le43$ without using that table entry. The lower bound follows from §4. Suppose there is a graph on 20 vertices avoiding order 9 with at least 44 edges. Delete edges down to **exactly** 44, which preserves avoidance. It has minimum degree at least three, as otherwise deleting a vertex leaves at least 42 edges against $X(19,9)=41$. There is a core of order below nine by the girth and peeling bounds, since $20<M(10)$ and $44>2\cdot20-4$.

Use the notation and split of §5 with $m=9,N=12$. For $d=1,2$ take any closed core of that order. For $d\ge3$ use a maximum order below nine. If $d=1,2$ and $p\le2t-7$, the contraction has girth at least seven by §2.4. For $d=1$ it has rank at least four on 13 vertices. This is impossible. The planar and disconnected bounds in §2.3 give at least 15 vertices, and the $K_{3,3}$ parity calculation of §7.2 gives at least $\lceil63/4\rceil+1-3=14$, even without a designated vertex. For $d=2$ the contraction has 14 vertices. Peel three vertices since $M(7)=22$. The remaining 11 vertices have rank at most two by (5), so the original contraction had at most $12+6=18$ edges, contrary to $44-C(7)=23$.

**First screening.** For the remaining ranges use the T intervals and rules in §5.2. When the attachment set is known to be independent the minimum degree gives $b\ge2|T_U|$, so $3b\ge2(44-s)$ by the exact edge count. Furthermore for $d\ge3$ no two attached vertices can have a common neighbour in $U$, since the resulting three-vertex path with $S$ would have forbidden order $t+3$. Each has at least two neighbours in $U$. Thus $2|T_U|\le u$ and $b\ge44-s-\lfloor u/2\rfloor$. These are the two additional lower bounds in mode `small`, substituting the upper endpoint of a tested interval for $s$. The only singletons left are
$$ (t,s)=(8,9),(8,11),(8,12),(8,13),(8,16),(7,10),(7,11),(7,12).$$
The case $d\ge3$ has therefore been excluded, while $s=t$ was set aside for $d=1,2$.

**Enumeration on at most eight vertices.** For the eight pairs just listed the function `graphs` uses a nondecreasing list of target degrees in $[2,t-1]$ summing to $2s$. Every candidate admits such a labelling. At vertex $i$, the edges to earlier vertices are fixed. Choose the remaining required neighbours from later vertices still below their target degrees. Partition these eligible vertices by target degree and their exact sets of earlier neighbours. In each class use its first $j$ vertices for each possible count $j$, with the counts summing to the required number. This loses no possibility up to isomorphism. In any completion one can permute the as-yet unprocessed vertices within each class to put its chosen neighbours first, without changing any fixed edge or target degree. The same argument at the next step proves coverage by induction. Viable choices never exceed a target and each completed vertex meets its target exactly. The numbers of leaves of this enumeration, allowing isomorphic repetitions, in the displayed order are
$$129,\ 1795,\ 2479,\ 3025,\ 2931,\ 199,\ 205,\ 199.$$

For each candidate the function `profiles` inspects all subsets. It records its core orders $I$, and for $i=6,7$ records pairs of marks, equal allowed, admitting an $i$-set with the degree conditions of §2.4. With no vertices of degree below two in the subset all pairs inside work. With one deficient vertex it can be the repeated mark, or a single mark if its degree is one. With two deficient vertices both must be marked and each must have degree one. More deficient vertices are impossible for such a pair. Thus all pairs are covered exactly when there are $C(t+1)$ distinct unordered pairs with repetition recorded.

For each integer $l=0,\ldots,u$ use $b=44-s-l$ and the following necessary conditions.

1. Every order $9-i\ge3$ with $i\in I$ is absent in $U$. Check $b\le P_3(u,9-i)$ and the interval test of §5.2 for these forbidden orders together with 9.
2. If all mark pairs are covered at size 6, there is no path on three vertices between attachments. Indeed its endpoints' marks can be supplied by those six vertices, giving a nine-core. Thus $2l\le u$ by the disjoint-neighbour argument.
3. If all mark pairs are covered at size 7, there is no edge between attachments by the same path argument with two vertices. Thus $2l\le b\le C(u)-C(l)$.

The verifier checks that every survivor has $t=8,s=9,b\ge29$. Hence every eight-core has at most nine edges, including the previously set-aside $s=t$ case. But $b\ge29>X(12,8)=26$ gives another eight-core in $U$. This core is closed, and so $b\le9+C(12-8+1)=19$. Therefore no survivor exists.

**The cases $s=t$.** We have now established that every closed core of size seven or eight has exactly its order in edges. Every seven-core must be closed, for adjoining one vertex with two neighbours would create an eight-core with at least nine edges. If a maximum order below nine is eight, $b\ge44-8-12=24>X(12,7)=22$. A seven-core in $U$ then gives $b\le7+C(6)=22$, impossible. If that maximum is seven, $u=13$, and $T_U$ is independent. There must be at least one unattached vertex since $b\ge44-7-13=24>0$, so $b\ge25>X(13,7)=24$. Two disjoint closed seven-cores now give the matching bound of §6.1, namely at most $14+3+C(6)+3=35$ edges, again impossible. This proves the asserted upper bound and completes the third threshold for all $k$.

## 9. Reproduction and scope — PROVED check results

Run from the directory containing the prompt with assertions enabled.

```sh
python3 -B work/verify2.py
```

The verifier reads only the older exact table. It uses integer arithmetic, including integer square roots for floor bounds, and bit masks to check the small cores. The first part covers the dense inequalities and the four finite checks of §3. The second part covers §8, the finite interval exclusions, and the numerical comparisons in §6. A surviving interval is recursively split until rejected or reduced to a singleton. All exceptional singleton rules are stated in §§5.2 and 8. The counts below are numbers of tests, not numbers of graphs unless explicitly labelled as such.

| check | count |
|---|---:|
| dense parameter triples in Theorem 1 | 1,221,320 |
| actual contracted Moore comparisons at maximal $N$ | 594,510 |
| short-order inequalities | 1,230,915 |
| forced intervals in §3.3 | 28,785 |
| nonempty unions in §3.3 | 1,810,320 |
| possible grown orders in §3.3 | 28,785 |
| order-nine screening intervals / retained singletons | 30 / 8 |
| T intervals / nine-vertex special cases for $m\ge10$ | 140,046 / 1 |
| W intervals | 5,682 |
| D intervals | 6,017,934 |

As a separate consistency check, `python3 -B work/audit2.py` checks all 14 nonempty minimum-degree-two edge patterns of the four-vertex kernel and all 49 of the bipartite kernel, ignoring unused vertices. It checks orders, cycle lengths and the distinguished path condition for $7\le k\le1024$. It also checks selected tail inequalities through $m=5000$. These tests passed and are not used to infer any infinite range.

The proof uses no claim from an external preprint as a theorem. The base theorem (3) and exact cells are assumed as supplied, so independent review should include those inputs as well as this proof and the verifier. The general fourth-threshold exclusion for $7\le k<498$ and $\Delta$ below the stated range remain open in this report.

