# Erdős #614 — the fourth, fifth and sixth thresholds

- **PROVED relative to the inputs in §1.** For every $k\ge7$, $Q_4=H_4=\lceil9k/4\rceil-3+[k\equiv3\bmod4]$.
- **PROVED.** The maximum saving is 3 on $2k-2\le q<H_4$ and 4 at $H_4$. In particular $X(21,9)=44$ and $f(21,7)=166$.
- **PROVED.** $Q_5=H_5=\lceil8k/3\rceil-4+[k\bmod6\in\{1,3\}]$ for $k\ge21$. The construction works for all $k\ge7$.
- **PROVED.** $Q_6=H_6=3k-5$ for $k\ge28$. The construction works for $k\ge15$ and several smaller $k$.
- **PROVED.** In both proved ranges the saving stays at the previous value until the threshold and increases by exactly one there.
- **PROVED.** The new arguments use a core maximizing $e-v$, integer lengths on the Wagner graph, and a packing of six cycles with edge capacity two on cubic kernels.
- **CONDITIONAL / open.** §8 gives the small-order comparison and distinguishes the outstanding upper bounds from the proved constructions. No small-order extrapolation is assumed.

## Errata to REPORT2 — PROVED clarifications

The labels refer to the numbered issues in the three files in materials3/. The earlier report is unchanged.

- A1. In §3.2 add $2x$ on both sides of $(7)\ge2w-3$ to get $x(m-x)+2+\epsilon\ge2N+2d-3$.
- A2. Read DC as a case split before dense exclusion. One reaches a dense maximum-order core of order $t\le m-3$ or a dense closed core of order $m-2$ or $m-1$. Include the dense $d=3$ branch.
- A3. Theorem 1 uses eight base cells and 38 additional cells, 46 altogether through order 18.
- A4. In §3.3 the required orders fit in $U$ since $h\le(m+3)/2\le m-1\le u$ in the finite check and $0.65m<u$ in the tail.
- A5. The Moore and (7) checks use monotonicity up to $N=J(m)$, with $g\ge4$ and $r\le u$ implicit. The $m\ge200$ part is analytic.
- A6. Dense orders work from $t=6$, (5) gives lower bounds, §2.4 needs $t\ge5$ ($m\ge6,7$ for $d=1,2$ respectively), and every core component has positive rank.
- B1. In §5.3 distinguish the sparse pair $(a_1,h_1)$, the dense cutoff $h_R$ and the original $h_0$.
- B2. At $m=300$ the $0.15m^2$ estimate is an equality and the estimate for $0.245m^2$ has margin $0.75$ even after the indicated rounding down.
- B3. At $r=m-x$ the additive $+3$ on top of $u-(r-1)$ is the largest saving in (3), (1), (2), attained at $u=3r-7$.
- B4. In §6.2 the W argument at parameter $m-2$ applies throughout $u\ge m-1$, $b\ge C(m-3)+u-m+3$ when order $m-2$ is missing.
- B5. For the §8 use of §7.2, every row pair has even total over its three rectangles, hence at least 22 at girth seven. Thus $4W\ge66$ and $v\ge17-3=14$.
- B6. In §8 for $d\ge3$ the independent attachments and their disjoint neighbourhoods give $3|T_U|\le u$.
- B7. The stage-3 rule limits (2) to $r\ge10$ by choice. The table supplies $r=8$ and §8 completes $r=9$.
- B8. Run §9 from the folder containing materials/ with `python3 -B work/verify2.py`. Runtime depends on the machine.
- C1. The statement (13) depends on Theorems 1 and 2 and the band theorem (3) at the smaller orders used in §7.3.
- C2. For $3\le d\le6$ one can take $R=m$ directly. For $m-h\le j\le m-3$ use $i=m-j\in[3,h]$, $h=\lfloor(m+2)/2\rfloor\le t$. Beyond dense orders use (3), since $2i-4\ge t$. For $r=R-x\ge h+1$, $2r-4\ge R-1\ge t$ likewise kills the indicator.
- C3. When $k=4a+2$ and $W=9a+5$, the nine rectangle excesses sum to two. Each row and column of the omitted-index array has even sum, so two separate ones are impossible. The single two gives a forbidden $(k+2)$-cycle. This explains the extra unit and identification in §7.1.
- C4. A mixed core using a clique vertex other than $z$ needs three clique vertices. Outside these it needs at least $k$ vertices whether the requisite cycle passes through $z$ or avoids it. With only $z$ from the clique it is a subdivision core.
- C5. The planar comparison $\lceil5k/2\rceil-3\ge H_4+1$ is tight at seven. For residue three (11) sharpens the unrooted rounding in (5) as well.
- C6. In (12) reductions never increase order. Bridge endpoints have no common neighbour and contraction preserves minimum degree two. The rank-five kernel has at most eight vertices and twelve edges. Deleting a nonbridge path, retaining the base of a loop, leaves a connected rank-four graph with $e'=v'+3\ge9k/4$.
- C7. In §7.3 one may start at $m=496$ since $\lceil0.2m\rceil\ge100$ there. The stated looser endpoint bounds suffice.
- C8. Each later removed $(m-6)$-core is still a core of the original graph, hence closed there with $m-6$ edges. This justifies the same deletion cost at every step.

## 1. Conventions and dependencies — PROVED relative to specified inputs

Let $m=k+2$, $N=q=n-m+1$, $C(v)=\binom v2$. In the simple undirected complement $H$, a core means a nonempty induced vertex set of minimum degree at least two, possibly disconnected. Let $X(n,m)$ be the largest edge count avoiding a core of order $m$. As in REPORT2 §1, the maximum saving is
$$F-f=X(n,m)-C(m-1)-N,\qquad F=N(n+k-2)/2.$$
A leaf cannot belong to a core, so adding leaves preserves avoidance and saving. $Q_j$ is the first $N$ with saving at least $j$. Write $H_3=2k-2$ and use $H_4,H_5,H_6$ from the summary.

Throughout, PROVED includes exhaustive finite checks and is relative to REPORT2's inputs and proved results. Specifically I use the band formula (3), Theorems 1 and 2 including the small cases of §§1,8, the supplied exact cells through order 20 used by §2.5, and the elementary tools and constructions of §§2,4,5.1,7.1–7.2. The value $X(20,9)=43$ comes from §8. The table searches themselves were not rerun. The argument below replaces §7.3 for the fourth threshold. It does not assume Henriksson's theorem or any conjectural threshold. References to the formulas (1)–(13) in REPORT2 retain their original numbers.

For each $j=4,5,6$, in the respective ranges $k\ge7,21,28$, I prove
$$X(m-1+N,m)=C(m-1)+N+j-1+[N=H_j]\qquad(H_{j-1}\le N\le H_j). \tag{14}$$
The left endpoints follow successively from REPORT2 and the preceding stage of (14). For $j=4$ the $k=8$ first occurrence follows already from REPORT2. The jump upper bound is included here. The later stages make no claim about the end of the plateau after $H_6$.

## 2. Attainment — PROVED

REPORT2 §7.1 supplies $H_4$ using $K_{3,3}$. Here are explicit length prescriptions for the next two kernels. Number edges from zero. All checks in this section are also in `work/kernels3.py`.

For a connected subdivision of rank $j=e-v+1$ and total length $W$ we have $v=W-j+1$. Require girth at least $k$ and **no cycle of length $k+2$**. A core of rank at least two has order at least $\lceil3k/2\rceil-1>k+2$ for $k\ge7$ by (5), and a core of rank one is a cycle. Thus the subdivision avoids order $m$.

If $v=H_j$, add one bridge between it and $K_{m-1}$. A core meeting both sides needs three clique vertices since only one can use the bridge. Its outside part contains a cycle since at most one vertex there can have internal degree below two, and a singleton cannot use two bridge edges. Thus its order is at least $k+3$. If $v=H_j+1$, instead identify an internal vertex $z$ of the indicated path with a clique vertex. Require every cycle through that path to have length at least $k+1$. The same argument now uses the outside part together with $z$ for the cycle, giving at least $k$ vertices away from $z$. A core with no other clique vertex is covered by the subdivision argument. Both operations give $H_j$ new vertices and $H_j+j$ new edges.

### 2.1. Rank five for every $k\ge7$

Use the Wagner graph, the 8-cycle with its four antipodal chords. First list the rim edges $(i,i+1\bmod8)$ in order, then the chords $(i,i+4)$ for $i=0,1,2,3$. A digit denotes one path length in the base row.

| base $k_0$ | rim | chords | path for identification | base $W$ |
|---:|:---:|:---:|:---:|---:|
|7|12122121|1313|bridge|20|
|8|22112211|2225|11|23|
|9|22122221|2324|bridge|25|
|10|22132221|3334|3|28|
|11|22222222|3434|bridge|30|
|12|22222222|4444|bridge|32|
|14|33133332|4446|7|39|

Use 8 only for $k=8$. In every other row put $k=k_0+6a$, $a\ge0$, adding $a$ to every rim length and $2a$ to each chord length. This adds $16a$ to $W$, just the increase of $H_5$. The two residue-two rows are separate because continuing the first one to 14 would create a 16-cycle.

### 2.2. Rank six

Use the Petersen graph with outer edges $(i,i+1\bmod5)$, spokes $(i,i+5)$, and inner edges $(5+i,5+((i+2)\bmod5))$, each group in increasing $i=0,\ldots,4$. Give common lengths $a_0,\ldots,a_4$ to the following five triples of edge indices, respectively.
$$
(0,8,12),\quad(1,9,13),\quad(2,5,14),\quad(3,6,10),\quad(4,7,11).
$$
For $k=9,11,12,13$ and all $k\ge15$, take $a_i=\lfloor(k+i)/5\rfloor$ with these exceptions.

| $k$ | five lengths or adjustment |
|---:|---|
|9|1, 2, 2, 2, 2|
|12|2, 2, 2, 2, 4|
|16|2, 2, 4, 4, 4|
|18|3, 3, 3, 3, 6|
|22|Use the default, then add one to edge 0 alone and identify there.|

The total is $3k$ except at 22 where it is $3k+1$. At $k=8$ use $K_{3,4}$ with all lengths two and a bridge. It has rank six, $W=24$, and cycle lengths 8 and 12.

**Finite length check.** The function `cycles` starts at the least vertex of a cycle, extends a path without repeated vertices and closes back at the start, keeping the orientation with smaller first than last edge index. This gives 29 cycles for Wagner and 57 for Petersen. For each base cycle let $h$ be its length minus $k_0$. Check $h\ge0$, $h\ne2$, and $h\ge1$ on the identification path. For each continuing row, let $\Delta$ be the sum of the edge increments on that cycle minus the parameter increment. The code verifies $\Delta\ge0$ and either $\Delta=0$ or $h+\Delta>2$. This proves the inequalities for the whole progression. For Petersen the continuing rows start at $23,\ldots,27$, with all edges incremented by one per five units of $k$. Earlier rows are tested singly. These finite cycle sums verify all the constructions, including the mark restrictions.

## 3. Girth and rank — PROVED

For girth at least $g\ge7$ and $\beta=e-v+c$ with $c$ components, the order bounds for $\beta\ge j$ used below are

| $j$ | lower bound on $v$ |
|---:|---|
|4|$H_4(g)$|
|5|$H_5(g)$|
|6|$H_6(g)$|
|7|$\lceil54g/17\rceil-6$|

For 4, 5 and 6 add one if every cycle through a designated vertex has length at least $g+1$. Rank four is REPORT2 §7.2 including its unrooted calculation. The rank-five bound in particular supplies the separation needed at $k=7$.

**Reduction.** Delete cycle edges down to the target rank, prune leaves and isolates, identify vertices across components until connected, and contract bridges. This preserves the remaining rank and cycle lengths and never increases order. For a connected graph of rank $j$ the number of unit edges is $v+j-1$. It therefore suffices to lower-bound total length $W$ in a connected kernel. Suppress degree-two vertices adding lengths along each path. Split each vertex of degree $d>3$ into a trivalent tree with $d$ incident half-edges and zero internal lengths, for instance a path of $d-2$ vertices with two half-edges at each end and one at each intermediate vertex. Rank and weight are unchanged. Any cycle projects to a nonempty closed trail after contracting these trees, hence contains an old cycle in projection. This works with loops and parallel edges, counted as cycles of one and two edges. A cubic kernel has $2j-2$ vertices and $3j-3$ edges by degree sum.

We use real nonnegative lengths in the preliminary bounds. At rank four the bound $W\ge9g/4$ still holds. The planar face argument of REPORT2 §2.3 counts weighted boundary lengths, since a nonbacktracking face boundary contains a cycle. The other kernel is $K_{3,3}$, where the rectangle sum applies. In using a rank bound on a connected weighted remainder one may discard leaves and contract bridges at nonnegative cost.

**Short cycles in a cubic kernel of rank five or six.** A loop, a parallel pair or a triangle with an edge of length at least $g/2$ permits deletion of a cycle edge of at least that length, keeping connectivity and dropping rank by one. In the other triangle case its sides satisfy the triangle inequalities since their sum is at least $g$ and each is shorter than $g/2$. Replace the triangle by a star on the same three terminals with a new centre, assigning at each terminal half the sum of its two incident sides minus half the opposite side. Terminal distances are preserved, any new cycle lifts using one old side, and rank drops by one. The weight saving is at least $g/2$. Thus these cases give $W\ge11g/4$ at rank five and, once the real rank-five bound is established, $W\ge8g/3+g/2$ at rank six.

**Simple triangle-free cubic kernels.** The small exhaustive check `cubic` in `kernels3.py` gives the following certificates up to relabelling, allowing repetitions.

| vertices | leaves | six cycles, each edge used at most twice | remaining, isomorphic to Wagner |
|---:|---:|---:|---:|
|8|4|1|3|
|10|43|43|0|

Process vertices in order. At $i$ choose all its still needed neighbours among later vertices of degree below three sharing no earlier neighbour with $i$. This excludes precisely the new triangles, because no later-later edge has yet been set. Group candidates by earlier neighbours and take prefixes within groups. Permuting the later vertices within a group preserves all decisions so far, proving coverage inductively. Every leaf has all degrees three. For each leaf the code searches the cycle list in increasing list index with edge capacities two, checking a successful six-element list explicitly. For any failure it checks all vertex permutations as necessary to verify isomorphism to Wagner. Six such cycles imply $2W\ge6g$, proving the rank-six claim and more than needed in that branch at rank five.

**Wagner rounding.** Let $x_i$ be its rim lengths and $y_i$ its chord lengths, with indices modulo 8 and 4 respectively. Write $A=\sum x_i$ and $B=\sum y_i$. Four squares and eight pentagons give nonnegative total slacks
$$R=A+2B-4g,\qquad D=4A+2B-8g,\qquad 2R+D=6W-16g.$$
Indeed a square has length $x_i+x_{i+4}+y_i+y_{i+1}$, and the two pentagons for chord $i$ use the two complementary half-rims. This gives $W\ge8g/3$ over the reals.

For integer lengths take first $g=6a+3$. Equality forces all these cycles tight. Complementary half-rims have equal length for each chord, so subtracting consecutive half-rim sums gives $x_i=x_{i+4}$. All chords have length $g/3$, and the squares require $2x_i=g/3$, impossible.

For $g=6a+1$ suppose $W=16a+3$. Then $2R+D=2$. If $R=1$, all pentagons are tight and $A$ is even, contradicting $A=2W-4g-R$. Thus $R=0$, $A=8a+2$, and $A+2y_i\ge2g$ gives $y_i\ge2a$. Exactly one chord is $2a+1$ and the other three are $2a$. Choose two cyclically consecutive ordinary chords. Their pentagons are tight, implying $x_i=x_{i+4}$ for the intervening rim position. The tight square requires $2x_i=2a+1$, again impossible. The short-cycle bound $\lceil11g/4\rceil$ also meets the strengthened integer bound for $g\ge7$ (check $7,\ldots,18$ and increment by 12). Hence $W\ge H_5(g)+4$.

**Designated vertex and rank seven.** If the initial unweighted reductions lose any vertex, the extra vertex has already been paid for. Otherwise the connected unweighted remainder still contains the designated vertex. Shorten one incident unit edge to zero before suppression. Every cycle using it originally went through the vertex, so the same integer bounds apply to the reduced weight. This proves the increment. For rank seven suppress in the bridgeless remainder before any cubic expansion. At most 18 paths carry its entire weight. Delete a longest one, retaining its ends, to leave rank six connected with weight at least $3g$. Hence $17W/18\ge3g$.

These are order bounds even when the original graph had more rank than requested. In particular the Wagner and Petersen graphs attain the real optimal ratios, with integer equality for the uniform subdivisions at multiples of six and five, respectively. The clique identifications of §2 address the additional order-avoidance requirement.

## 4. A common exclusion argument — PROVED

Fix one of the ranges of (14). The lower bounds follow by §2, REPORT2 and padding. Suppose the upper bound fails and take the earliest offending $N$ after the left endpoint. Delete edges until the edge count is exactly $C(m-1)+N+j+[N=H_j]$. Avoidance persists. A vertex of degree at most one would contradict the previous order, as would a degree-two vertex at the jump. Thus the minimum degree is at least two before the jump and at least three at it.

Only the following two tests are needed. At the jump use the graph as is. Before the jump, if necessary pad by adding leaves up to $H_j-1$. Use $N$ from now on for this tested value and put
$$\delta=2+[N=H_j],\qquad \lambda=j+[N=H_j],\qquad E=C(m-1)+N+\lambda.$$
The pre-jump test is omitted if $H_j-1=H_{j-1}$. The attachment point for padding is specified below. The only minimum-degree bound we need after padding is on vertices attached to the chosen core.

### 4.1. Maximize excess first

In the unpadded graph choose a core $S$ of order below $m$ maximizing $h=e(S)-|S|$, breaking ties by largest order. Such a core exists. Otherwise girth is at least $m+1$ and REPORT2 §2.3 gives $e\le2n-4$, since $n<M(m+1)$, where $M$ is the minimum-degree-three Moore bound. The reverse strict edge inequality and the order condition are checked at the tested endpoints for $m<500$, hence also at any earlier pre-jump failure by subtracting the padding. For $m\ge500$ they follow from $n<4m$, $E\ge C(m-1)$ and the exponential formula for $M$.

Put $t=|S|=m-d$, $s=e(S)$ and $U=V(H)\setminus S$. Attach all padding leaves to one original vertex of $U$. No core changes, hence the choice still works. Write
$$u=|U|=N+d-1,\quad b=e(U),\quad T=\{v\in U:v\text{ has a neighbour in }S\},\quad l=|T|.$$
Each vertex of $T$ has degree at least $\delta$ in $H$. The following properties are important.

1. $S$ is closed. A vertex with two neighbours there would increase excess or produce order $m$. Thus $b+l=E-s$.
2. A cycle in $U$ of length at most $d$ could be added to $S$ without decreasing excess. A path on $2,\ldots,d$ vertices with both ends in $T$ could be added with an increase. Both are impossible by the tie rule or order $m$. In particular the simple contraction $H/S$ has girth at least $d+1$.
3. Every set of at most $m$ vertices has at most its order plus $h$ edges. Peel vertices of degree at most one within it. This never decreases edges minus vertices, and ends at a smaller-order core or the empty set, with $h\ge0$. Consequently
$$b\le L(u,m,h),\qquad L(m,m,h)=m+h,\qquad L(v,m,h)=\left\lfloor\frac{vL(v-1,m,h)}{v-2}\right\rfloor \quad(v>m). \tag{15}$$
Here $u\ge m$, and the recurrence sums all single-vertex deletions. This is where maximizing excess is useful even for a sparse $S$.
4. The sets of orders occurring in $S$ and $U$ cannot contain complementary orders adding to $m$. Union works regardless of crossing edges. The argument uses no ban on intermediate orders $t+1,\ldots,m-1$.

### 4.2. Attachment restrictions

If $d\ge2$, $T$ is independent by property 2. For $d=1$ it is also independent when
$$s>C(t-i)+2i,\qquad i=\lfloor(t-1)/2\rfloor.$$
Indeed, given an attached edge, deleting any vertex of $S$ other than its two marks must fail to leave a core, or that edge would complete order $m$. Each such vertex neighbours a degree-two vertex in $S$, so at least $i$ degree-two vertices are necessary. Deleting $i$ of them proves the opposite edge inequality.

For $d\ge3$ there is no three-vertex path in $U$ between attachments. For $d=1$ the same conclusion follows if
$$s>C(t-i')+3i',\qquad i'=\lfloor(t-4)/4\rfloor+1.$$
At most $i'-1$ vertices of $S$ have degree at most three, by deleting them if there are more. Avoid these vertices and all their neighbours, at most $4(i'-1)$ vertices, and the two marks of the hypothetical path. At least two vertices remain available for deletion. Every surviving vertex of original degree at least four retains two neighbours and every lower-degree vertex keeps all its neighbours. The resulting core and path would give order $m$. For $d=2$ the independence inequality with $i$ likewise excludes a three-vertex path, by deleting just one vertex as in the attached-edge argument. This last strengthening will only be needed in §5.

With independence, $b\ge(\delta-1)l$ and $b\le C(u)-C(l)$. With no such three-vertex path the open neighbourhoods in $U$ of attachments are pairwise disjoint. They avoid $T$ under independence. Thus
$$ (\delta-1+[\text{independence}])l\le u,\qquad b\le C(u-l)+(u-l)+\lfloor l/2\rfloor. \tag{16}$$
Indeed each vertex off $T$ has at most one neighbour in $T$ and $H[T]$ has maximum degree one. With independence omit the last term.

### 4.3. Near-complete cores

For $d=1,2$ suppose $p=C(t)-s\le2t-7$. REPORT2 §2.4 gives girth at least $k=m-2$ in $H/S$, with all cycles through the contracted vertex of length at least $k+1$ if $p\le t-3$.

For $d=1$ this graph has $N+1$ vertices and rank at least $\lambda+p$. At our cutoffs the rank-$(j+1)$ bound in §3 is strictly greater than $H_j+1$. For $j=4$ check $k=7,\ldots,18$ and advance by 12, which increases the gap by five. For $j=5$ use $H_5\le8k/3-7/3$ and $k\ge21$, and for $j=6$ use $54k/17-6>3k-4$ for $k\ge28$. Thus the jump is impossible and before it $p=0$. The designated-vertex bound now requires at least $H_j+1$ vertices, again impossible.

For $d=2$ there are at most $H_j+2$ vertices and at least $N+k+\lambda$ edges. Peel down to $H_j-1$ vertices at cost at most six edges, since $H_j+2<M(k)$ ($H_j+2\le3k-3$ in these ranges and $M(7)=22$ grows by a factor at least $4/3$ per step). The remainder has rank at most $j-1$ by §3. This gives at most $H_j+j+3$ original edges, less than $H_j-1+k+j$. This disposes of the entire near-complete range.

## 5. Analytic upper bound for all three stages when $m\ge500$ — PROVED

The following sampling argument avoids separate recursions on sparse large cores.

**Forcing a dense core.** While the current order $v$ exceeds $2m$, delete any vertex of degree below $D_1=\lfloor0.082m\rfloor$. For $m\le v\le2m$ use $D_2=\lfloor0.040m\rfloor$ instead. A deletion is always possible. Otherwise in a uniformly random $m$-set, condition on one vertex being present and fix $D$ of its neighbours. The chance of missing any specified $D-1$ of these is at most $((v-m)/(v-1))^{D-1}$ by sampling without replacement. A union bound over the omitted-neighbour sets and vertices bounds the failure probability for minimum degree two by
$$4m(D+1)\rho^{D-1},\quad \rho=3/4\text{ or }0.51,$$
respectively. Here $v\le4m-12$ or $v\le2m$. The bounds are below one. Indeed for $D=\lfloor cm/1000\rfloor$, $c=82,40$, they are bounded by $4000(D+1)^2\rho^{D-1}/c$, below one at $D=41,20$ respectively and decreasing thereafter by the consecutive ratio. This would give an $m$-core.

Stop at $m-1$. Total loss is at most $2mD_1+mD_2\le0.204m^2$. Peel degree at most one from the remainder. Its excess cannot decrease, so maximality yields
$$s\ge h\ge C(m-1)-0.204m^2-(m-1)>0.290m^2.$$
In fact this is at least $0.291m^2$ for $m\ge500$. Thus $t>0.76m$. REPORT2 §2.2 gives all core orders from 3 through $\lfloor(t+3)/2\rfloor$ in $S$. Continue up to $\lfloor3m/4\rfloor$ by (3), since for each additional $r$, $t\le2r-4$ and $C(r-1)+t-r+1\le 9m^2/32+m<s$.

**Controlling the rest.** Therefore $U$ misses every order in $[\lceil m/4\rceil,m-3]$. By the interval lemma of REPORT2 §2.1 all smaller cores have union of order $x<\lceil m/4\rceil$, with $x=0$ or $x\ge3$. Retaining only a spanning forest inside this union costs at most $C(x)$ edges and leaves girth at least $k$. Peel $d-1$ vertices at cost at most $2(d-1)$ since $u<4m<M(k)$. At order $N\le3k-5$ the remaining rank is at most six by §3. Thus
$$b\le C(x)+N+5+2(d-1).$$
Here $l\le u/2$. For $d\ge3$ this is (16). For $d=1,2$ both deletion inequalities of §4.2 hold since $t\le m$, $t-i\le m/2+1$, $t-i'\le3m/4+1$ and $s>0.290m^2$ (even $C(3m/4+1)+3m/4<0.290m^2$).

Put $y=\max(x,d-1)<m/4$. We have
$$s\le C(m-1-y)+y+1-d.$$
For $y=d-1$ use $C(t)$. Otherwise the union of size $x$ is a core, so $r=m-x\le t$ is absent in $S$ and $t\le2r-4$. Apply (3). Combining the two estimates with $E=s+b+l$ gives
$$y(m-y-2)\le 1.5m+2.5y+5-\lambda.$$
Indeed $C(m-1)-s\ge y(m-(y+5)/2)$ and one subtracts $C(y)$ on the left. The inequality fails at $y=2$, and the difference of the two sides is increasing up to $m/4$. Thus $d\le2$ and $x=0$. Finally
$$p\le C(m-1)-s\le5+2(d-1)+u/2-\lambda\le1.5m+4\le2t-7.$$
Section 4.3 is a contradiction. This proves the analytic upper bounds.

## 6. Finite upper bounds — PROVED with integer checks

Run `work/verify3.py` as in §8. The following specifies the entire exclusion so it can be implemented independently. It imports the unchanged table reader, stage-3 bound, core generator and marked subset check from `work/verify2.py`.

### 6.1. Numerical bounds

**Missing one order.** The function `P(v,r)` bounds $X(v,r)$. Use $C(v)$ for $v<r$. For $r=3,4$ and for $r\le8$ through $v=20$ use REPORT2 §2.5 stage 3. For $r\ge9$ through $3r-7$ use that same bound including the improvement $X(20,9)=43$. Then for $r\ge9$ through $v=r-1+H_4(r-2)$ use (14) at $j=4$. Only in the sixth-stage test, extend it by (14) at $j=5$ for $r\ge23$ through $r-1+H_5(r-2)$. In all other cases use $\lfloor vP(v-1,r)/(v-2)\rfloor$. During stage four all calls to (14) are at strictly smaller forbidden orders, so the finite proof is by strong induction in increasing $m$, resolving the remaining small cases in §7 at their respective induction steps. The later stages use only earlier results. The cache for $P$ is cleared when the fifth-stage extension becomes available.

**Girth.** Write $B(v,g)$ for `gir`. Use $C(v)$ for $g\le3$, and the forest bound for $v<g$ otherwise. As soon as a rank $i$ is excluded, use $v+i-2$ as an edge bound. Test in succession the rank 2 and 3 bounds (5), $H_4(g)$, $27g/11-4$ for rank five from (12), and for $g\ge7$ the improved rank 5, 6 and 7 bounds in §3. For $4\le g\le6$ the $H_4$ expression is just (5), and the longest-path argument of (12) uses only (5) and remains valid. If no test applies take the triangle-free bound $\lfloor v^2/4\rfloor$, also minimizing for $g\ge5$ with $\lfloor v\sqrt{v-1}/2\rfloor$ and $P(v,4)$, since every four-core contains a triangle or four-cycle. If $v<M(g)$ one may minimize further with $2+B(v-1,g)$. At $v=22,g=7$, either this deletion works or the graph has minimum degree three. In the latter case a vertex of degree at least four would give at least $1+4+8+16=29$ vertices by breadth-first search. Hence the graph is cubic with 33 edges.

For $g\ge6$ minimize also with $\lfloor v(1+\sqrt{2v-3})/4\rfloor$. Here is a proof of this extra bound. It suffices to consider average degree $D\ge2$ and prune leaves and isolates, which only increases the average and decreases the available order. For the remaining graph write $D$ for its average and $d_x$ for individual degrees. A uniformly oriented random edge $(x,y)$ has each endpoint distributed proportionally to degree. Jensen's inequality for the convex function $t\log(t-1)$ on $[2,\infty)$ gives $\mathbb E\log(d_x-1)\ge\log(D-1)$, since its second derivative is $(t-2)/(t-1)^2$. By arithmetic-geometric mean, $\mathbb E(d_x-1)\ge D-1$ and $\mathbb E((d_x-1)(d_y-1))\ge(D-1)^2$. Grow the two trees from an edge through depth two as in REPORT2 §2.3. The expected number at distance two on the $x$ side is the latter product expectation. Indeed in the sum over oriented edges $(x,y)$, each neighbour $z$ of $x$ contributes $d_z-1$ for the $d_x-1$ choices of $y\ne z$. There are no collisions by girth. Consequently $v\ge2(1+(D-1)+(D-1)^2)$, which gives the claimed edge bound also for the original average.

**Missing an interval.** The function `impossible` scans maximal forbidden runs $[a,g-1]$ within $[3,v]$, including a run ending at $v$. It rejects when an edge lower bound exceeds any applicable cap below.

- For $a=3$ or $2(a-1)<g$ use $B(v,g)+C(a-2)$ by REPORT2 §2.1.
- For $2(a-1)=g$ use $B(v,g)+\max(C(a-2),\lfloor v/(a-1)\rfloor)$. With at most one inclusion-maximal core below $a$, keep a spanning forest inside it as in the interval lemma. Otherwise any two distinct maximal ones have union of order at least $g$, so they are disjoint of order $a-1$. Each is a chordless cycle, since a shorter cycle could be united with a different maximal core to land in the forbidden interval. Removing one edge per cycle suffices.
- For $a>3$, $g-a\ge4$, another valid cap, called `bridge`, is
$$\max\left(B(v,g),\ \max_{3\le y<a}\{C(y)+B(v-y+1,g-y)\}\right).$$
Indeed either the graph already has girth at least $g$, or choose a largest core below $a$, of order $y$. It is closed. An outside cycle of length below $g-y$ would give a larger core still below $g$ on taking the union. A cycle through the contracted vertex lifts using one fewer vertex, so girth at least $g-y$ follows in the contraction too. This test works when $2(a-1)>g$. In the screening of $U$, if $y\le m$ replace $C(y)$ by $\min(C(y),y+\omega-t)$ using §4.1 property 3, where $\omega$ is the tested upper endpoint for $s$.

### 6.2. Coverage and interval rejection

For each endpoint of §4 and $d=1,\ldots,m-3$, the whole integer interval to consider is
$$t\le s\le C(t)-[d\le2](2t-6).$$
The upper cutoff is §4.3 and minimum degree two in $S$ gives the lower cutoff. In particular $h=0$ is included. At a node $[\alpha,\omega]$ set $c=E-\omega$, a lower bound for $b+l$. Reject if $c>B(u+1,d+1)$ by contraction. Otherwise start an upper bound $L_0=u$ on $l$.

- Decide the independence and three-vertex-path tests of §4.2 with $s=\alpha$, using the latter only for $d=1$ or $d\ge3$.
- Under independence reduce $L_0$ to at most $\lfloor(E-\alpha)/\delta\rfloor$. While $L_0>0$ and $C(u)-C(L_0)+L_0<c$, decrement it.
- When three-vertex paths are excluded apply the first cap in (16), then similarly decrement while $C(u-L_0)+u-L_0+\lfloor L_0/2\rfloor+L_0<c$. Each decrement excludes that individual value. No monotonicity of these expressions is needed.
- Put $b_0=c-L_0$. Reject if $b_0>C(u)$ or $b_0>L(u,m,\omega-t)$ in (15).
- Force in $S$ the orders $I=\{0,t\}\cup\{i:3\le i<t,\ \alpha>P(t,i)\}$ and in $U$ the orders $J=\{0\}\cup\{i:3\le i<m,\ b_0>P(u,i)\}$. Here zero denotes the empty choice. Forbid in $U$ the orders $m-I$ and $3,\ldots,d$, and in $S$ the orders $m-J$, ignoring orders below three. Reject if a forced order of $U$ is forbidden, or either interval test fails using $b_0,\alpha$ respectively.

Bisect every unresolved nonsingleton at its integer midpoint. Thus each rejection holds simultaneously throughout the interval discarded. Counts from the run are as follows.

| $j$ | $m$ range | endpoints | individual $(m,N,d,s)$ covered | interval nodes | unresolved singletons |
|---:|---|---:|---:|---:|---:|
|4|9–499|981|5,103,913,514|316,917|24|
|5|23–499|954|5,103,900,318|325,054|0|
|6|30–499|940|5,103,868,650|337,914|0|

## 7. All 24 remaining cases of the fourth stage — PROVED

The code asserts equality of the singleton list with the following table before the last checks.

| $m$ | $N$ | $t$ | $s$ |
|---:|---|---:|---|
|9|13, 14|7|9–12|
|9|13|8|11–16|
|9|14|8|10–16|
|11|17, 18|10|15|
|13|23|11|21|

### 7.1. Order nine and $X(21,9)$

For each $(t,s)$ enumerate the possible $S$ as in REPORT2 §8. The generator sorts target degrees (all at least two, sum $2s$), fixes vertices in order and chooses the required later neighbours by prefixes within classes of equal target degree and earlier neighbours. As in §3 these permutations preserve the fixed part, proving coverage. For each subset record whether it is a core. For orders 6 and 7 record the pairs of marks, repetition allowed, for which adding one incidence at each mark gives minimum degree two in the chosen subset. Both marks must belong to the subset. This is exactly the deficiency test of §8, including a possible deficit of two at a repeated mark.

Let $I$ now be the actual core orders in $S$. If every unordered mark pair is covered at size 6, then no three-vertex path joins attachments, by completing it to a nine-core. Full coverage at size 7 implies independence of $T$ in the same way. Use $A$ for the union of the marks of all pairs **uncovered** at size 7. Every nonisolated vertex of $H[T]$ attaches in $A$, since its incident edge inside $T$ would otherwise complete a nine-core. If there is an uncovered pair, record all orders $i\le7$ of cores in $S$ containing all of $A$. The signature consists of $I$, the two full-coverage flags and this last set of orders.

For each such $i$, put $r=9-i$. There is no $r$-subset of $T$ inducing minimum degree at least one. Such a set uses only nonisolated vertices, and the core containing $A$ would supply their second neighbours. This gives the following upper bound on $e(T)$.
$$\max\left(\lfloor l/2\rfloor,\ \begin{cases}\lfloor(r-1)^2/4\rfloor&6\in I,\\ C(r-1)&6\notin I.\end{cases}\right).$$
Indeed if all nontrivial components are edges the matching bound works. If one has size at least three, every size from two to the total number of nonisolated vertices is attainable without isolates. A connected component supplies all sizes from two to its order by growing a connected set. Starting with the component of size at least three, adjoining the options zero or $2,\ldots,c$ from each further component leaves no gap. Hence at most $r-1$ vertices are nonisolated. With $6\in I$ the whole of $U$ is triangle-free, giving the improved bound.

Minimize these caps with $C(l)$, or use zero under full coverage at seven. Call the result $D$. Put $w=u-l$. Always $b\le D+C(u)-C(l)$. If $4$ or $5$ belongs to $I$, $U$ cannot contain $K_{2,3}$, which would supply both orders 4 and 5. Thus any pair outside $T$ in $U$ has at most two common neighbours in $T$. Summing $a\le1+C(a)$ for the numbers $a$ of neighbours of individual attachments in $U\setminus T$ gives at most $l+2C(w)$ crossing edges. Consequently $b\le D+l+3C(w)$.

For every signature and $l=0,\ldots,u$, take $b=E-s-l$ exactly. Test (15), the individual $P$ and interval bounds for missing $9-I$ and 9 in $U$, the applicable bounds (16), $b\ge(\delta-1)l$ under independence, and the two caps just derived. The function `test9` finds no survivor.

| $t$ | increasing $s$ | generator leaves, including repeats | distinct signatures |
|---:|---|---|---|
|7|9–12|148, 199, 205, 199|10, 4, 2, 2|
|8|10–16|783, 1795, 2479, 3025, 3610, 3640, 2931|36, 14, 9, 4, 3, 2, 2|

At $N=13$ this excludes 45 edges. A leaf on the 43-edge extremizer at $N=12$ gives 44. At $N=14$ it excludes 47 edges and REPORT2 §7.1 gives 46.

### 7.2. Order eleven

Here $S$ has ten vertices and fifteen edges and misses orders 4 and 5 by the forced orders in $U$. Triangles must be vertex-disjoint, since two intersecting triangles give order 4 or 5. Remove one edge of each. The remainder has girth at least six and at most $B(10,6)=12$ edges. Thus there are three triangles. Each pair has at most one crossing edge, since two give a four-cycle or two intersecting triangles. The last vertex can have at most one neighbour per triangle. All six possible additional edges must be present. But the last vertex, its links into any two triangles, and their joining edge form a cycle using zero, one or two internal triangle edges to connect the endpoints. Length four or five is forbidden and length three gives intersecting triangles.

### 7.3. Order thirteen

Here $U$ has 24 vertices, $b\ge52$, and misses orders 7, 8, 9. If a triangle exists, every inclusion-maximal core of order at most six contains it, since adjoining it gives order at most nine. Two such maximal cores would overlap in at least three vertices and again have union of order at most nine. Thus there is just one. Keeping a spanning forest inside it gives $b\le B(24,10)+C(5)=28+10$.

For the triangle-free case bound edges on $v$ vertices with the same three orders absent by $D_v$, starting at $D_0,D_1,D_2,D_3=0,0,1,2$. For $4\le v\le24$ take the maximum of
$$D_{v-1}+2,\qquad B(v,10),\qquad
\lfloor y^2/4\rfloor+D_{v-y}+\lfloor(v-y)/3\rfloor\quad(4\le y\le\min(6,v)).$$
Delete a vertex of degree at most two if possible. Otherwise either girth is at least ten or there is a largest core of order $y\le6$. It is closed. Its attachments are independent with disjoint outside neighbourhoods, since extending by two or three vertices would give a larger core of order at most nine. Each attachment has at least two outside neighbours by minimum degree three, giving the last summand. The core itself is triangle-free. This proves the recurrence, which returns $D_{24}=49<52$. All residual cases are now excluded, completing (14).

## 8. Small parameters and reproduction

### 8.1. What is already different — PROVED

The table uses “first saving at least $j$”, so a jump may cross several thresholds. The left triple is the formal extension of the three expressions, outside Henriksson's stated large-$k$ range. For the right side, subtract $C(k+1)+N$ from the complement counts in materials/exact_1.md §2 through order 20, then use the two additional constructions below.

| $k$ | $(H_4,H_5,H_6)$ | established $(Q_4,Q_5,Q_6)$ or bounds |
|---:|---|---|
|2|(2, 2, 1)|(6, 7, 7)|
|3|(5, 5, 4)|(6, 7, 8)|
|4|(6, 7, 7)|(8, 9, 11)|
|5|(9, 10, 10)|(10, 11, 12)|
|6|(11, 12, 13)|$(12,14,[14,16])$|

In particular, at $k=6$ the table ends with savings 3, 4, 4 at $N=11,12,13$. It rules out both proposed later thresholds. Here is a witness at the very next $N$.

**$Q_5(6)=14$.** Subdivide Wagner as in §2.1 with lengths $22112211$ and $1114$. Label new internal vertices consecutively from 8 in edge-list order, along each edge in its listed direction. The last chord becomes $3,12,13,14,7$. Identify vertex 12 with a vertex of $K_7$. This gives 21 vertices and 40 edges. For **$Q_6(6)\le16$**, add the three-edge path $0,15,16,13$ with two new internal vertices, using fresh labels for the six other clique vertices. This gives 23 vertices and 43 edges. The function `explicit` checks the vertex and edge counts, simplicity, and all 203,490 and 490,314 eight-subsets respectively. In each subset at least one adjacency mask restricted to it has at most one bit. This direct check matters because for $k=6$ the strict rank-two inequality of §2 fails.

### 8.2. Remaining ranges — PROVED bounds, CONDITIONAL equalities

For $7\le k\le20$ the results give $H_4+1\le Q_5\le H_5$. For $7\le k\le27$ we have $Q_6\ge Q_5$ and $Q_6\ge H_4+1$, improved to $Q_6\ge H_5+1$ when $k\ge21$. Section 2 gives $Q_6\le H_6$ in this range except at 7, 10 and 14. At those three parameters the following weaker bounds hold.

| $k$ | upper bound on $Q_6$ | construction |
|---:|---:|---|
|7|18|Use the §2.2 construction on $K_{3,4}$ (each edge has length two) and identify at any internal vertex. All cycles have length 8 or 12.|
|10|27|Use the Petersen edge order of §2.2 with lengths $(1,1,3,3,3,3,3,3,1,1,3,3,1,1,2)$ and a bridge.|
|14|38|Use Petersen with lengths $(1,3,3,3,5,3,3,5,1,3,3,4,1,3,3)$ and identify on edge 4.|

The last two rows use the same cycle test as §2. These exceptions describe the reach of the constructions. They establish no discrepancy for $k\ge7$. The proposed equalities outside the proved ranges would still require exclusions before the thresholds and, at those three sixth-stage parameters, matching attainment. The certified small discrepancies concern extrapolation below the stated $2^{16}$ cutoff of the formula in the supplied background.

### 8.3. Reproduction — PROVED check results

From the folder containing README.md, with the original work/verify2.py and materials/exact_1.md in place, run

```sh
python3 -B work/kernels3.py
python3 -B work/verify3.py
```

Both use only Python's standard library and the local files. Keep assertions enabled. The first checks the kernel enumeration, cycle lengths, a few endpoint inequalities and the extra $k=6$ witnesses. The second prints the counts in §§6–7, checks the final three small orders and prints the table-only first occurrences through order 20. In that output `None` for $k=6$ means the threshold was beyond the table. Both scripts passed. These checks are reproducible parts of the argument. They do not independently certify the input tables or replace review of the mathematical reductions.

