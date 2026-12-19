# Erdős #614 — the second threshold

- **PROVED** using the supplied band theorem and exact tables, for every $k\ge4$, $f=F-1$ for $k\le q<Q_2$ and $f=F-2$ at $q=Q_2=\lceil3k/2\rceil-1$.
- **PROVED** DC$(m)$ for $m\ge10$. A purported counterexample forces a dense core of order $m-1$, which is impossible by the dense case. The supplied tables cover $6\le m\le9$.
- **PROVED** the key reduction uses a largest core of order **below** $m$. The entire gap above its order is forbidden, even if it has fewer than $m-1$ vertices.
- **PROVED** on the sparse side, complementary core orders force a long interval of orders in the other part. Contraction then leaves only a cycle on the sparse side, exposing a much denser core.
- **PROVED** the finite part is integer arithmetic in `work/verify.py` for $10\le m<200$. The tail is analytic. The original graph searches were taken as inputs, not rerun.
- **PROVED** the transcribed six-term rule disagrees in six cells inside its $q$ cutoff. All six are below the claimed $k$ range. At $Q_2$ the savings for $k=2,3$ are $1,3$ respectively.
- **PROVED** a construction gives the third saving at $Q_3=2k-2$ for all $k\ge7$. Further results and limitations are at the end.

## 1. Inputs and comparison — PROVED relative to the supplied tables

Status convention throughout: a heading's status applies to each statement and proof below it until changed. PROVED uses the supplied results as mathematical inputs. This is an unreviewed argument, with no formal verification. I use no external claims from the preprint. Its formula and stated range here are **CONDITIONAL** as a transcription from `PROMPT.md`, unchecked against the original.

Write $C(x)=x(x-1)/2$, $m=k+2$, $N=q=n-m+1$. A core is a nonempty set inducing minimum degree at least two. Put
$$J(m)=\lceil3m/2\rceil-4,\qquad D(m)=m-1+J(m),\qquad F=q(n+k-2)/2.$$
If $H$ is the complement of the graph in the question, a forbidden $m$-set in the original graph is exactly an $m$-core of $H$, by adding complementary degrees. Thus the saving $s=F-f$ is $\mathrm{ex}^{\ast}(n,m)-C(m-1)-N$, where $\mathrm{ex}^{\ast}$ is the maximum number of edges avoiding that order.

The comparison uses §2 of both `materials/exact_1.md` and `materials/certified_values_WRITEUP.md`. The script reads the two tables, checks their overlap, and uses the stated band formula for cells marked B. Of 153 distinct entries these are **all** the differences with $q<\lceil16k/5\rceil-6$. The prediction is the sum of the six threshold indicators in the prompt, counting coincidences.

| $k$ | $q$ | $n$ | actual $s$ | predicted $s$ | actual $f$ | predicted $f$ |
|---:|---:|---:|---:|---:|---:|---:|
|4|6|11|2|4|37|35|
|5|8|14|2|3|66|65|
|5|9|15|3|4|78|77|
|6|11|18|3|4|118|117|
|6|12|19|4|5|134|133|
|6|13|20|4|6|152|150|

All have larger actual $f$. None tests the stated hypothesis $k\ge2^{16}$. For completeness the following are all differences **outside** the $q$ cutoff, with the lists aligned in increasing $q$.

| $k$ | $q$ | actual $s$ | predicted $s$ |
|---:|---|---|---|
|2|1–6, 8–17|0, 1, 1, 2, 3, 4, 7, 9, 11, 13, 15, 17, 20, 22, 23, 26|1 at 1, then 6|
|3|4–19|3, 3, 4, 5, 7, 9, 12, 12, 14, 16, 19, 21, 24, 27, 31, 31|4 at 4, then 6|
|4|7–10, 12–15|3, 4, 5, 5, 7, 8, 9, 10|6|
|5|10–11, 13–14|4, 5, 8, 8|6|

For $k=2$, $Q_1=Q_2=2$ and the saving is 1 at 2 and 3, then 2 at 4. For $k=3$ it is 1 at 3 and jumps to 3 at 4. For $k=4,5,6$ the first $q$ with saving 3 is respectively $7,9,10$.

## 2. Proof plan and elementary bounds — PROVED

The supplied theorem used is `materials/Erdos614_uniform.md` §§1–2. For every $r\ge4$,
$$\mathrm{ex}^{\ast}(v,r)=C(r-1)+v-r+1+[v=2r-3]\quad(r\le v\le 2r-3).$$
I also use its Lemma A (§6) in the following weaker form. A graph on $t\ge7$ vertices with more than $t^2/4$ edges has cores of every order from 3 to $\lfloor(t+3)/2\rfloor$. Its induction assumptions now hold by the supplied theorem at every smaller order. Its Lemma B says that in a core on $t\ge4$ vertices with at most $t-3$ missing edges, for any two marked vertices, possibly equal, and any size $3\le r\le t-1$, one can choose an $r$-set containing them with every unmarked vertex having two neighbours in the set and each mark having at least one if the marks differ. Equal marks have no degree requirement.

The exact data used for upper bounds are precisely the cells described in §1. In particular for $6\le m\le9$ they give
$$\mathrm{ex}^{\ast}(m-1+N,m)=C(m-1)+N+1+[N=J(m)]\qquad(m-2\le N\le J(m)).\tag{1}$$
Induct on $m$, starting the step at $m=10$. The point $N=m-2$ is the supplied boundary. Assume $m-1\le N\le J(m)$, put $\epsilon=[N=J(m)]$, and suppose $H$ has no $m$-core and
$$e(H)\ge E=C(m-1)+N+2+\epsilon.\tag{2}$$
We prove that this forces a dense $(m-1)$-core and exclude it. No deletion of a light pair or triple is needed.

A core is *closed* here if each outside vertex has at most one neighbour in it. From any core of order below $m$ one can add vertices having at least two neighbours in the current set until it is closed, without reaching $m$. This works also within any induced subgraph. Contracting a closed core $S$ to a single vertex gives a simple graph with exactly $e(H)-e(S)$ edges. A cycle of length $i$ through the contracted vertex lifts, together with $S$, to a core of order $|S|+i-1$. A union of cores is a core.

**Girth bounds.** Write $\beta=e-v+\#\text{components}$. For girth at least $g\ge3$,
$$\beta\ge2\ \Longrightarrow\ v\ge\lceil3g/2\rceil-1,\qquad
  \beta\ge3\ \Longrightarrow\ v\ge2g-2.\tag{3}$$
For $\beta\ge2$, if every cycle through a designated vertex has length at least $g+1$, then $v\ge\lceil3g/2\rceil$.

Here are details of the argument in `materials/plateau2_1.md` §4. Remove edges on cycles until $\beta$ is exactly 2 or 3 and prune vertices of degree at most one. Two cycles meeting in at most one vertex already give $2g-1$ vertices. Otherwise the remaining graph is connected and has no cut vertex, since each side of a cut vertex in a minimum-degree-two graph contains a cycle when the vertex is included. It is planar. Suppressing degree-two vertices gives at most $2(\beta-1)\le4$ vertices by summing degrees minus two, and parallel edges and loops preserve planarity. In a plane drawing before suppression the $\beta+1$ faces are bounded by cycles, so $2e\ge(\beta+1)g$. Subtract $\beta-1$ from $e$ to get the order. For the designated vertex either it was removed or at least two faces through it each contribute one more. This proves (3) and the refinement.

We also need the following bounds, with proofs to specify the conventions.

* Minimum degree at least three and girth at least $g$ require at least $M(2i)=2\cdot2^i-2$ or $M(2i+1)=3\cdot2^i-2$ vertices. Expand from the two ends of an edge to depth $i-1$ away from that edge in the even case, or from one vertex to depth $i$ in the odd case. Any collision gives a shorter cycle. Thus below $M(g)$ every nonempty subgraph has a vertex of degree at most two. If also $g\ge4$ and $v\ge3$, peeling down to three vertices leaves at most two edges, giving $e\le2v-4$.
* Girth at least five on $w$ vertices gives $e\le w\sqrt{w-1}/2$. The ordered paths of two edges have distinct ordered endpoints, all nonadjacent. Thus $\sum d_i(d_i-1)\le w(w-1)-2e$ and Cauchy gives the claim. If just $C_4$ is excluded, use $w(w-1)$ on the right, obtaining $e\le w(1+\sqrt{4w-3})/4$. A triangle-free graph has $e\le w^2/4$ by summing $d_i+d_j\le w$ over edges and applying Cauchy.

## 3. The largest order below the gap — PROVED

There is some core of order less than $m$. Otherwise the girth is at least $m+1$, and $n<5m/2<M(m+1)$ gives $e(H)\le2n-4<E$ by (2). In fact $M(\lceil(m+1)/2\rceil)>5m/2$ for $m\ge10$, directly at 10 and 11 and then by increasing $m$ by two, which increases $M$ by at least a factor $3/2$.

Take a core $S$ of **maximum order below $m$**. Use notation
$$t=|S|=m-d,\quad U=V(H)\setminus S,\quad u=|U|=N+d-1,\quad s=e(S),\quad b=e(U).$$
It is closed. There are no core orders in $[t+1,m]$, and
$$s+b\ge B=E-u=C(m-1)+3-d+\epsilon.\tag{4}$$

If $d\ge4$, then $H/S$ has girth at least $d+1$. An outside cycle of length at most $d$ could be united with $S$, and a cycle through the contracted vertex of length at most $d+1$ could be lifted. Consequently with $w=u+1$,
$$s\ge E-\lfloor w\sqrt{w-1}/2\rfloor.$$
This exceeds $C(t)$ if $t<7$, and exceeds $t^2/4$ otherwise. For $10\le m<200$ the first loop of the verifier checks this for every $N$ and $3\le t\le m-4$. For $m\ge200$, $w<2.5m$, the subtracted term is at most $0.14m^2$, and $E>0.49m^2$, which suffices. Thus $d\ge4$ can only occur with $t\ge7$ and $s>t^2/4$.

The next section treats such dense cores for all $d$, including one extra case needed after switching to a different core. Section 5 handles $d\le3$ and $s\le t^2/4$.
## 4. Dense cores — PROVED

Suppose $s>t^2/4$, $t\ge7$. In this section $S$ is either the maximum-order choice above or **any closed** core of order $m-2$ or $m-1$. The latter case need only forbid order $m$. Define
$$R=\begin{cases}m& d=1,2,\\ t+1&d\ge3.\end{cases}$$
All orders in $[R,m]$ are forbidden. Put $h=\lfloor(R+2)/2\rfloor$. Lemma A gives orders $3,\ldots,h$ in $S$, except possibly the last order for $d=2$ and $m$ even. In that case $t=m-2$, $h=m/2+1$, and $C(h-1)+t-h+1<t^2/4$ for $m\ge10$, so the supplied band bound gives that order too.

**The small cores in $U$.** By taking unions, orders $[R-h,m-3]$ are forbidden in $U$. Put $L=R-1-h\le\lfloor(m-3)/2\rfloor$. The union $Q$ of all cores in $U$ of order at most $L$ has size $x\le L$, since a union of two has size at most $2L\le m-3$ and cannot enter the forbidden interval. Every core in $U$ not contained in $Q$ has order at least $m-2$.

If $x>0$, then $x\ge3$ and $Q$ is closed in $U$, since otherwise one more vertex gives a core outside $Q$ of size at most $m-3$. The contraction $G=H[U]/Q$ has $w=u-x+1=N+d-x$ vertices and girth at least $g=m-1-x$ by lifting cycles. In $S$ order $R-x$ is absent. Since $R-x\ge h+1$, we have $4\le R-x\le t\le2(R-x)-4$. The band bound gives
$$s\le C(R-1-x)+t-(R-1-x),\qquad
e(G)\ge E-u-C(R-1-x)-t+(R-1-x)-C(x).$$
This last lower bound is at least $2w-3$. Indeed for $d=1,2$ it is $x(m-2-x)+2+\epsilon$, and
$$x(m-x)+2+\epsilon\ge3m-7+\epsilon\ge2N+1\ge2N+2d-3.$$
For $d\ge3$, compare with the expression at $d=1$ keeping $m,N,x$ fixed and using $R=t+1$ throughout. Increasing $d$ by one raises the lower bound by $t-x-2$ with $t$ the old order. This is at least two since the final $t\ge7$ and $x\le t-\lfloor(t+3)/2\rfloor$ at the final order. The required $2w-3$ rises by two. But $g\ge\lceil(m+1)/2\rceil$, $w<5m/2<M(g)$ and $w\ge3$, so $e(G)\le2w-4$. This excludes $x>0$.

It follows that $H[U]$ has girth at least $m-2$. If $d\ge3$, peel $d-3$ vertices of degree at most two, possible by the same $M$ bound. On the remaining $N+2<2m-6$ vertices, (3) gives at most $N+3$ edges. Hence
$$E-u-C(t)\le b\le N+3+2(d-3).$$
At $d=3$ the left side is $2m-5+\epsilon>N+3$, and at each increase of $d$ the left side rises by $t-2>2$ with $t$ the old order. This excludes all $d\ge3$.

**Closed order $m-2$.** Here $b\le u+1$ by (3), and the missing edge count $p=C(t)-s$ satisfies
$$p\le 2u+1+C(t)-E=N+3-m-\epsilon\le m-5=t-3.$$
In $H/S$ a cycle through the contracted vertex consists of a path on $j\ge2$ outside vertices and its two attachment edges. If $j=2$, take all of $S$ with the path. If $3\le j\le m-3$, take $m-j$ vertices in $S$ from Lemma B with the two attachment points as marks. Both give an $m$-core. Thus $H/S$ has girth at least $m-2$, on $N+2<2m-6$ vertices. Its edge count is at most $N+3$ by (3), whereas $E-C(m-2)=N+m+\epsilon$. This is impossible.

**Closed order $m-1$.** This is the dense case of Theorem P. For clarity here is the rest of the proof, including the growth argument from §4 of `materials/plateau2_1.md`. We have $b\le N+1$, so $p=C(t)-s\le N-1-\epsilon\le2m-9$.

For marks $a,b'$ in $S$ we need the conclusion of Lemma B for sizes $4,\ldots,m-2$ under this weaker missing-edge bound. Any start of size 3 or 4 with the required degrees can grow to the desired size. If growth stops at $3\le i\le m-3$, at least $(m-1-i)(i-1)\ge2m-8$ edges are missing.
For distinct marks a common neighbour gives a start. Failing that, their neighbourhoods excluding each other are disjoint of positive sizes $y,z$. If no edge joins them, at least
$2(m-3)-y-z+yz=2m-7+(y-1)(z-1)$ edges are missing. A joining edge therefore supplies a four-vertex path.
For coinciding marks $a=b'$ a triangle through $a$ works. Otherwise $N_S(a)$ is independent of size $y\ge2$. Take a neighbour $v$ of $a$. If $v$ lies in a triangle, that triangle and $a$ work. Otherwise its $z\ge1$ neighbours other than $a$ are independent and disjoint from $N_S[a]$. Counting missing edges inside the two independent sets and at $a,v$ gives at least
$$C(y)+C(z)+(m-2-y)+(m-2-z-y)\ge2m-5+C(y)-2y\ge2m-8,$$
again impossible.

Consequently any path as above with $2\le j\le m-4$ gives an $m$-core. Thus $H/S$ has girth at least $m-2$ and $N+1<2m-6$ vertices. Its cycle rank is at least $E-s-N=p+2+\epsilon$, and at most two by (3). We must have $\epsilon=p=0$. Now $S$ is complete, so paths with $j=m-3$ are also excluded by taking a triangle containing both attachment points. All cycles through the contracted vertex have length at least $m-1$. The refinement of (3) gives $N+1\ge\lceil3(m-2)/2\rceil=J(m)+1$, contradicting $\epsilon=0$.

This proves in particular that every closed dense core of order $m-2$ is impossible even when some other core has order $m-1$. The last paragraph is the contradiction to be applied once DC produces the dense $(m-1)$-core.

## 5. Sparse maximum-order cores — PROVED

It remains to consider $1\le d\le3$ with $s\le\lfloor t^2/4\rfloor$. We first force an interval of orders in $U$. The interval can start above 3. This is important since there need be no triangle at the available density.

**Upper bounds used to force orders.** For $3\le r<m$, let $P(v,r)$ be the following upper bound for $\mathrm{ex}^{\ast}(v,r)$, in order of precedence.

1. Use $C(v)$ if $v<r$, and $\lfloor v^2/4\rfloor$ for $r=3$ otherwise.
2. Use a supplied exact cell when present. For remaining $r=4$ use the floor of the four-cycle bound in §2.
3. For $r\ge6$ and $v\le D(r)$ use $C(r-1)+v-r+1+[v\ge2r-3]+[v=D(r)]$. This uses the supplied band and boundary and (1) **only at smaller parameters**.
4. Otherwise use $\lfloor vP(v-1,r)/(v-2)\rfloor$. Deleting each vertex in turn counts each edge $v-2$ times, proving this bound.

**Interval claim.** There are cores in $U$ of every order $a,\ldots,h$ with
$$
 (a,h)=\begin{cases}
 (4,\lceil(m+2)/2\rceil)&10\le m<200,\\
 (\lceil m/4\rceil,\lfloor13m/20\rfloor)&m\ge200.
 \end{cases}\tag{5}
$$

For the finite part, start with $s_0=\lfloor t^2/4\rfloor$. Whenever $s\le s_i$, we know $b\ge B-s_i$. Hence for any $3\le r\le m-3$ with $P(u,r)<B-s_i$ there is an $r$-core in $U$, forbidding an $(m-r)$-core in $S$. Replace $s_i$ by the minimum of itself and all the corresponding $P(t,m-r)$. This remains an upper bound for $s$. The verifier checks that $B-s_i>\max_{a\le r\le h}P(u,r)$ either immediately or after one strict reduction for all 28,785 triples $(m,N,d)$. There is no conjectural extrapolation of a table entry in this calculation.

For $m\ge200$, $u\le1.5m-1.5$, and
$$b\ge C(m-1)- (m-1)^2/4\ge0.245m^2.$$
For $r$ in (5) one has $r\ge50$. If $u\le D(r)$, then $P(u,r)\le r^2/2+u+2<0.22m^2$. Otherwise average over all $D(r)$-subsets. The upper bound at $D(r)$ is $C(r-1)+J(r)+2\le r^2/2$ and $D(r)\ge2.4r$, $D(r)-1\ge2.38r$. Thus an $r$-core-free graph on $u$ vertices has at most $u(u-1)/(2.4\cdot2.38)<0.20m^2$ edges. This proves (5).

**The sparse side must be a cycle.** By (5), $S$ avoids all core orders in $[m-h,m-a]$. Set $L=m-1-h$, so $2L\le m-a$. As before the union $Q$ of the cores of order at most $L$ in $S$ has size $x\le L$. Every core in $S$ outside this union (meaning not contained in it) has size at least $m-a+1$.

If $x=0$, the girth in $S$ is at least $g=m-a+1$, and $2t<3g-2$. For $m<200$ this is checked in the script, and in the tail $g\ge3m/4$. By (3) there is at most one independent cycle. Since $S$ has minimum degree two, $s=t$ and $S$ is one cycle.

If $x>0$, then $3\le x\le L$ and $Q$ is closed in $S$ as $x+1\le m-a$. Contracting $Q$ leaves $w=t-x+1$ vertices and girth at least $g=m-a+2-x$. We have $w<2g-2$, so (3) yields
$$s\le C(x)+w+1,\qquad b\le P(u,m-x).$$
The second inequality uses the fact that $Q$ itself is a core. Their sum is strictly below $B$. For $m<200$ the verifier checks $g\ge3$, $w<2g-2$ and the strict inequality for each $x$. For $m\ge200$, $x\le0.35m$, so $2g-2-w\ge m-2a+2-x>0$ and $u\le D(m-x)$. Hence the sum is at most
$$ C(x)+t-x+2+C(m-x-1)+u-(m-x-1)+2
  =C(m-1)-x(m-1-x)+u+5-d.$$
This is less than $B$ since $x(m-1-x)\ge3(m-4)>u+2$. We have proved $s=t$.

**Switching cores.** From (4),
$$b\ge A=B-t=C(m-2)+1+\epsilon>P(u,m-2).$$
For $m<200$ the last comparison is checked in the script. In the tail $u\le1.5m$ lies in the band for $m-2$, and $C(m-3)+u-m+3<A$. Thus $U$ has an $(m-2)$-core. This already excludes $d=3$ by maximality of $t$.

Grow this core **inside $U$** to a closed core $K$ there. Write $l=|K|\in[m-2,t]$. At most $C(u-l)+(u-l)=C(u-l+1)$ edges in $U$ are not internal to $K$, so
$$e(K)\ge y=A-C(u-l+1)>l^2/4.$$
Moreover if $d=1$ and $l=m-2$, then $y+2>(m-1)^2/4$. The verifier checks both comparisons in the finite range. In the tail $u-l+1\le m/2+3$, so $y\ge C(m-2)+1-C(m/2+3)>(m-1)^2/4$ by expansion.

If $l=m-1$ we have the desired dense core. If $l=m-2$ and a vertex anywhere in $H-K$ has two neighbours in $K$, adjoining it forces $t=m-1$ and gives a dense $(m-1)$-core by the extra comparison. In the remaining case $K$ is closed in **all of $H$**, and §4 excludes this dense $(m-2)$-core. This proves DC$(m)$ in the induction step. The dense $(m-1)$ case of §4 now contradicts (2).

## 6. Attainment and verification — PROVED

Take a disjoint $K_{m-1}$ and a graph $B_0$ of girth at least $m-2$, with one bridge between them. Suppose $B_0$ has no $m$-core. Any core meeting both sides uses at least three clique vertices. Its outside part contains a cycle, because at most one outside vertex can receive any degree from the bridge, and a nonempty forest has an isolated vertex or at least two leaves. Thus a mixed core has order at least $m+1$. This observation avoids a problem with §3 of `materials/plateau2_1.md`: a theta **can** contain a cycle with a partial unused path ending at the marked vertex, leaving that vertex as its only leaf. The construction is still valid.

For the first saving use $B_0=C_{m-2}$ and add $N-(m-2)$ leaves, which belong to no core. For the second saving take a theta, three internally disjoint paths between two branch vertices, of edge lengths $\lfloor k/2\rfloor,\lceil k/2\rceil,\lceil k/2\rceil$. It has $J(m)$ vertices, $J(m)+1$ edges, and cycles of lengths $k$ or $k+1$. A core in the theta alone uses whole paths because internal vertices have degree two. It is a cycle or the full theta, and $J(m)>m$ for $m\ge9$. This gives the required edge counts including the bridge. For $m=6,7,8$ use the exact cells. This completes (1) for all $m\ge6$.

From the folder containing `PROMPT.md` run

```sh
python3 -B work/verify.py
```

The four counts are 1,230,915 short-order comparisons, 28,785 interval checks, 1,810,320 nonempty-union comparisons, and 28,785 possible grown orders. All passed. This script checks integer inequalities and table transcription. It assumes the cited graph-theoretic inputs and does not certify their original searches.

