# Erdős Problem #614: certified values of f(n,k), and f(2k+1,k) for all k ≤ 13

*Update: a hand proof for every $k\ge 2$, with the values below for $k\le 7$ as its base cases, is in
[PROOF_ALL_K.md](PROOF_ALL_K.md). This document describes the computer certification for $k\le 13$.*

## 1. The problem

[Erdős Problem #614](https://www.erdosproblems.com/614) (source: Faudree, Rousseau and Schelp, *Problems in
graph theory from Memphis*, 1997):

> Let $f(n,k)$ be minimal such that there is a graph with $n$ vertices and $f(n,k)$ edges where every set of
> $k+2$ vertices induces a subgraph with maximum degree at least $k$. Determine $f(n,k)$.

The same quantity is $q(k,2,n-k-2)$ in Erdős, Reid, Schelp and Staton (1996) and in Pikhurko and Thomason
(2002). formal-conjectures states it as `Erdos614.erdos_614` with an unspecified answer function; the
values below are not formalized there or anywhere else.

Trivial cases: $f(n,k)=0$ for $n\le k+1$, $f(k+2,k)=k$, $f(n,0)=0$, and $k=1$ is Mantel's theorem.

## 2. Results

Write $s=n-k-1$ and $B(n,k)=sk+\binom s2=\frac{(n-k-1)(n+k-2)}2$ (the "baseline" of Erdős–Reid–Schelp–Staton,
attained by the complement of $K_{k+1}$ with $s$ pendant vertices).

**Theorem (computer-assisted).** For every $2\le k\le 13$:
1. $f(n,k)=B(n,k)$ for $k+1\le n\le 2k$;
2. $f(2k+1,k)=B(2k+1,k)-1=\frac{3k^2-k}2-1$.

So $f(2k+1,k) = 4, 11, 21, 34, 50, 69, 91, 116, 144, 175, 209, 246$ for $k=2,\dots,13$. (It fails for $k=1$:
$f(3,1)=1$.)

**Table of certified values.** Every entry is an exact value (matching lower and upper bound). Entries in
bold are, as far as our search found (Section 6), not determined anywhere public; "B" marks the band
$n\le 2k$, where the value equals $B(n,k)$.

| k | n | f(n,k) |
|---|---|---|
| 2 | 4–20 | 2 4 8 12 17 23 29 37 45 54 64 75 87 100 114 129 144 (known: $\binom n2-\mathrm{ex}(n,C_4)$, OEIS A006855/A400809) |
| 3 | 5–23 | 3 7 11 15 22 29 37 45 54 63 76 88 101 114 129 144 160 176 197 (known: OEIS A400627) |
| 4 | 6–20 | 4 9 15 21 28 37 46 56 67 80 93 107 121 **138 155** |
| 5 | 7–20 | 5 11 18 26 34 44 54 66 **78 91 105 120 135 153** |
| 6 | 8–20 | 6 13 21 30 40 50 **62 74 88 102 118 134 152** |
| 7 | 9–19 | B for n ≤ 14 (7 15 24 34 45 57), **69 83 98 113 130** |
| 8 | 10–18 | B for n ≤ 16 (8 17 27 38 50 63 77), **91 107** |
| 9 | 11–19 | B for n ≤ 18 (9 19 30 42 55 69 84 100), **116** |
| 10 | 12–21 | B for n ≤ 20 (10 21 33 46 60 75 91 108 126), **144** |
| 11 | 13–23 | B for n ≤ 22, **175** |
| 12 | 14–25 | B for n ≤ 24, **209** |
| 13 | 15–27 | B for n ≤ 26, **246** |

The four smallest values that were open before this work, with the intervals that were known for them:
$f(14,6)=62$ (was $[59,62]$), $f(15,5)=78$ ($[77,79]$), $f(15,7)=69$ ($[66,69]$), $f(19,4)=138$ ($[136,138]$).

For $k=7$ the savings against $B$ at $n=15,\dots,19$ are $1,1,1,2,2$; for $k=8$ at $n=17,18$ they are $1,1$.
This matches the pattern proved on paper for large $k$ (saving 1 on $[2k+1,\lceil 5k/2\rceil-1]$, 2 at
$\lceil 5k/2\rceil$).

**What is new (as far as our search in Section 6 found).** The upper bounds $f\le B$ and $f(2k+1,k)\le B-1$ come from known constructions. New are the
lower bounds: the single values in bold for $k=4,\dots,8$, the lower bound $f(2k+1,k)\ge\frac{3k^2-k}2-1$ for
$7\le k\le 13$, and a machine check of the band $\frac{3k+2}2< n\le 2k$ for $7\le k\le 13$, which before was
covered only by an unreviewed paper argument (Section 6).

## 3. Reformulation

Let $H=\overline G$ and $S$ a $(k+2)$-set. For $v\in S$, $\deg_{G[S]}v+\deg_{H[S]}v=k+1$, so
$\max\deg G[S]\ge k$ iff $\min\deg H[S]\le 1$ (Tang and Ma). Put $m=k+2$ and call $H$ *$F_m$-free* if no
$m$-set induces a subgraph of minimum degree $\ge 2$. Then
$$f(n,k)=\binom n2-\mathrm{ex}^{\ast}(n,m),\qquad \mathrm{ex}^{\ast}(n,m)=\max\{e(H): H \text{ on } n \text{ vertices}, F_m\text{-free}\}.$$
Everything below works with $\mathrm{ex}^{\ast}$. Being $F_m$-free is inherited by subgraphs (fewer edges or fewer
vertices).

## 4. Method

### 4.1 Two exact solvers ($k\le 9$, $n\le 20$)

Both solvers decide, for given $(n,m)$, a threshold $E$ and proved upper bounds $U_j\ge\mathrm{ex}^{\ast}(j,m)$
($j< n$), whether an $F_m$-free graph on $n$ vertices with $\ge E$ edges exists, and return the maximum edge
count among all of them. A *chain* runs $n=m,m+1,\dots$ with $E=\mathrm{ex}^{\ast}(n-1,m)+1$ (attained by adding a
pendant vertex, so $E\le\mathrm{ex}^{\ast}(n,m)$), $U_j=\binom j2$ for $j< m$, and for $j\ge m$ only values proved
earlier in the same chain. No value is taken from the literature.

Both build graphs one vertex at a time and keep a graph only if it passes three rules:
(R1) the new vertex has minimum degree; (R2) the graph is $F_m$-free; (R3) the pair (edges, minimum degree) can
still be extended to $\ge E$ edges at level $n$ without exceeding any $U_j$ (a table computed backwards from
level $n$: at level $j$ require $e\le U_j$, $\delta j\le 2e$, and a next step $d\le\min(\delta+1,j)$ that is
feasible at level $j+1$).

**Lemma 1 (exact extension test).** Let $P$ be $F_m$-free and add a vertex $v$ with neighbourhood $N$. Then
$P+v$ has an $m$-set of minimum degree $\ge 2$ iff some $(m-1)$-set $S'\subseteq V(P)$ has
$\delta(P[S'])\ge 1$, $D(S')\subseteq N$ and $|N\cap S'|\ge 2$, where $D(S')$ is the set of vertices of degree
1 in $P[S']$.
*Proof.* Such an $m$-set must contain $v$ because $P$ is $F_m$-free; let $S'$ be the rest. Then
$\deg_S v=|N\cap S'|$ and, for $u\in S'$, $\deg_S u=\deg_{S'}u+[u\in N]$, which is $\ge 2$ iff
$\deg_{S'}u\ge 2$, or $\deg_{S'}u=1$ and $u\in N$. Read backwards, the same computation gives the converse. ∎

**Lemma 2 (nothing is lost by R1–R3).** Let $G$ be $F_m$-free on $n$ vertices with $e(G)\ge E$. Delete a vertex
of minimum degree repeatedly: $G=G_n\supset G_{n-1}\supset\dots\supset G_1$. Each $G_j$ is $F_m$-free, so
$e(G_j)\le\mathrm{ex}^{\ast}(j,m)\le U_j$; $\delta(G_j)\,j\le 2e(G_j)$; and $\delta(G_j)\le\delta(G_{j-1})+1$
because deleting a vertex lowers each degree by at most one. By downward induction every $(e(G_j),\delta(G_j))$
is feasible, and $G_j$ arises from $G_{j-1}$ by adding a vertex of minimum degree. So every such $G$ is built,
up to isomorphism, as long as isomorph rejection only removes isomorphic copies. ∎

The solvers differ in everything else; the second was written without reading the first one's code.
- **Solver 1** (`exact/exact.c`): breadth-first, one level at a time, isomorph rejection by a hash set of
  relabelled adjacency strings. Two graphs with equal key are isomorphic; if the key failed to be canonical we
  would only keep duplicates, so exhaustiveness does not depend on canonicity. The rules R1–R3 are label-free,
  so extending one representative per class suffices.
- **Solver 2** (`check2/gen.c`): depth-first canonical augmentation in McKay's style (a child is accepted only if
  the new vertex is the canonical choice among minimum-degree vertices, by a label-free invariant and then the
  canonical form of the parent), nothing stored. Here exhaustiveness does depend on the canonical form being a
  complete invariant; a paranoid mode recomputes it on a random relabelling of every accepted node, and the four
  target chains were rerun with it (no mismatch).

**Validation.** (a) For all $n\le 8$ and $3\le m\le n$, both solvers' class lists, weighted by $n!/|\mathrm{Aut}|$,
equal the per-edge-count numbers of labelled $F_m$-free graphs from naive labelled brute force (e.g.
98 929 588 labelled graphs for $(8,8)$). (b) With $F$ vacuous they reproduce the numbers of graphs on
$n\le 9$ vertices (OEIS A000088), and for $m=4$ the numbers of $C_4$-free graphs (A006786). (c) $m=4$ is the
$C_4$ problem and $m=3$ is Mantel: the chains reproduce $\mathrm{ex}(n,C_4)$ for $n\le 20$ (A006855) and
$\lfloor n^2/4\rfloor$. (d) Runs without pruning ($E=0$, $U_j=\binom j2$) give the same maxima for $n\le 12$.
(e) The four targets rerun with every $U_j$ ($j\ge m$) increased by one still find nothing above the claimed
value. (f) Every $\mathrm{ex}^{\ast}$ value in the table for $m=4,\dots,11$ ($k\le 9$), $n\le 20$, is produced by both solvers and
they agree everywhere (solver 2 does not go past $n=20$, so $k=3$, $n=21..23$ is solver 1 only; those three
values are in OEIS A400627 and match).

### 4.2 Two-blob certificates ($k=9,\dots,13$)

For $m\ge 11$ the solvers run out of memory or time at $n\approx 2m$. The band and the case $n=2k+1$ are then
proved by induction on $m$, with a computer check in each step. Notation: $n=m+t$,
$\Phi(m,t)=\binom{m-1}2+t+1$;
- BAND$(m,t)$: $\mathrm{ex}^{\ast}(m+t,m)\le\Phi(m,t)$, for $0\le t\le m-4$ (this is $f(n,k)\ge B(n,k)$);
- BDRY$(m)$: $\mathrm{ex}^{\ast}(2m-3,m)\le\binom{m-1}2+m-1$ (this is $f(2k+1,k)\ge\frac{3k^2-k}2-1$).

The lower bounds on $\mathrm{ex}^{\ast}$ (upper bounds on $f$) are Section 4.3. BAND$(m,0)$ is trivial.

**Lemma 3 (low vertices).** If $H$ is $F_m$-free on $m+t$ vertices, at most $m-1$ vertices have degree
$\ge t+2$. *Proof.* A vertex of an $m$-set has at most $t$ neighbours outside it, so $m$ such vertices would form
an $m$-set of minimum degree $\ge 2$. ∎

**Lemma 4 (minimum degree).** (a) If BAND$(m,t-1)$ holds, a counterexample to BAND$(m,t)$ has $\delta\ge 2$.
(b) If BAND$(m,m-4)$ holds, an $F_m$-free graph on $2m-3$ vertices with exactly $\binom{m-1}2+m$ edges has
$\delta\ge 3$. *Proof.* (a) Deleting a vertex of degree $\le 1$ leaves $\ge\Phi(m,t-1)+1$ edges on $m+t-1$
vertices. (b) Deleting a vertex of degree $\le 2$ leaves $\binom{m-1}2+m-2=\Phi(m,m-4)+1$ edges on $2m-4$
vertices. ∎

**Lemma 5 (split, band).** Assume BAND$(m-1,t)$ if $t\le m-5$ and BDRY$(m-1)$ if $t=m-4$. A counterexample $H$
to BAND$(m,t)$ has a partition $V=S\sqcup U$ with $|S|=m-1$, $\delta(H[S])\ge 2$, $|U|=t+1$, and every
$u\in U$ has at most one neighbour in $S$.
*Proof.* By Lemma 3 pick $x$ with $d(x)\le t+1$. Then $e(H-x)\ge\binom{m-1}2+1$ on $(m-1)+t$ vertices. This
exceeds $\Phi(m-1,t)=\binom{m-2}2+t+1$ when $t\le m-5$, and exceeds the BDRY$(m-1)$ bound
$\binom{m-2}2+m-2=\binom{m-1}2$ when $t=m-4$. So $H-x$ has an $(m-1)$-set $S$ of minimum degree $\ge 2$. A
vertex outside $S$ with two neighbours in $S$ would extend it to a bad $m$-set. ∎

**Lemma 6 (split, boundary).** Let $m\ge 9$ and assume BAND$(m)$ and BDRY$(m-1)$. If BDRY$(m)$ fails, there is
an $F_m$-free $H$ on $2m-3$ vertices with exactly $\binom{m-1}2+m$ edges and a partition $V=S\sqcup U$ with
$|S|=m-1$, $\delta(H[S])\ge 2$, $|U|=m-2$, every $u\in U$ with at most one neighbour in $S$, and
$\delta(H[U])\ge 2$.
*Proof.* Delete edges down to $\binom{m-1}2+m$; then $\delta\ge 3$ by Lemma 4(b), and $2e=m^2-m+2$.
*Claim:* some $x\ne y$ has $d(x)+d(y)-[xy]\le m-1$. If not, let $a=\delta(H)$ and $v$ a vertex of degree $a$.
Every other vertex has degree $\ge m-a$, and the neighbours of $v$ have degree $\ge m+1-a$, so
$2e\ge 2a+(2m-4)(m-a)$. For $a\le\frac{m-1}2$ this is $\ge m^2-3>m^2-m+2$. So $a\ge\lceil m/2\rceil$. For odd $m$,
$2e\ge(2m-3)\frac{m+1}2>m^2-m+2$ since $m>7$. For even $m$, $a\ge m/2+1$ gives $2e\ge(2m-3)(m/2+1)>m^2-m+2$; so
$a=m/2$, and the $i$ vertices of degree $m/2$ are pairwise non-adjacent (two adjacent ones would violate the
assumption). Then $2e\ge(2m-3)\frac m2+(2m-3-i)$ gives $i\ge\frac{3m}2-5$, and since these vertices are
independent, $e\ge i\frac m2\ge(\frac{3m}2-5)\frac m2>\frac{m^2-m+2}2$ for $m\ge 10$. Contradiction.
Now $e(H-x-y)\ge\binom{m-1}2+1$ on $2m-5$ vertices exceeds the BDRY$(m-1)$ bound $\binom{m-1}2$, so $H-x-y$ has an
$(m-1)$-set $S$ of minimum degree $\ge 2$; $U=V\setminus S$ has $m-2$ vertices, each with $\le 1$ neighbour in
$S$, and $\delta(H)\ge 3$ gives $\delta(H[U])\ge 2$. ∎

**Lemma 7 (profile and demand).** In the setting of Lemmas 5–6 let $T\subseteq U$ be the vertices with a
neighbour $s(u)\in S$. Define, with bits indexed by $(r,a)$, $a\in\{0,1,2\}$:
- $(r,a)\in\mathrm{demand}(U,T)$ if some $X\subseteq U$ with $|X|=m-r$ has no vertex of $X$-degree 0, and its
  vertices of $X$-degree 1 all lie in $T$ and are exactly $a$ in number;
- $(r,0)\in\mathrm{profile}(S)$ if some $r$-set $W\subseteq S$ has $\delta(H[W])\ge 2$; $(r,1)$ if for every
  $s\in S$ some $r$-set $W\ni s$ has $\deg_W w\ge 2$ for $w\ne s$ and $\deg_W s\ge 1$; $(r,2)$ if for every pair
  $s_1,s_2\in S$ (equal allowed) some $r$-set $W\supseteq\{s_1,s_2\}$ has
  $\deg_W w+[w=s_1]+[w=s_2]\ge 2$ for all $w\in W$.

If $H$ is $F_m$-free then $\mathrm{profile}(S)\cap\mathrm{demand}(U,T)=\emptyset$.
*Proof.* Take $X$ from the demand and $W$ from the profile chosen for the attachment points $s(x)$ of the $a$
vertices $x\in X$ of $X$-degree 1. In $X\cup W$ (an $m$-set) every $x$ has degree $\ge 2$ (directly, or 1 in $X$
plus $s(x)\in W$), and every $w\in W$ gains at least as many edges from $X$ as the definition credits it. ∎

The computer then tabulates, over all candidate $S$ (graphs on $m-1$ vertices with $\delta\ge 2$), the maximum
of $e(S)$ for each profile, and over all candidate $(U,T)$ the maximum of $e(U)+|T|$ for each demand (in the band
with $\deg_U u+[u\in T]\ge 2$ for all $u$, by Lemma 4(a); at the boundary with $\delta(U)\ge 2$). Since
$e(H)=e(S)+e(U)+|T|$ and Lemma 7 only drops constraints, a maximum over disjoint (profile, demand) pairs below
the target ($\Phi(m,t)+1$, resp. $\binom{m-1}2+m$) proves the case.

To keep the candidate lists small the driver uses four further restrictions, each a one-line consequence of the
above:
- **R1 (dichotomy).** If $e(S)>\mathrm{ex}^{\ast}(m-1,r)$ and $e(U)>\mathrm{ex}^{\ast}(|U|,m-r)$ for some $3\le r\le m-3$,
  then $S$ has an $r$-set and $U$ an $(m-r)$-set of minimum degree $\ge 2$; their union is a bad $m$-set. So only
  the surviving pairs of edge counts are listed. The $\mathrm{ex}^{\ast}$ values come from the logs of both solvers
  (the script aborts unless both certify the same value), from Mantel for $r=3$, and for $r\ge 12$ from bounds
  proved earlier in this chain.
- **R2 (sparse side).** If every surviving partner has more than $\mathrm{ex}^{\ast}(n',m-4)$ edges, it contains an
  $(m-4)$-set of minimum degree $\ge 2$, so the sparse side has no 4-set of minimum degree $\ge 2$ (no $C_4$
  subgraph), and only $C_4$-free graphs need to be listed.
- **R3 (V-pruning).** If $e(S)\ge\ell$ then $(r,0)\in\mathrm{profile}(S)$ for every $r$ with
  $\ell>\mathrm{ex}^{\ast}(m-1,r)$; a compatible $(U,T)$ avoids those bits, so $e(S)\ge\mathrm{target}-V_{\max}$,
  where $V_{\max}$ is the largest $U$-table entry avoiding them.
- **R4.** $\delta(S)\ge 2$ gives $e(S)\ge m-1$; the conditions on $U$ give a minimum for $e(U)$.

**Graph lists.** On $\le 10$ vertices the lists are all graphs (12 005 168 on 10 vertices, A000088). Larger lists
are "all graphs with $\le c$ edges" (dense sides use complements) and "all $C_4$-free graphs with $\le c$ edges",
produced by solver 1 with the cutoffs $U_j=\min(\binom j2,c)$ resp. $\min(\mathrm{ex}^{\ast}(j,4),c)$; Lemma 2 shows
these lists are complete. Every list was generated a second time by solver 2 with the same class counts per edge
number; for the unrestricted lists solver 2's orbit sums equal $\binom{\binom n2}{e}$ for every $e$, which proves
its list complete, and the full $C_4$-free lists on 11–14 vertices have the A006786 totals.

**Order and outcome.** Inputs: $\mathrm{ex}^{\ast}(n,r)$ for $r\le 11$ from both solvers (including BAND$(10,\cdot)$ and
BDRY$(10)$). Then $m=11,\dots,15$, each $t=1,\dots,m-4$ in order, then the boundary; every step uses only earlier
steps. All band cases are proved; at the boundary the best compatible pair is always one edge short:

| m (k) | BDRY: best $e(S)+e(U)+\lvert T\rvert$ / needed | run time |
|---|---|---|
| 11 (9) | 55 / 56 | 34 s |
| 12 (10) | 66 / 67 | 18 s |
| 13 (11) | 78 / 79 | 137 s |
| 14 (12) | 91 / 92 | 26 s |
| 15 (13) | 105 / 106 | 365 s |

Run times are for the driver; for $m=14,15$ the second generation of the 13- and 14-vertex lists was a separate
run (about 40 minutes for each 14-vertex list), all 28 lists matching.

The maximum is always attained by the extremal configuration ($S=K_{m-1}$, $U=C_{m-2}$, one attachment). For
$k=9$ the two-blob step was implemented twice (`uniform2/blob.c`, `uniform3/blob3.c`) with identical tables and
maxima; $k=9$ at $n\le 17$ is also covered by both exact solvers.

### 4.3 Upper bounds on f (explicit graphs)

In the complement: $K_{m-1}$ with $t+1$ pendant vertices has $\Phi(m,t)$ edges and is $F_m$-free (an $m$-set
contains a pendant vertex). $K_{m-1}\sqcup C_{m-2}$ plus one bridge has $\binom{m-1}2+m-1$ edges and is
$F_m$-free: an $m$-set meeting the cycle in a proper part contains an end of a path of the cycle with $\le 1$
neighbour (a path has two ends, only one can be the bridge vertex); an $m$-set containing the whole cycle has
exactly two clique vertices, and the one without the bridge has degree 1. Every lower-bound graph used (105 from
solver 1's chains, 2 for $k=9$, 42 for $k=10..13$) is checked by two independent brute-force verifiers
(`exact/verify.py`, `check2/verify2.py`) over all $\binom nm$ subsets, in both the complement form and the
original max-degree form.

## 5. What is and is not verified

- **Computer-assisted, not formal.** Nothing here is checked in Lean or another proof assistant. The trust base
  is the C compiler, the programs, and the hand proofs of Lemmas 1–7 and R1–R4 above.
- **Independent reimplementation.** Every value for $k\le 8$, and for $k=9$ with $n\le 17$, comes from two
  exact solvers written independently (one exception: $k=3$, $n=21..23$, solver 1 only, matching OEIS A400627). Every graph list of the
  two-blob step is generated twice. The pairing step for $m\ge 12$ has one implementation (`blob3`), whose tables
  were compared with a definition-level Python implementation on 117 tables at the real sizes and 3 650 small ones
  (no mismatch).
- **Independent review, by an AI.** A separate AI session that did not write the proofs re-derived every lemma,
  wrote its own tests (`review3/`: Lemma 7 and R1–R3 on 1 825 random graphs with a forced split, 0 violations;
  a local search that reproduced exactly each of the 63 $\mathrm{ex}^{\ast}$ values the driver can query and never
  beat one; an end-to-end check at $m=10,11$ that the pruned pipeline still reaches the unpruned maximum), and
  found no error. It found one reproducibility hazard: an empty input list made the driver print PROVED. The
  driver now stops with an error on a missing, empty or incomplete list (`uniform3/logs/guard_negative_tests.txt`);
  the logged runs were not affected (every list read has the expected size) and the $m=11$ run reproduces
  line for line. **No human expert has checked any of this.**
- **Not done.** No rerun at $m=14,15$ with R3 switched off (the logic was tested end-to-end at $m=10,11$ only).
  When this document was written there was no uniform proof. One for all $k\ge 2$ is now in
  [PROOF_ALL_K.md](PROOF_ALL_K.md); it uses the values here for $k\le 7$ as its base cases.

## 6. Prior work and credits

- **The problem:** Erdős; listed in Faudree, Rousseau and Schelp, *Problems in graph theory from
  Memphis*, in The Mathematics of Paul Erdős II (1997), 7–26.
- **Classical results.** Erdős, Reid, Schelp and Staton, Discrete Math. 158 (1996) 283–286: the
  baseline construction, conjectured exact, proved for $n-k=O(\sqrt k)$. Pikhurko and Thomason, Discrete
  Math. 248 (2002) 125–141: the formula holds for $n\le k+2+\frac{3k-2}8$, fails for $n\ge 2k+3$; asymptotics.
- **Complement form:** Tang and Ma (forum comment by Quanyu Tang on erdosproblems.com, 2026-01-07;
  github.com/QuanyuTang/erdos-614-turan-reduction). They also treat $k\le 3$ as Turán problems.
- **The band $n\le 2k$ for all $k\ge 2$:** claimed with a paper proof by Caleshu (github.com/Caleshu/math-conjectures,
  `ResearchNotes/Erdos614`, 2026-11-29; unreviewed). Caleshu also has a Lean proof for $k+2\le n\le\frac{3k+2}2$
  (`Conjectures/Erdos614`; we did not compile it) and shows the formula fails at every $n\ge 2k+1$. Our band values
  for $k\le 13$ agree with this claim; what we add is an independent machine check.
- **$f(2k+1,k)=\frac{3k^2-k}2-1$ for large $k$** (unrefereed preprints, all consistent with our values):
  Caleshu for $k\ge 660$ (with saving 1 up to $\lceil5k/2\rceil-1$ and 2 at $\lceil5k/2\rceil$); Koch, Zenodo
  [24507081](https://zenodo.org/records/24507081) for $k\ge 1022$ (also [24694560](https://zenodo.org/records/24694560),
  $k\ge 10^5$, $n\le 3k-1$, and [25126144](https://zenodo.org/records/25126144), an exact algorithm for
  $k+2\ge 65536$); Yi Yu, Zenodo [24732919](https://zenodo.org/records/24732919), band and $2k+1$ for
  $k\ge 296099$; Henriksson, Zenodo [24988474](https://zenodo.org/records/24988474) (2026-12-08, v1, which the
  author marks as an AI-generated draft needing independent verification), an exact six-threshold formula for
  $k\ge 2^{16}$ and $k+2\le n< \lceil 21k/5\rceil-5$, giving $\frac{3k^2-k}2-1$ at $n=2k+1$. None of these has values
  for small $k$.
- **Small $k$ tables.** $k=2$: $\mathrm{ex}(n,C_4)$, OEIS A006855 and A400809. $k=3$: OEIS A400627/A400628
  (Manyama, 2026-12-06; $n\le 31$). $k=4,5,6$: Shmalo, Zenodo [25072443](https://zenodo.org/records/25072443)
  ($n\le 18$, $14$, $13$ respectively; one program). Our solvers reproduce all of these on their ranges.
- **Novelty search** (2026-12-17): erdosproblems.com page and forum, OEIS (about 30 queries, including all new
  rows and sub-rows), arXiv, Zenodo, GitHub code/repo/issue search, works citing ERSS and PT, Left to Solve,
  aiXiv. Nothing public gives the bold values or the lower bound at $n=2k+1$ for $7\le k\le 13$. OEIS
  near-matches are coincidences: A115067 is the formula $(3n^2-n-2)/2$ with no graph meaning; A400630 agrees
  with $f(11..20,6)$ but not with $f(8..10,6)$; A024390 agrees with $f(8..17,4)$ but not at $n=18, 20$.

## 7. Reproducing

See `README.md` for commands, expected output and run times. In short: `exact/chain.py` and
`check2/chain2.py` recompute any row of the table from scratch in seconds to minutes; `uniform3/run_m.py`
recomputes the two-blob steps $m=11,\dots,15$ in order.
