# Erdős Problem #614: $f(2k+1,k)$ and the band $n\le 2k$ for every $k\ge 2$

## 1. The problem and the result

[Erdős Problem #614](https://www.erdosproblems.com/614) (Faudree, Rousseau and Schelp, *Problems in graph
theory from Memphis*, 1997):

> Let $f(n,k)$ be minimal such that there is a graph with $n$ vertices and $f(n,k)$ edges where every set of
> $k+2$ vertices induces a subgraph with maximum degree at least $k$. Determine $f(n,k)$.

**Theorem.** For every $k\ge 2$:
1. $f(n,k)=\frac{(n-k-1)(n+k-2)}{2}$ for $k+2\le n\le 2k$;
2. $f(2k+1,k)=\frac{3k^2-k}{2}-1$.

(For $n=k+1$ the formula in 1 gives $0=f(k+1,k)$ as well.) The upper bounds come from known constructions
(Section 3). The proof of the lower bounds is a strong induction on $k$ written out by hand (Sections 4 to 9);
its base cases $k\le 7$ are the exact values computed by two independent programs (Section 10).

**Status.** Hand proof of the induction step plus computer-checked base cases. The proof was checked by two
separate AI referee sessions that did not write it (Section 12); neither found a gap. It has not been peer
reviewed, no human expert has checked it, and it is not formalized in Lean. Please read it as a claim, and if
you find a problem, we would like to hear about it.

## 2. Reformulation and notation

Take complements (Tang and Ma). Let $H=\overline G$ and let $X$ be a $(k+2)$-set. For $v\in X$,
$\deg_{G[X]}v+\deg_{H[X]}v=k+1$, so $\max\deg G[X]\ge k$ if and only if $\min\deg H[X]\le 1$. Put $m=k+2$.

- A **core** of a graph is a non-empty vertex set $W$ such that the induced subgraph on $W$ has minimum degree
  $\ge 2$. Its **order** is $|W|$.
- A graph is **$F_r$-free** if it has no core of order $r$.
- $\mathrm{ex}^{\ast}(N,r)$ is the largest number of edges of an $F_r$-free graph on $N$ vertices.

Then $f(n,k)=\binom n2-\mathrm{ex}^{\ast}(n,k+2)$. We use these facts throughout.

- **(F1)** Every subgraph of an $F_r$-free graph is $F_r$-free (a core of a subgraph is a core of the graph).
  So deleting edges or vertices keeps a graph $F_r$-free.
- **(F2)** The union of two cores is a core (every vertex keeps its two neighbours inside its own core). In
  particular, two cores in disjoint vertex sets give a core whose order is the sum of their orders.
- **(F3)** The vertex set of a cycle is a core, and every core contains a cycle. A core of order 3 is a
  triangle. A graph on 4 vertices with minimum degree $\ge 2$ is $C_4$, $K_4-e$ or $K_4$, so a graph is
  $F_4$-free if and only if it has no $C_4$ subgraph.
- **(F4)** Every graph $G$ has a largest core, the union of all its cores (possibly empty). It is what remains
  after repeatedly deleting vertices of degree $\le 1$. Each deletion removes at most one edge, so
  $e(G)\le e(G[Q])+|V(G)|-|Q|$ for the largest core $Q$; and if $Q$ is empty, $G$ is a forest.

Write $n=m+t$ and $\Phi(m,t)=\binom{m-1}2+t+1$, and define

- $\mathrm{BAND}(m)$: $\mathrm{ex}^{\ast}(m+t,m)\le\Phi(m,t)$ for every $0\le t\le m-4$;
- $\mathrm{BDRY}(m)$: $\mathrm{ex}^{\ast}(2m-3,m)\le\binom{m-1}2+m-1=\binom m2$.

**Theorem (complement form).** For every $m\ge 4$, $\mathrm{BAND}(m)$ and $\mathrm{BDRY}(m)$ hold, and both
bounds are attained.

This is the Theorem of Section 1: with $k=m-2$ and $n=m+t$ one has
$\binom n2-\Phi(m,t)=\frac{(n-k-1)(n+k-2)}2$, and at $n=2m-3=2k+1$,
$\binom{2k+1}2-\binom{k+2}2=\frac{3k^2-k}2-1$.

$\mathrm{BAND}(m)$ at $t=0$ is trivial: a graph on $m$ vertices with more than $\binom{m-1}2+1$ edges has no
vertex of degree $\le 1$ (deleting it would leave more than $\binom{m-1}2$ edges on $m-1$ vertices), so all
$m$ vertices form a core.

## 3. The constructions (lower bounds on $\mathrm{ex}^{\ast}$)

These are known (Erdős–Reid–Schelp–Staton for the first; Caleshu, Koch and Yu for the second).

- $K_{m-1}$ plus $t+1$ further vertices, each joined to one clique vertex: $m+t$ vertices and $\Phi(m,t)$
  edges. Any $m$-set contains one of the added vertices, which has at most one neighbour in it. So the graph is
  $F_m$-free.
- $K_{m-1}$ and a disjoint cycle $C_{m-2}$, plus one edge $ac$ with $a$ in the clique and $c$ on the cycle:
  $2m-3$ vertices and $\binom{m-1}2+m-1$ edges. Let $X$ be an $m$-set. $X$ cannot lie inside the clique. If $X$
  contains some but not all cycle vertices, the cycle vertices in $X$ induce a union of paths; a path with one
  vertex has at most one neighbour in $X$ (only through $ac$), and a path with two or more vertices has two ends
  with one path neighbour each, of which at most one is $c$, so the other has only one neighbour in $X$. If $X$ contains the whole cycle, it contains
  exactly two clique vertices, and one of them is not $a$, so it has only one neighbour in $X$. So no $m$-set is
  a core.

So $\mathrm{ex}^{\ast}(m+t,m)\ge\Phi(m,t)$ and $\mathrm{ex}^{\ast}(2m-3,m)\ge\binom{m-1}2+m-1$, and the Theorem says these
are equalities.

## 4. Four basic lemmas

These are also in [WRITEUP.md](WRITEUP.md), Section 4.2 (Lemma 1 below is the last line of
the proof of Lemma 5 there, Lemma 2 is Lemma 3 there, Lemma 3 is Lemma 4(b), Lemma 4 is the claim in Lemma 6).

**Lemma 1 (closure).** If $S$ is a core of order $m-1$ in an $F_m$-free graph, every vertex outside $S$ has at
most one neighbour in $S$.
*Proof.* Otherwise $S$ plus that vertex is a core of order $m$. ∎

**Lemma 2 (a low vertex).** In an $F_m$-free graph on $m+t$ vertices at most $m-1$ vertices have degree
$\ge t+2$. In particular some vertex has degree $\le t+1$.
*Proof.* A vertex of an $m$-set $X$ has at most $t$ neighbours outside $X$. If $m$ vertices of degree $\ge t+2$
existed, they would form a core of order $m$. ∎

**Lemma 3 (minimum degree at the boundary).** Assume $\mathrm{BAND}(m)$. An $F_m$-free graph on $2m-3$
vertices with exactly $\binom{m-1}2+m$ edges has minimum degree $\ge 3$.
*Proof.* Deleting a vertex of degree $\le 2$ leaves an $F_m$-free graph on $2m-4=m+(m-4)$ vertices with at
least $\binom{m-1}2+m-2=\Phi(m,m-4)+1$ edges, against $\mathrm{BAND}(m)$. ∎

**Lemma 4 (a light pair).** Let $m\ge 9$ and let $H$ have $2m-3$ vertices and exactly $\binom{m-1}2+m$ edges.
Then there are vertices $x\ne y$ with $d(x)+d(y)-[xy]\le m-1$, where $[xy]=1$ if $xy$ is an edge and $0$
otherwise.
*Proof.* Suppose $d(x)+d(y)-[xy]\ge m$ for all $x\ne y$. Here $2e(H)=m^2-m+2$. Let $a$ be the minimum degree
and $v$ a vertex of degree $a$. Every other vertex has degree $\ge m-a$, and the $a$ neighbours of $v$ have
degree $\ge m+1-a$, so $2e\ge a+a(m+1-a)+(2m-4-a)(m-a)=2a+(2m-4)(m-a)$. This decreases in $a$, so for
$a\le\frac{m-1}2$ it is $\ge m^2-3>m^2-m+2$. Hence $a\ge\frac m2$. If $m$ is odd, $a\ge\frac{m+1}2$ and
$2e\ge(2m-3)\frac{m+1}2>m^2-m+2$ because $m>7$. If $m$ is even and $a\ge\frac m2+1$, then
$2e\ge(2m-3)(\frac m2+1)>m^2-m+2$. So $m$ is even and $a=\frac m2$. Let $I$ be the set of vertices of degree
$\frac m2$ and $i=|I|$. Two vertices of $I$ are not adjacent (they would give $\frac m2+\frac m2-1=m-1$). All
other vertices have degree $\ge\frac m2+1$, so $2e\ge(2m-3)\frac m2+(2m-3-i)$, which gives $i\ge\frac{3m}2-5$.
Since $I$ is independent, the edges at its vertices are distinct, so
$e\ge i\cdot\frac m2\ge(\frac{3m}2-5)\frac m2>\frac{m^2-m+2}2$, where the last step is $m^2-8m-4>0$, true for
$m\ge 9$. Contradiction. ∎

## 5. The induction hypothesis

Fix $m\ge 10$ and assume $\mathrm{BAND}(r)$ and $\mathrm{BDRY}(r)$ for all $4\le r< m$. In $\mathrm{ex}^{\ast}$ form:

- **(IH1)** $\mathrm{ex}^{\ast}(N,r)\le\binom{r-1}2+N-r+1$ for $4\le r< m$ and $r\le N\le 2r-4$;
- **(IH2)** $\mathrm{ex}^{\ast}(2r-3,r)\le\binom r2$ for $4\le r< m$.

Section 7 proves $\mathrm{BAND}(m)$; Section 8 then proves $\mathrm{BDRY}(m)$, using $\mathrm{BAND}(m)$. There
is no induction on $t$.

## 6. Three lemmas

**Lemma A (dense graphs have cores of all small orders).** Assume (IH1) and (IH2). Let $7\le N< m$ and let $G$
be a graph on $N$ vertices with $e>N^2/4$ edges. Put $r_1=\lfloor\frac{N+3}2\rfloor$ and let $h$ be the largest
integer in $[r_1,N]$ such that $e>\binom{r-1}2+N-r+1$ for every $r$ with $r_1< r\le h$. Then $G$ has a core of
order $r$ for every $3\le r\le h$.

*Proof.* $r=3$: Mantel's theorem gives a triangle. $r=4$: by (F3) we need a $C_4$, and Reiman's bound
$\mathrm{ex}(N,C_4)\le\frac N4(1+\sqrt{4N-3})$ is $\le N^2/4$ for $N\ge 6$ (this is $N^2-6N+4\ge 0$).

$5\le r\le r_1$: then $N\ge 2r-3$, and $r< N< m$. Suppose $G$ is $F_r$-free. Every $(2r-3)$-subset induces an
$F_r$-free graph (F1), so it spans at most $\binom r2$ edges by (IH2). Averaging over all $(2r-3)$-subsets
(each edge lies in the same number of them) gives
$e\le\binom N2\binom r2\big/\binom{2r-3}2=\binom N2\frac{r(r-1)}{(2r-3)(2r-4)}$. The ratio
$\frac{r(r-1)}{(2r-3)(2r-4)}$ decreases in $r$ and equals $\frac{10}{21}$ at $r=5$, so
$e\le\frac{10}{21}\binom N2=\frac5{21}N(N-1)< \frac{N^2}4$, a contradiction.

$r_1< r\le h$: then $r\ge\frac{N+4}2$, so $r\le N\le 2r-4$, and $r\le N< m$. By (IH1),
$\mathrm{ex}^{\ast}(N,r)\le\binom{r-1}2+N-r+1< e$ by the choice of $h$, so $G$ has a core of order $r$. ∎

**Lemma B (growing inside an almost complete core).** Let $m\ge 5$, and let $S$ be a core of order $m-1$ whose
induced graph misses $p\le m-4$ of the $\binom{m-1}2$ possible edges. Let $a,b\in S$ ($a=b$ allowed) and
$3\le r\le m-2$. Then there is $W\subseteq S$ with $|W|=r$ and $a,b\in W$ such that every
$w\in W\setminus\lbrace a,b\rbrace$ has at least two neighbours in $W$ and, if $a\ne b$, each of $a,b$ has at least one
neighbour in $W$.

*Proof.* Start. If $a\ne b$: each of the $m-3$ other vertices of $S$ that is not adjacent to both $a$ and $b$
accounts for a missing edge, and $p\le m-4$, so some $w_0$ is adjacent to both; take $W=\lbrace a,b,w_0\rbrace$. If $a=b$:
let $x=\deg_S(a)\ge 2$. There are $m-2-x$ missing edges at $a$, so at most $p-(m-2-x)\le x-2< \binom x2$ pairs
of neighbours of $a$ are non-adjacent; take adjacent neighbours $w_1,w_2$ and $W=\lbrace a,w_1,w_2\rbrace$.

Growth. Let $|W|=r'$ with $3\le r'\le m-3$. If no vertex outside $W$ had two neighbours in $W$, each of the
$m-1-r'\ge 2$ outside vertices would miss at least $r'-1$ edges to $W$, so
$p\ge(m-1-r')(r'-1)\ge 2(m-4)>m-4$ (the product is concave in $r'$ and equals $2(m-4)$ at both ends). So some
outside vertex has two neighbours in $W$; add it. The required property is kept. Repeat until $|W|=r$. ∎

**How Lemma B is used.** Let $H$ be $F_m$-free, $S$ as in Lemma B, and let $u\ldots v$ be a path in $H-S$ with
$j\ge 2$ vertices, where $u$ has a neighbour $a\in S$ and $v$ has a neighbour $b\in S$. Then $j\ge m-2$.
Indeed, if $2\le j\le m-3$, take $W$ from Lemma B with $r=m-j\in[3,m-2]$. In the union of the path and $W$
(an $m$-set) the inner path vertices have their two path neighbours, $u$ has its path neighbour and $a$, $v$
has its path neighbour and $b$, the vertices of $W\setminus\lbrace a,b\rbrace$ have two neighbours in $W$, and $a$ has a
neighbour in $W$ plus $u$ (if $a=b$, it has $u$ and $v$), likewise $b$. That is a core of order $m$.

**Lemma C (no cores in a window).** Let $G$ be a graph on $M$ vertices with minimum degree $\ge 2$ (so $V(G)$
is a core), let $\tau\in\lbrace 1,2\rbrace$ and let $\ell\ge 0$ be an integer with $2\ell\le M-\tau$. Suppose $G$ has no
core whose order lies in $[\ell+1,M-\tau]$. Let $Q$ be the union of all cores of order $\le\ell$, and $q=|Q|$.
- (a) If $q=0$ and $M\ge 6$, then $G$ is the cycle $C_M$; in particular $e(G)=M$.
- (b) If $q>0$, then $Q$ is a core and $3\le q\le\ell$. If moreover $M-q\ge 5$, then $G-Q$ is a path whose two
  ends have exactly one neighbour in $Q$ each and whose other vertices have none. In particular
  $e(G)=e(G[Q])+M-q+1\le\binom q2+M-q+1$.

*Proof.* The union of two cores of order $\le\ell$ is a core (F2) of order $\le 2\ell\le M-\tau$, so by
hypothesis its order is $\le\ell$. Hence $Q$ is empty or a core of order $\le\ell$, and every core not
contained in $Q$ has order $\ge M-\tau+1\ge M-1$.

(a) Every cycle is a core (F3), so every cycle has at least $M-1$ vertices. Let $C$ be a shortest cycle. If
$|C|=M$, a chord would give a shorter cycle, so $G=C_M$. If $|C|=M-1$, the remaining vertex $v$ has two
neighbours on $C$. They cut $C$ into two arcs with $M+1$ vertices in total (the two neighbours counted twice),
and $v$ together with the shorter arc is a cycle on at most $\frac{M+1}2+1< M-1$ vertices (as $M\ge 6$). This
contradicts the first sentence.

(b) $Q$ is a core, so $q\ge 3$, and $q\le\ell$. A vertex $v\notin Q$ with two neighbours in $Q$ would make
$Q\cup\lbrace v\rbrace$ a core of order $q+1\le\ell+1\le 2\ell\le M-\tau$ not contained in $Q$; impossible. So every vertex
outside $Q$ has at most one neighbour in $Q$. A cycle in $G-Q$ would be a core not contained in $Q$ with at
most $M-3$ vertices; impossible. So $F=G-Q$ is a forest on $n'=M-q$ vertices. Each of its vertices has degree
$\ge 2$ in $G$ and at most one neighbour in $Q$, so it has degree $\ge 1$ in $F$, and every leaf of $F$ has a
neighbour in $Q$; call a vertex of $F$ with a neighbour in $Q$ *attached*.

If $u\ne v$ are attached and lie in the same tree of $F$, then $Q$ plus the $u$–$v$ path of $F$ (say with
$k$ vertices) is a core not contained in $Q$, so $q+k\ge M-1$, that is $k\ge n'-1$. If $F$ had two trees, a
path between two leaves of one tree would miss the at least two vertices of the other; so $F$ is a tree. If
$F$ had three leaves $l_1,l_2,l_3$, the $l_1$–$l_2$ path would contain every vertex but $l_3$, and likewise for
the other two pairs; then the vertex $w$ of the $l_1$–$l_2$ path adjacent to $l_3$ must be the neighbour of
$l_2$ (the $l_1$–$l_3$ path misses only $l_2$) and also the neighbour of $l_1$, so the $l_1$–$l_2$ path is
$l_1wl_2$ and $n'=4$ (more leaves are impossible in the same way). So for $n'\ge 5$, $F$ is a path
$l_1\ldots l_2$. If an inner vertex $w$ were attached, the paths $l_1\ldots w$ and $w\ldots l_2$ would have $k_1+k_2=n'+1$
vertices with $k_1,k_2\ge n'-1$, so $n'\le 3$. Hence only the two ends are attached, each to exactly one vertex
of $Q$. Counting edges: $e(G)=e(G[Q])+(n'-1)+2$. ∎

**Remark (not used below).** Case (b) is even more restricted. Let $a,b\in Q$ be the neighbours of the two ends.
If $a=b$, then $a$ and the path form a cycle on $M-q+1$ vertices, which forces $q\le\tau$; impossible. If
$a\ne b$ and $R$ is a shortest $a$–$b$ path in $G[Q]$ with $s$ vertices, the path $F$ and $R$ form a cycle on
$M-q+s$ vertices not contained in $Q$, so $s\ge q-\tau+1$. For $\tau=1$, $R$ is an induced path through all of
$Q$, which contradicts minimum degree $\ge 2$ in $G[Q]$; so (b) with $M-q\ge 5$ never happens when $\tau=1$.
For $\tau=2$ the same reasoning gives $G[Q]\in\lbrace K_3,C_4,K_4-e\rbrace$, with $a,b$ non-adjacent when $q=4$. This was
pointed out by the second referee (Section 12) and confirmed there by exhaustive search ($M\le 10$, and $M=11$ with $\tau=2$). It would
shorten Sections 7 and 8, but we keep the reviewed argument, which does not need it.

## 7. Band step: $\mathrm{BAND}(m)$

Let $1\le t\le m-4$ and suppose $H$ is $F_m$-free on $m+t$ vertices with $e(H)\ge\Phi(m,t)+1=\binom{m-1}2+t+2$.

**Set-up.** By Lemma 2 pick $x$ with $d(x)\le t+1$. Then $H-x$ has $(m-1)+t$ vertices and at least
$\binom{m-1}2+1$ edges. For $t\le m-5$ this exceeds $\Phi(m-1,t)=\binom{m-2}2+t+1$, the bound of
$\mathrm{BAND}(m-1)$; for $t=m-4$ it exceeds $\binom{m-2}2+m-2=\binom{m-1}2$, the bound of $\mathrm{BDRY}(m-1)$.
So $H-x$, and hence $H$, has a core $S$ of order $m-1$. Let $U=V\setminus S$, so $N:=|U|=t+1\le m-3$. By Lemma 1
each $u\in U$ has at most one neighbour in $S$; let $T$ be the set of $u\in U$ that have one (so $|T|$ is the
number of edges between $S$ and $U$, and $|T|\le t+1$). Write $e_S=e(H[S])$, $e_U=e(H[U])$ and
$p=\binom{m-1}2-e_S$. Then

$$e_S+e_U+|T|\ \ge\ \binom{m-1}2+t+2.\qquad(1)$$

**Case 1: $H[U]$ is a forest**, with $c\ge 1$ components. Then $e_U=t+1-c$, and (1) gives $|T|\ge p+1+c$. Since
$|T|\le t+1$, $p\le t-c\le t-1\le m-5$. Since $|T|\ge c+1$, some tree contains two attached vertices
$u\ne v$, and the tree path from $u$ to $v$ has $j$ vertices with $2\le j\le t+1\le m-3$. This contradicts
Lemma B as used above.

**Case 2: $H[U]$ contains a cycle.** Let $Q$ be the largest core of $H[U]$ and $q=|Q|$, so
$3\le q\le t+1\le m-3$. By (F4), $e_U\le\binom q2+t+1-q$. Since $Q$ is a core of order $q$, by (F2) $S$ has no
core of order $m-q$.

*Case 2a: $q\le\frac{m-3}2$.* Then $r=m-q$ satisfies $4\le r< m$ and $r\le m-1\le 2r-4$, so by (IH1),
$e_S\le\binom{m-q-1}2+q$. Hence
$e(H)\le\binom{m-q-1}2+\binom q2+2t+2=\binom{m-1}2-q(m-q-1)+2t+2$, and with (1), $q(m-q-1)\le t\le m-4$. But
for $3\le q\le\frac{m-3}2$ the concave function $q(m-q-1)$ is at least $3(m-4)$. Contradiction.

*Case 2b: $q\ge\frac{m-2}2$.* Then $3\le r=m-q\le\frac{m+2}2$, so $m-1\ge 2r-3$, and $H[S]$ is $F_r$-free.
As in the proof of Lemma A (Mantel for $r=3$; the $C_4$ bound for $r=4$, as $m-1\ge 6$; averaging from (IH2)
for $r\ge 5$), $e_S\le(m-1)^2/4$. By (1) and $|T|\le t+1$,

$$e_U\ \ge\ \binom{m-1}2+1-\frac{(m-1)^2}4=\frac{(m-1)(m-3)}4+1\ >\ \frac{(m-3)^2}4\ \ge\ \frac{N^2}4.$$

By Section 9(i), $N\ge\max(7,\lceil\frac{m+1}2\rceil)$, and the number $h$ of Lemma A for $H[U]$ satisfies
$h\ge\lceil\frac{m+1}2\rceil$ (recall $h\le N$ by definition, and
$r_1=\lfloor\frac{N+3}2\rfloor\le\lfloor\frac m2\rfloor$). So $H[U]$ has a core of every order $3\le j\le h$, and by (F2) $S$ has no core with order in
$[m-h,m-3]$. Put $\ell=m-1-h\le\lfloor\frac{m-3}2\rfloor$. Lemma C applies to $G=H[S]$ with $M=m-1$, $\tau=2$
(the window is $[\ell+1,M-2]=[m-h,m-3]$, and $2\ell\le m-3$). Let $Q_S$ and $q_S$ be as in Lemma C.

- $q_S=0$: then $e_S=m-1$. But (1) with $e_U\le\binom{m-3}2$ and $|T|\le t+1$ gives
  $e_S\ge\binom{m-1}2-\binom{m-3}2+1=2m-4>m-1$. Contradiction.
- $q_S\ge 3$: here $M-q_S\ge m-1-\ell=h\ge\frac{m+1}2\ge 5$, so Lemma C(b) gives $e_S\le\binom{q_S}2+m-q_S$.
  And $H[U]$ has no core of order $j^*=m-q_S\ge m-\ell=h+1$.
  - If $j^*\le N$: from $h\ge\lfloor\frac{N+3}2\rfloor$ we get $j^*\ge\frac{N+4}2$, so $N\le 2j^*-4$, and
    $4\le j^*\le N< m$. By (IH1), $e_U\le\binom{m-q_S-1}2+N-m+q_S+1$. Then
    $e(H)\le\binom{q_S}2+\binom{m-q_S-1}2+2t+3=\binom{m-1}2-q_S(m-q_S-1)+2t+3$, and (1) gives
    $q_S(m-q_S-1)\le t+1\le m-3$. But $3\le q_S\le\ell\le\frac{m-3}2$ gives $q_S(m-q_S-1)\ge 3(m-4)>m-3$.
    Contradiction.
  - If $j^*>N$: then $N\le m-1-q_S$ and $e_U+|T|\le\binom N2+N=\binom{N+1}2\le\binom{m-q_S}2$, so
    $e(H)\le\binom{q_S}2+\binom{m-q_S}2+m-q_S=\binom{m-1}2+2m-1-q_S(m-q_S+1)$. Then (1) gives
    $q_S(m-q_S+1)\le 2m-3-t\le 2m-4$, but $q_S(m-q_S+1)\ge 3(m-2)$ for $3\le q_S\le m-2$. Contradiction.

So $\mathrm{BAND}(m)$ holds. ∎ (This step uses $\mathrm{BAND}(m-1)$, $\mathrm{BDRY}(m-1)$ and (IH1), (IH2) for
$r< m$.)

## 8. Boundary step: $\mathrm{BDRY}(m)$

Suppose $H$ is $F_m$-free on $2m-3$ vertices with at least $\binom{m-1}2+m$ edges. Delete edges until exactly
$\binom{m-1}2+m$ remain; by (F1) the graph stays $F_m$-free.

**Set-up.** By $\mathrm{BAND}(m)$ (Section 7) and Lemma 3, $H$ has minimum degree $\ge 3$. Lemma 4 gives
$x\ne y$ with $d(x)+d(y)-[xy]\le m-1$. Then $H-x-y$ has $2(m-1)-3$ vertices and at least $\binom{m-1}2+1$
edges, more than the $\mathrm{BDRY}(m-1)$ bound $\binom{m-1}2$. So there is a core $S$ of order $m-1$. The set
$U=V\setminus S$ has $m-2$ vertices, each with at most one neighbour in $S$ (Lemma 1), so by minimum degree
$\ge 3$ each has at least two neighbours in $U$: **$U$ is a core of order $m-2$.** With $T$, $e_S$, $e_U$, $p$
as before,

$$e_S+e_U+|T|=\binom{m-1}2+m,\qquad |T|\le m-2.\qquad(2)$$

**Case D: $e_S>(m-1)^2/4$.** Lemma A for $H[S]$ ($N=m-1$, so $7\le N< m$): $S$ has cores of all orders
$3\le r\le h_S$, where $h_S\ge r_1=\lfloor\frac{m+2}2\rfloor$. So by (F2) $U$ has no core with order in
$[m-h_S,m-3]$. Put $\ell=m-1-h_S\le\lfloor\frac{m-3}2\rfloor$. Lemma C applies to $H[U]$ with $M=m-2$, $\tau=1$
(the window is $[\ell+1,M-1]=[m-h_S,m-3]$ and $2\ell\le m-3=M-1$).

- $q=0$: $H[U]=C_{m-2}$, so $e_U=m-2$, and (2) gives $|T|=p+2$. So $p\le m-4$ and there are two attached
  vertices $u\ne v$. They cut the cycle into two arcs with $j_1+j_2=m$ vertices ($u$ and $v$ counted in both),
  and the shorter arc is a $u$–$v$ path with $2\le j\le\frac m2\le m-3$ vertices. This contradicts Lemma B as used
  above. (The extremal graph of Section 3 sits exactly here: $p=0$, $|T|=1$, one edge fewer.)
- $q\ge 3$: $M-q\ge m-2-\ell\ge\frac{m-1}2\ge 4.5$, so $M-q\ge 5$ and Lemma C(b) gives
  $e_U\le\binom q2+m-1-q$. $S$ has no core of order $m-q$, and $m-q\ge m-\ell\ge\frac{m+3}2$, so
  $m-q\le m-1\le 2(m-q)-4$ and (IH1) gives $e_S\le\binom{m-q-1}2+q$. With $|T|\le m-2$:
  $e(H)\le\binom{m-1}2-q(m-q-1)+2m-3$, so (2) gives $q(m-q-1)\le m-3<3(m-4)$, while $3\le q\le\frac{m-3}2$
  gives $q(m-q-1)\ge 3(m-4)$. Contradiction.

**Case Sp: $e_S\le(m-1)^2/4$.** By (2),
$e_U\ge\binom{m-1}2+m-\frac{(m-1)^2}4-(m-2)=\frac{(m-1)(m-3)}4+2>\frac{(m-2)^2}4=\frac{N^2}4$ with $N=m-2\ge 8$. By Section 9(ii) the number $h$ of Lemma A for $H[U]$ is
$\ge\lceil\frac{m+1}2\rceil$. So $S$ has no core with order in $[m-h,m-3]$; put
$\ell=m-1-h\le\lfloor\frac{m-3}2\rfloor$ and apply Lemma C to $H[S]$ with $M=m-1$, $\tau=2$.

- $q_S=0$: $e_S=m-1$; but (2) with $e_U\le\binom{m-2}2$ and $|T|\le m-2$ gives $e_S\ge m$. Contradiction.
- $q_S\ge 3$: $M-q_S\ge m-1-\ell=h\ge 6$, so Lemma C(b) gives $e_S\le\binom{q_S}2+m-q_S$. $H[U]$ has no core of
  order $j^*=m-q_S$, where $h+1\le j^*\le m-3< N$, and $N\le 2j^*-4$ because $j^*\ge h+1\ge\frac{m+3}2$. By (IH1),
  $e_U\le\binom{m-q_S-1}2+q_S-1$. So $e(H)\le\binom{m-1}2-q_S(m-q_S-1)+2m-3$, and (2) gives
  $q_S(m-q_S-1)\le m-3<3(m-4)$, against $3\le q_S\le\frac{m-3}2$. Contradiction.

So $\mathrm{BDRY}(m)$ holds. ∎

## 9. The arithmetic side conditions (all $m\ge 10$)

(i) *Band, Case 2b.* There $N\le m-3$ and $\binom N2\ge e_U\ge\frac{(m-1)(m-3)}4+1$.
- $N\ge\frac{m+1}2$: if $N\le\frac m2$ then $\binom N2\le\frac{m(m-2)}8$, and
  $\frac{m(m-2)}8< \frac{(m-1)(m-3)}4+1$ is $m^2-6m+14>0$. True.
- $N\ge 7$: $\frac{(m-1)(m-3)}4+1\ge 16.75>\binom 62$ for $m\ge 10$.
- $h\ge\lceil\frac{m+1}2\rceil=\lfloor\frac{m+2}2\rfloor$: we need $e_U>\binom{r-1}2+N-r+1$ for
  $r_1< r\le\min(N,\lfloor\frac{m+2}2\rfloor)$ (and $N\ge\lfloor\frac{m+2}2\rfloor$ by the first item). There
  $\binom{r-1}2\le\frac{m(m-2)}8$ and $N-r+1\le\frac{N-2}2\le\frac{m-5}2$, and
  $\frac{m(m-2)}8+\frac{m-5}2< \frac{(m-1)(m-3)}4+1$ is $m^2-10m+34>0$. True.

(ii) *Boundary, Case Sp.* $N=m-2$ and $r_1=\lfloor\frac{m+1}2\rfloor$. For odd $m$, $r_1=\lceil\frac{m+1}2\rceil$
already. For even $m$ one more value $r=\frac m2+1$ is needed:
$\binom{m/2}2+m-2-\frac m2=\frac{m^2+2m-16}8< \frac{(m-1)(m-3)}4+2$ is $m^2-10m+38>0$. True.

(iii) *Ranges.* Lemma A needs $N\ge 7$ (the $C_4$ bound needs $N\ge 6$); Lemma C(a) needs $M\ge 6$ and (b) needs
$M-q\ge 5$; Lemma 4 needs $m\ge 9$; (IH1) and (IH2) are used only with $4\le r< m$ (in fact (IH1) only with
$r\ge 6$ and (IH2) only with $5\le r\le\frac{m+2}2$). All of this holds for $m\ge 10$. For $m=9$ one sub-case
of Case 2b ($N=6$) falls outside, which is why the base goes up to $m=9$.

`allk/numerics.py` evaluates $h$, $\ell$ and every condition and inequality of Sections 7 and 8 in exact integer
arithmetic for each $m$ and each admissible $N$; the second referee's `allk/referee2/num.py` does the same
independently, for all $t$, $q$, $q_S$ and every admissible $h$ (Section 11).

## 10. Base cases and conclusion

The step of Sections 7 and 8 works for every $m\ge 10$ and uses $\mathrm{BAND}(r)$, $\mathrm{BDRY}(r)$ for
$4\le r< m$. So the induction needs exactly $\mathrm{BAND}(r)$ and $\mathrm{BDRY}(r)$ for $4\le r\le 9$ ($k\le 7$),
that is, the values $\mathrm{ex}^{\ast}(n,r)$ for $r\le n\le 2r-3$, $4\le r\le 9$ (at most 15 vertices):

| $r$ ($k$) | $n=r,\dots,2r-3$ | $\mathrm{ex}^{\ast}(n,r)$ |
|---|---|---|
| 4 (2) | 4–5 | 4 6 |
| 5 (3) | 5–7 | 7 8 10 |
| 6 (4) | 6–9 | 11 12 13 15 |
| 7 (5) | 7–11 | 16 17 18 19 21 |
| 8 (6) | 8–13 | 22 23 24 25 26 28 |
| 9 (7) | 9–15 | 29 30 31 32 33 34 36 |

Each row is $\Phi(r,0),\dots,\Phi(r,r-4)$ followed by $\binom r2$. **Certificate:** these are the exact values
computed by the two independently written exhaustive solvers of [WRITEUP.md](WRITEUP.md), Section 4.1
(`exact/exact.c` and `check2/gen.c`), each run as a self-contained chain from $n=r$ that uses no outside
input; their logs are `exact/logs/m<r>_n<n>.log` and `check2/logs/m<r>_n<n>.log`. The two agree on every entry.
The correctness argument for the solvers (Lemmas 1 and 2 of WRITEUP.md) and their validation against labelled
brute force for $n\le 8$ are described there. `allk/base_cases.py` reads both sets of logs and checks the table
above; only the upper bounds are needed, the lower bounds being Section 3.

With the base $4\le m\le 9$ and the step for every $m\ge 10$, $\mathrm{BAND}(m)$ and $\mathrm{BDRY}(m)$ hold for
all $m\ge 4$, and Section 3 shows they are tight. This proves the Theorem.

**Consistency.** The earlier computer certification in this repository (WRITEUP.md) covers
$\mathrm{BAND}(m)$ and $\mathrm{BDRY}(m)$ for $m\le 15$ ($k\le 13$) by a different, computer-based method that
does not use Lemmas A, B, C; it agrees with the Theorem for $m=10,\dots,15$, which checks the conclusions of
the first six induction steps independently. The values also agree with the large $k$ preprints cited in Section 13.

## 11. Tests

All in `allk/` (commands and run times in README.md). They test the lemmas and the arithmetic on small cases;
they would catch a wrong lemma statement, not every possible slip in a hand argument.

| test | what it does | result |
|---|---|---|
| `base_cases.py` | reads both solvers' logs for $4\le m\le 9$, $m\le n\le 2m-3$ | all 27 values equal the formulas in both solvers |
| `numerics.py 10 700` | side conditions of Sections 7–9, exact integers | all hold for $10\le m\le 700$; $m=9$ fails only at $N=6$ |
| `test_lemmas.py A` | Lemma A on 329 446 dense graphs with 7–13 vertices (random, bipartite plus a few edges, clique plus sparse part, joins), including all labelled graphs on 7 vertices with 13 or 14 edges; orders of all cores by brute force | 0 violations |
| `test_lemmas.py B` | Lemma B, exhaustive for $m-1=4,\dots,7$ (8 186 cores), random for $m-1=8,\dots,11$ (620) | 0 violations |
| `test_lemmas.py C` | Lemma C (a), (b), both $\tau$, on cores with 9–13 vertices near the extremal structure (6 819 instances where the hypotheses hold) | 0 violations |
| `test_twoblob.py` | end to end and independent of the proof: random two-part graphs ($S$ a core of order $m-1$, at most one edge from each $u\in U$ to $S$) made $F_m$-free and then extended greedily to edge-maximal $F_m$-free graphs | $m=7,\dots,11$: 288, 275, 138, 51, 11 graphs, none reaches the threshold; the best is the threshold minus one in almost every case |
| `referee1/lemC.py` | first referee: Lemma C on 6 000 random cores with 7–11 vertices | 5 762 instances satisfy the hypotheses, 0 violations |
| `referee1/sa_ex.py` | first referee: local search for $F_r$-free graphs on 7–11 vertices | never beats the bounds used |
| `referee2/exA.c` | second referee: Lemma A over all labelled graphs on 7 vertices with 13–16 edges and on 8 vertices with 17, 18, 22 edges | no graph misses an order in $3..h$ |
| `referee2/lemB.py` | second referee: Lemma B, exhaustive for $m-1\le 7$ (883 302 instances), random to 11; with $p=m-3$ it finds 525 failing graphs at $m=8$, so the hypothesis $p\le m-4$ is sharp and the test is not vacuous | 0 violations |
| `referee2/lemC.c` | second referee: Lemma C over all labelled graphs with $M=10$ ($\tau=1,2$) and $M=11$ ($\tau=2$), by a depth-first search that prunes exactly | 0 violations (e.g. 41 731 200 cores for $M=11$, $\tau=2$) |
| `referee2/sa.c`, `ana.py` | second referee: simulated annealing for $\mathrm{ex}^{\ast}(N,r)$, all $3\le r\le N\le 14$ and six larger pairs | never above the bounds used; reaches them in every band and boundary cell for $N\le 14$ |
| `referee2/num.py 10 2000 400` | second referee: every range condition and final inequality, all $t$, $q$, $q_S$, $h$ | 0 failures for $10\le m\le 2000$; it does fail at $m=7,8,9$, as it should |

## 12. What is and is not verified

- **Base cases (computer).** $k\le 7$ rests on the two exact solvers and the trust argument in WRITEUP.md
  Section 4.1. They were written independently and agree on every value used.
- **Induction step (by hand).** Written out in full above. Two separate AI sessions that did not write the proof
  refereed it. The first re-derived every inequality, case split and range and found only wording points
  (applied). The second was adversarial: it re-derived every line, wrote its own exhaustive and
  random tests for each lemma (Section 11), checked all arithmetic for $10\le m\le 2000$, and found no gap. Both
  referees are the same family of AI models as the author, so this is a careful consistency check, not
  independent expert confirmation.
- **Not done.** No peer review, no check by a human expert, no Lean formalization. A Lean proof would also need
  the base cases $k\le 7$ in Lean, which is the expensive part.

## 13. Prior work and credits

We give a short proof, by induction on $k$ with computer-checked base cases $k\le 7$, that
$f(2k+1,k)=\frac{3k^2-k}2-1$ for every $k\ge 2$. As far as we can tell, this value was previously established
only for $k\le 13$ by computer (Shmalo's tables for $k\le 6$, our earlier computation for $7\le k\le 13$) and for
large $k$ in unrefereed preprints (Caleshu for $k\ge 660$; Koch, Henriksson and Yu for larger thresholds), so the
range $14\le k\le 659$ is new. The same induction gives another proof of the band formula
$f(n,k)=\frac{(n-k-1)(n+k-2)}2$ for $k+2\le n\le 2k$, which Caleshu has already claimed for all $k\ge 2$ by a
different argument. The proof is written out and was checked by an AI referee, but it is not formalized in Lean
and has not been checked by a human expert.

- **The problem:** Erdős; Faudree, Rousseau and Schelp, *Problems in graph theory from Memphis*, in The
  Mathematics of Paul Erdős II (1997), 7–26.
- **Classical results:** Erdős, Reid, Schelp and Staton, Discrete Math. 158 (1996) 283–286 (the baseline
  construction, conjectured exact, proved for $n-k=O(\sqrt k)$); Pikhurko and Thomason, Discrete Math. 248
  (2002) 125–141 (the formula holds for $n\le k+2+\frac{3k-2}8$ and fails for $n\ge 2k+3$).
- **Complement form:** Tang and Ma (Quanyu Tang's comment on the erdosproblems.com forum, 2026-01-07;
  github.com/QuanyuTang/erdos-614-turan-reduction).
- **The band $n\le 2k$ for all $k\ge 2$:** claimed by Caleshu (github.com/Caleshu/math-conjectures,
  `ResearchNotes/Erdos614`, 2026-11-29; unrefereed), by an analytic argument for $k\ge 294$ and integer
  checks below, with the equality cases. Caleshu also has a Lean proof for $2n\le 3k+2$
  (`Conjectures/Erdos614`). Our argument for the band is independent and different, not a first proof.
- **$f(2k+1,k)$ before this note:** $k=2,3$: OEIS A400809, A400627; $k\le 6$: Shmalo, Zenodo
  [25072443](https://zenodo.org/records/25072443); $7\le k\le 13$: our computation in this repository
  (WRITEUP.md); $k\ge 660$: Caleshu (`erdos-614-five-halves-k660.md`, unrefereed); $k\ge 1022$: Koch, Zenodo
  [24507081](https://zenodo.org/records/24507081) ($k\ge 10^5$ in v2, [24694560](https://zenodo.org/records/24694560));
  $k\ge 2^{16}$: Henriksson, Zenodo [24988474](https://zenodo.org/records/24988474); $k\ge 296\,099$: Yi Yu,
  Zenodo [24732919](https://zenodo.org/records/24732919). All of these agree with the Theorem.
- **The constructions** of Section 3: Erdős–Reid–Schelp–Staton (pendant vertices); the clique plus cycle plus
  bridge graph appears in Caleshu's notes and in Yu's and Koch's preprints.
- **The method** (cores of every order in dense graphs via the boundary values $\mathrm{ex}^{\ast}(2r-3,r)=\binom r2$,
  the window lemma, and induction on $k$ over the band and the boundary together): we did not find it
  elsewhere. The other proofs for large $k$ use different arguments with explicit large thresholds.

Literature search for this note: 2026-12-17, covering the erdosproblems.com page, forum and proof claims, arXiv,
Zenodo, aiXiv, OEIS, OpenAlex, MathOverflow, GitHub code, repository and issue search, and Left to Solve. Earlier
searches are listed in WRITEUP.md Section 6.
