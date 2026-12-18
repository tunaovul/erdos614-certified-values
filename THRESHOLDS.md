# Erdős Problem #614: the first seven thresholds of $f(n,k)$

## Summary

[Erdős Problem #614](https://www.erdosproblems.com/614) (Faudree, Rousseau and Schelp, *Problems in graph theory
from Memphis*, 1997):

> Let $f(n,k)$ be minimal such that there is a graph with $n$ vertices and $f(n,k)$ edges where every set of $k+2$
> vertices induces a subgraph with maximum degree at least $k$. Determine $f(n,k)$.

Erdős, Reid, Schelp and Staton gave graphs with $F(n,k)=\frac{(n-k-1)(n+k-2)}{2}$ edges and conjectured that
$f=F$. Write $q=n-k-1$ and call $F-f$ the *saving*. For fixed $k$ the saving is a nondecreasing step function of
$q$ that starts at $0$, so it is described by the places $Q_1(k)\le Q_2(k)\le\dots$ where it first reaches
$1,2,\dots$. This note collects what is now known about the first seven steps. Write

$$H_j(k)=\lceil \sigma_j k\rceil-(j-1)+\varepsilon_j(k),\qquad
\sigma_1,\dots,\sigma_7=1,\ \tfrac32,\ 2,\ \tfrac94,\ \tfrac83,\ 3,\ \tfrac{10}3,$$

with congruence corrections $\varepsilon_j=0$ except $\varepsilon_4=[k\equiv 3 \pmod 4]$,
$\varepsilon_5=[k\bmod 6\in\lbrace 1,3\rbrace]$ and $\varepsilon_7=[k\text{ odd}]$. Then, relative to the inputs
listed in Section 1:

- $Q_j(k)=H_j(k)$ for $j=1$ and every $k\ge 2$; for $j=2$ and every $k\ge 4$; for $j=3$ and every $k\ge 6$; for
  $j=4$ and every $k\ge 7$; for $j=5$ and every $k\ge 21$; for $j=6$ and every $k\ge 28$; and for $j=7$ when
  $k=28$ and every $k\ge 30$.
- In each of those ranges the saving is exactly $j-1$ on $H_{j-1}\le q < H_j$ (with $H_0=0$) and exactly $j$ at
  $H_j$, with one exception where only "at least $j$ at $H_j$" is claimed: $j=7$ at $k=28$. (The same program
  also gives $Q_7=H_7$ at $k=24,26,29$ and the value at $k=28$, but only with extra input that nobody has
  refereed, so we list those separately; see Section 3.9.)
- For $k=7$ the fifth and sixth thresholds are $Q_5(7)=16=H_5(7)$ and $Q_6(7)=18\ne 16=H_6(7)$. This is a
  certified failure of the sixth formula, at the smallest $k$ where the construction behind it does not exist.
- The formulas also fail for small $k$ elsewhere: $H_2$ at $k=2$, $H_3$ at $k=2,4,5$, $H_4$ at every $k\le 6$,
  $H_5$ and $H_6$ at $k=6$.

The constant $\sigma_j$ is the least total length of a connected metric graph of cycle rank $j$ all of whose
cycles have length at least $1$. These constants are known: Kennard, Wiemeler and Wilking determined all of
$\sigma_1,\dots,\sigma_9$ (JEMS 2025, [arXiv:2212.08152](https://arxiv.org/abs/2212.08152), Theorem 2.1), among them
$\sigma_7=10/3$. We recomputed $\sigma_7$ before we found their paper, and the two agree. What this note adds at
the seventh step is the exact integer version, with its correction for odd $k$, and what it says about $f(n,k)$.

The first threshold is the lab's earlier theorem. The second to the sixth were proved by GPT-6.3 Astra (OpenAI),
starting from that theorem and from the lab's exact tables; the fourth was proved again independently in the lab,
the seventh was proved in the lab, and all of it was then checked by separate AI referee sessions. No human
expert has checked any of this and none of it is formalized in Lean. Section 5 compares the results with
Henriksson ($k\ge 2^{16}$), Koch ($k+2\ge 65\,536$) and Caleshu ($k\ge 660$), who claim overlapping statements
for large $k$ in unrefereed preprints.

## 1. Status

"REPORT2" and "REPORT3" are the full proof files `thresholds/REPORT2.md` and `thresholds/REPORT3.md` by GPT-6.3
Astra (Section 7). Percentages are the referees' own estimates that the argument is correct given its stated
inputs. All statements below are relative to three inputs: the band theorem (Theorem A), the exact tables through
20 vertices, and $X(20,9)=43$. All referees were AI sessions; their reports are in
[thresholds/referees/](thresholds/referees/README.md).

| Statement | Range of $k$ | By | How checked |
|---|---|---|---|
| exact values of $f(n,k)$ up to 18–23 vertices | $2\le k\le 8$ | lab | two independent exhaustive solvers; [WRITEUP.md](WRITEUP.md) §2 |
| exact values up to $n=2k+1$ | $9\le k\le 13$ | lab | computer induction, both graph lists built twice; [WRITEUP.md](WRITEUP.md) |
| **Theorem A**: $Q_1=k$, i.e. $f=F$ for $n\le 2k$ and $f(2k+1,k)=F-1$ | all $k\ge 2$ | lab | hand proof, computer base $k\le 7$; 2 referee sessions (about 90%); computer-certified for $k\le 13$; [PROOF_ALL_K.md](PROOF_ALL_K.md) |
| **Theorem B**: $Q_2=\lceil 3k/2\rceil-1$, saving exactly 1 before and 2 at it | $k\ge 4$ | Astra | hand proof + integer verifier; 2 referee sessions (85–90%, 95%); REPORT2 §3 |
| **Theorem C**: $Q_3=2k-2$; $5,4,7,9$ for $k=2,\dots,5$; saving exactly 3 | all $k\ge 2$ | Astra | hand proof + verifier, $k\le 6$ from the tables; 1 session (90%); REPORT2 §§4–6 |
| $X(20,9)=43$, i.e. $Q_3(7)=12$ | $k=7$ | Astra | core enumeration (REPORT2 §8); redone by 2 sessions, the second by direct exhaustive search with no structural lemma |
| **Theorem D**: two stability statements ($G_{\mathrm{weak}}$, $\Delta$) | $k\ge 4$, $k\ge 8$ | Astra (statements: lab) | 1 session each (90%, 87%); REPORT2 §§5–6 |
| **Theorem E**: $Q_4=H_4$, saving exactly 3 before and 4 at it | all $k\ge 7$ | Astra, and independently lab | REPORT3 §§4–7, two referee sessions, each covering half of the argument (94% overall); lab's own verifier in two parts, one referee session for each part (90%, 88%); the two proofs agree wherever both apply |
| $X(21,9)=44$, i.e. $Q_4(7)=14$ and $f(21,7)=166$ | $k=7$ | lab, and independently Astra | exhaustive search in a hereditary class; 1 session (97%), with an independent generator; REPORT3 §7.1 |
| **Theorem F**: $Q_5=H_5$, saving exactly 4 before and 5 at it | $k\ge 21$ | Astra | REPORT3 §§2–6; two referee sessions, each covering half of the argument (85% overall, 95% given REPORT3 §§1–4) |
| **Theorem G**: $Q_6=3k-5$, saving exactly 5 before and 6 at it | $k\ge 28$ | Astra | REPORT3 §§2–6; two referee sessions, each covering half of the argument (82% overall, 95% given §§1–4) |
| $X(22,9),\dots,X(25,9)=46,47,49,50$; $Q_5(7)=16$, $Q_6(7)=18$ | $k=7$ | lab | exhaustive search; 1 session (98–99%) which re-proved the whole column $X(9,9),\dots,X(25,9)$ with its own code |
| **Theorem H**: least order of a graph of girth $\ge g$ and cycle rank 7 is $H_7(g)$ (the real constant $10/3$ behind it is due to Kennard, Wiemeler and Wilking) | all $g\ge 7$ | lab | kernel enumeration + integer certificates; 1 session (96%), which replaced every floating-point bound by an exact one |
| **Theorem I**: $Q_7=H_7$, saving exactly 6 before it | $k=28$ and all $k\ge 30$ | lab | constructions + interval verifier + analytic tail; two referee sessions, each covering half of the argument (given REPORT2 and REPORT3: 95% for $k\ge 37$; about 75% for $k\le 36$, where a partly reviewed program does almost all the work) |
| saving exactly 7 at $H_7$ | all $k\ge 30$ | lab | same |
| $Q_7=H_7$; saving exactly 7 at $H_7$ | $k=24,26,29$; $k=26,28$ | lab | **conditional** on unrefereed certificates for the sixth threshold at $k=18,20,\dots,27$; see §3.9 |
| $Q_7\le H_7$ | $k=9,11,12,13$ and all $k\ge 15$ | lab | explicit subdivisions of the Heawood kernel; whole-graph core counts to $k=80$, brute force at $k=7,8,9,10$, progression test beyond |
| $Q_7\le H_7+1$, and no rank-7 attachment at $H_7$ | $k=7,8,10,14$ | lab | exhaustive kernel search, reproduced with a second formulation |
| **Theorem T**: a tight graph has at most $(3n-g)/2$ edges; parity corollaries | all $n$ | lab | hand proof; 1 session (98%, corollaries 97%), exhaustive for $n\le 11$ |
| $Q_4$, $Q_5$, $Q_6$, $Q_7$ for the remaining small $k$ | see §6 | | **open** |

"Checked by an AI referee session" means: a separate session that did not write the proof re-derived every step,
wrote its own tests, and reported no gap. Thirteen such sessions stand behind this note. That is a careful
consistency check, not peer review.

## 2. Definitions and notation

- $f(n,k)$ is as in the problem. Put $q=n-k-1$ and
  $F(n,k)=\frac{q(n+k-2)}{2}=qk+\binom{q}{2}$.
  $F$ is the number of edges of the complement of $K_{k+1}$ with $q$ pendant vertices, so $f\le F$.
- The **saving** is $\sigma(n,k)=F(n,k)-f(n,k)\ge 0$. For fixed $k$ it is nondecreasing in $q$ (see below). The
  symbols $\sigma_1,\sigma_2,\dots$, always with a numeric subscript, mean something else: the metric constants of
  Section 4.1, written this way because Koch uses that notation. No formula below mixes the two.
- The **thresholds** are $Q_j(k)=\min\lbrace q:\sigma(k+1+q,k)\ge j\rbrace$.
- $[P]$ is $1$ if $P$ holds and $0$ otherwise.

**Complement form** (Tang and Ma). Let $H$ be the complement of $G$, let $m=k+2$ and let $W$ be an $m$-set. Every
$v\in W$ has $\deg_{G[W]}v+\deg_{H[W]}v=k+1$, so $G[W]$ has maximum degree $\ge k$ if and only if $H[W]$ has
minimum degree $\le 1$.

- A **core** of $H$ is a non-empty vertex set inducing minimum degree $\ge 2$; its **order** is its size. The
  vertex set of a cycle is a core, every core contains a cycle, and a union of cores is a core.
- A core $S$ is **closed** if every vertex outside $S$ has at most one neighbour in $S$.
- $X(v,r)$ is the largest number of edges of a graph on $v$ vertices with no core of order $r$ (written
  $\mathrm{ex}^{\ast}(v,r)$ in [PROOF_ALL_K.md](PROOF_ALL_K.md) and [WRITEUP.md](WRITEUP.md)).
- The **cycle rank** of a graph is $e-v+c$, with $c$ the number of components. A **kernel** is a multigraph of
  minimum degree at least 3 with non-negative integer edge lengths; subdividing its edges according to those
  lengths gives a graph of the same rank, and every graph of rank $j$ reduces to a kernel of rank at most $j$
  without gaining vertices.

Then $f(n,k)=\binom{n}{2}-X(n,k+2)$, and since $\binom{n}{2}-F(n,k)=\binom{k+1}{2}+q$,

$$X(k+1+q,\,k+2)=\binom{k+1}{2}+q+\sigma(n,k).$$

So a saving of $j$ at $q$ means that the best complement has exactly $j$ more edges than $K_{k+1}$ with $q$
pendant vertices. Adding a pendant vertex to a graph keeps it free of cores of order $m$, which is why $\sigma$ is
nondecreasing in $q$. For a graph $H$ on $k+1+N$ vertices we also write $\sigma(H)=e(H)-\binom{k+1}{2}-N$.

REPORT2 writes $C(v)$ for $\binom v2$ and $N$ for $q$. REPORT3 proves its upper bounds in the form

$$X(m-1+N,\,m)=\binom{m-1}{2}+N+j-1+[N=H_j]\qquad (H_{j-1}\le N\le H_j),$$

which is the "saving exactly $j-1$ before, exactly $j$ at" row of the status table.

## 3. Results

### 3.1 Theorem A (band and boundary; lab)

For every $k\ge 2$: $f(n,k)=F(n,k)$ for $k+2\le n\le 2k$, and $f(2k+1,k)=F-1=\frac{3k^2-k}{2}-1$. So $Q_1(k)=k$,
with saving exactly 1 at $q=k$. In complement form, for every $r\ge 4$ and $r\le v\le 2r-3$,

$$X(v,r)=\binom{r-1}{2}+v-r+1+[v=2r-3].$$

The proof is in [PROOF_ALL_K.md](PROOF_ALL_K.md). This theorem and the exact table of [WRITEUP.md](WRITEUP.md) §2
(of which only values on at most 20 vertices are used) are the two inputs of everything below.

### 3.2 Theorem B (second threshold; GPT-6.3 Astra)

For every $k\ge 4$ the saving is 1 for $k\le q\le\lceil 3k/2\rceil-2$ and 2 at $q=\lceil 3k/2\rceil-1$. So
$Q_2(k)=\lceil 3k/2\rceil-1$.

For $k=2$ the tables give $Q_2=4$; for $k=3$ the saving jumps from 1 straight to 3 at $q=4$.

*Inputs.* Theorem A and 46 cells of the exact table, none with more than 18 vertices.

### 3.3 Theorem C (third threshold; GPT-6.3 Astra)

For every $k\ge 6$ the saving is 2 for $\lceil 3k/2\rceil-1\le q\le 2k-3$ and 3 at $q=2k-2$. So $Q_3(k)=2k-2$. For
$k=2,3,4,5$ the tables give $Q_3(k)=5,4,7,9$, and the saving there is exactly 3.

The one value this needs beyond the tables is $X(20,9)=43$ ($k=7$, $q=12$), proved separately in REPORT2 §8 by an
enumeration of cores on at most 8 vertices. One referee repeated that enumeration with independent code; a second
later obtained $X(20,9)\le 43$ by direct exhaustive search over all 9-core-free graphs, using no structural lemma
at all.

### 3.4 Theorem D (stability; GPT-6.3 Astra, statements from the lab)

(a) $G_{\mathrm{weak}}$, $k\ge 4$. If $H$ has minimum degree at least 2, has $k+1+N$ vertices with
$2\le N\le k-1$, and has no core of order $k+2$, then $e(H)\le\binom{k+1}{2}+N+1-\lceil k/2\rceil$.

(b) $\Delta$, $k\ge 8$. If $H$ has minimum degree at least 3, has $k+1+N$ vertices with
$k\le N\le\lceil 3k/2\rceil-1$, and has no core of order $k+2$, then
$e(H)\le\binom{k+1}{2}+N+2-\lceil k/2\rceil$.

Without a degree condition the maximum in these ranges is $\binom{k+1}{2}+N+\sigma$ with $\sigma\le 2$ (Theorems A
and B), so graphs of minimum degree 2, respectively 3, lose roughly $k/2$ edges. Both statements come from a
separate lab attempt that approached Theorem B by another route and was left with exactly (a) and (b); with them
that route closes as well for $k\ge 8$.

### 3.5 Theorem E (fourth threshold; GPT-6.3 Astra, and independently the lab)

Let $H_4(k)=\lceil 9k/4\rceil-3+[k\equiv 3 \pmod 4]$. For every $k\ge 7$ the saving is exactly 3 for
$2k-2\le q < H_4(k)$ and exactly 4 at $q=H_4(k)$. So $Q_4(k)=H_4(k)$.

This is the one threshold with two independent proofs of the upper bound. REPORT3 §§4–7 proves it for all $k\ge 7$
in one scheme (a core maximizing $e-v$, a screening verifier for $9\le m\le 499$ with 24 residual cases settled by
hand, and an analytic argument for $m\ge 500$). The lab proved it separately: a finite verifier for
$10\le m\le 499$ built on different lemmas, the case $k=7$ by exhaustive search, and REPORT2 §7.3 for $k\ge 498$.
The two disagree nowhere, and the one sparse configuration that neither screening removes ($m=11$, a core on 10
vertices with 15 edges and no core of order 4 or 5) is removed by a different argument in each.

For $k\le 6$ the formula is false: the tables give $Q_4(k)=6,6,8,10,12$ for $k=2,\dots,6$ while
$H_4(k)=2,5,6,9,11$.

### 3.6 Theorems F and G (fifth and sixth thresholds; GPT-6.3 Astra)

Let $H_5(k)=\lceil 8k/3\rceil-4+[k\bmod 6\in\lbrace 1,3\rbrace]$ and $H_6(k)=3k-5$.

(F) For every $k\ge 21$ the saving is exactly 4 for $H_4\le q < H_5$ and exactly 5 at $q=H_5$, so $Q_5=H_5$.

(G) For every $k\ge 28$ the saving is exactly 5 for $H_5\le q < H_6$ and exactly 6 at $q=H_6$, so $Q_6=H_6$.

The constructions reach further down than the upper bounds: saving at least 5 at $H_5$ for every $k\ge 7$, and
saving at least 6 at $H_6$ for $k=8,9,11,12,13$ and every $k\ge 15$. At $k=7,10,14$ the rank-6 family does not fit
at $H_6$ and only gives saving 6 at $q=18,27,38$. At $k=6$ the tables already contradict both formulas:
$Q_5(6)=14$ against $H_5(6)=12$, and $Q_6(6)\in[14,16]$ against $H_6(6)=13$.

### 3.7 The exception at $k=7$ (lab)

For $k=7$ the complement problem is $X(v,9)$, and the column is now known up to 25 vertices:

| $q$ | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|
| $n$ | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
| $X(n,9)$ | 43 | 44 | 46 | 47 | 49 | 50 | $\ge 52$ |
| saving | 3 | 3 | 4 | 4 | 5 | 5 | $\ge 6$ |

Hence $Q_4(7)=14=H_4(7)$, $Q_5(7)=16=H_5(7)$, and

$$Q_6(7)=18\ \ne\ 16=H_6(7).$$

The sixth formula therefore fails at $k=7$. The reason is visible: the $K_{k+1}$-plus-bridge construction at
$q=16$ would need a graph of girth at least 7 on 16 vertices with 21 edges, and the maximum is 20. (Henriksson
claims his formula only for $k\ge 2^{16}$, so this is not a counterexample to his theorem; it does show that the
formula does not extend.) Whether the saving at $q=18$ is exactly 6, that is whether $X(26,9)$ is 52 or 53,
is undecided: the search for that one cell was stopped unfinished. $Q_6(7)=18$ does not depend on it.

### 3.8 Theorem H: rank 7 and girth (lab)

**Theorem H.** For every $g\ge 7$, the least number of vertices of a graph of girth at least $g$ and cycle rank at
least 7 is $H_7(g)=\lceil 10g/3\rceil-6+[g\text{ odd}]$. If in addition every cycle through a designated vertex has
length at least $g+1$, the least order is $H_7(g)+1$.

*What was known.* The real version, $\sigma_7=10/3$, is a theorem of Kennard, Wiemeler and Wilking
([arXiv:2212.08152](https://arxiv.org/abs/2212.08152), Theorem 2.1, published in JEMS in 2025). They state it as: a
weighted graph of first Betti number 7 has a cycle carrying at most $3/10$ of the total weight, and this is optimal.
Their Lemma 2.7 also finds the two best shapes, with ratios $10/3$ and $27/8$, and shows that every other cubic graph
has ratio at least $7/2$. We did not know the paper when we did the computation. Our enumeration of the 2592
connected cubic multigraphs on 12 vertices gives the same picture: the best kernel is the Heawood graph with one
edge deleted and its two degree-2 vertices suppressed (12 vertices, 18 edges, total length 20 at $g=6$), the next
one has ratio $27/8$, and eighteen more are at $7/2$. So the enumeration is an independent check of their result,
not a new constant.

*What Theorem H adds* is the exact integer answer for every $g$: the $+1$ for odd $g$, the version with a designated
vertex, and graphs attaining both. We have not found this stated elsewhere, with one caveat. Abajo and Diánez
(Discrete Appl. Math., 2015) determine the largest size of a graph of given order and girth in a range that covers
the least orders for ranks up to 6, and their abstract also mentions an infinite family of extremal graphs with
$n+6$ edges, which is rank 7. We have only seen the abstract, so part of Theorem H may be there.

The lower bound for every $g$ comes from a packing of 20 cycles of the optimal kernel with every edge used at most
6 times, which gives $6W\ge 20g$ over the reals, plus an integer argument in each residue class modulo 6: the
16 thetas of the Heawood graph (three internally disjoint paths of length 3 between antipodal vertices) cover
every edge an even number of times, so their total length is even, which forces the extra $+1$ for odd $g$. The
author's integer runs used a floating-point solver; the referee replaced them by exact lattice certificates in every
residue class and reproduced the kernel enumeration with its own generator.

### 3.9 Theorem I (seventh threshold; lab)

Let $H_7(k)=\lceil 10k/3\rceil-6+[k\text{ odd}]$.

(a) *Attainment.* The saving is at least 7 at $q=H_7(k)$ for $k=9,11,12,13$ and every $k\ge 15$; it is at least 7
at $q=H_7(k)+1$ for $k=7,8,10,14$, where an exhaustive search shows that no rank-7 attachment fits at $H_7$. So
$Q_7\le H_7$ in the first range and $Q_7\le H_7+1$ in the second.

(b) *Exact value.* $Q_7(k)=H_7(k)$, with saving exactly 6 on $H_6\le q < H_7$, for $k=28$ and every $k\ge 30$.

(c) *Jump.* For every $k\ge 30$ the saving at $q=H_7$ is exactly 7.

(d) *Conditional cells.* If one also accepts $Q_6=H_6$ for $k=18$ and $20\le k\le 27$, then $Q_7=H_7$ for
$k=24,26,29$ too, and the saving at $H_7$ is exactly 7 for $k=26,28$. Those sixth-threshold values come from a lab
computation (`thresholds/q56/`) that no referee has checked, and we do not claim them in this note. We tested the
dependence directly: `thresholds/q7/ep2/s7_inputs.py` repeats the run with refereed inputs only, and exactly these
cells drop out. Even with the extra input, the jump value at $k=24$ and $k=29$ stays open.

For $k\ge 37$, (b) and (c) come from a screening verifier that resolves every cell for $39\le m\le 657$, and from an
analytic tail for $m\ge 658$. The referee reports that this conclusion survives an error of 8 in the main new
parameter and does not need the general rank bounds at all. The cells $k=28$ and $30\le k\le 36$ come from a second
program, the lab's own engine, which has only been partly reviewed. For $37\le k\le 48$ the two programs agree.

### 3.10 Theorem T (parity; lab)

Call $H$ **tight** if no core $B$ of $H$ has a vertex outside $B$ with two neighbours in $B$. Equivalently: for
every core $B$ and every $w\notin B$, the set $B\cup\lbrace w\rbrace$ is not a core.

**Theorem T.** If $H$ has $n$ vertices, contains a cycle, has girth $g$ and is tight, then
$e(H)\le\frac{3n-g}{2}$.

*Proof.* Let $S$ be a core of $H$ or $S=\varnothing$, put $W=V(H)\setminus S$, and let $\Gamma$ be the multigraph
obtained by contracting $S$ to a single vertex $z$ and deleting the edges inside $S$ (for $S=\varnothing$, $z$ is
an isolated vertex). So $e(\Gamma)=e(H)-e(S)$.

*Step 1 (parallel edges).* If $\Gamma$ has two parallel edges then, since $H$ is simple, they are both at $z$, so
some $w\in W$ has two neighbours in $S$ and $S\cup\lbrace w\rbrace$ is a core. Tightness excludes this whenever
$S$ is a core, and for $S=\varnothing$ there is nothing to exclude. So $\Gamma$ is simple at every stage below.

*Step 2 (one increment).* Suppose $\Gamma$ is simple and has a cycle; let $g'$ be its girth and choose a shortest
cycle $Z$, taking one through $z$ if some shortest cycle passes through $z$. Put $U=V(Z)\setminus\lbrace z\rbrace$.
Then $S\cup U$ is a core, $2\le|U|\le g'$, and at most $|U|+1$ edges of $H$ have an end in $U$ and both ends in
$S\cup U$. Indeed $Z$ has no chord in $\Gamma$. If $z\in V(Z)$, then $U$ induces a path $x_1\dots x_{\ell}$ in $H$
with $\ell=g'-1\ge 2$; only $x_1$ and $x_\ell$ have a neighbour in $S$, and each has exactly one because $\Gamma$ is
simple; that is $(\ell-1)+2=\ell+1$ edges, and in $S\cup U$ every vertex of $U$ has two neighbours. If no shortest
cycle of $\Gamma$ passes through $z$, then $U=V(Z)$ is an induced cycle of $H$ of length $\ell=g'\ge 3$, and at most
one of its vertices has a neighbour in $S$: two such vertices at distance $d\le\lfloor g'/2\rfloor$ along $Z$ would
give a cycle through $z$ of length $d+2\le\lfloor g'/2\rfloor+2\le g'$, that is a shortest cycle through $z$, against
the choice. So again at most $\ell+1$ edges.

*Step 3 (accounting).* Start with $S=\varnothing$ and apply Step 2 as long as $\Gamma$ has a cycle; by Step 1 and
tightness the sets stay cores and $\Gamma$ stays simple. The first increment is the vertex set of a shortest cycle
of $H$: $g$ vertices and $g$ edges. Every later increment adds $\ell_i\ge 2$ vertices and at most
$\ell_i+1\le\frac32\ell_i$ edges. When the process stops, $\Gamma$ is a forest on $|W|+1$ vertices, so
$e(\Gamma)\le|W|$. Writing $|S|=g+\sum_i\ell_i$,

$$e(H)=e(S)+e(\Gamma)\le g+\tfrac32\bigl(|S|-g\bigr)+|W|\le\tfrac32\bigl(|S|+|W|\bigr)-\tfrac g2=\frac{3n-g}{2}. \qquad\blacksquare$$

**Corollary T1.** (a) If all core orders of $H$ lie in one residue class modulo some $c\ge 2$, then $H$ is tight
(a core $B$ and a core $B\cup\lbrace w\rbrace$ have orders differing by 1), so
$e(H)\le\lfloor 3(n-1)/2\rfloor$; a graph with no cycle has at most $n-1$ edges, so the bound holds in that case
too. (b) If every core of $H$ has even order then its girth is at least 4, so $e(H)\le(3n-4)/2$; and for odd $n$
the set $S$ built above has even order, so $W\ne\varnothing$ and the forest term loses another half, giving
$e(H)\le(3n-5)/2$. (c) Contrapositive of Theorem T: every graph with more than $\lfloor 3(n-1)/2\rfloor$ edges has
two cores whose orders are consecutive integers.

Both bounds in (a) and (b) are attained for every $n$ up to 11, where a referee enumerated all tight graphs: the
windmill (triangles through one vertex) has only odd core orders and $\lfloor 3(n-1)/2\rfloor$ edges, and a
hub-pair graph has only even ones. Theorem T has no error term and no condition on $n$, which is what makes it the
natural first Lean target in this note. We have not found the statement in the literature, but its proof is a
standard ear-counting argument, so it may well be folklore; for large $n$ it also follows from Koch's exact
formula (Section 5).

## 4. How the thresholds are proved

### 4.1 Lower bounds: attachments and kernels

All the constructions have the same shape. Take $K_{k+1}$ and a graph $B$ of girth at least $k$ with no cycle of
length $k+2$, and either join $B$ to the clique by a single bridge, or identify one internal vertex $z$ of a
marked path of $B$ with a clique vertex, in which case every cycle of $B$ through that path must have length at
least $k+1$. A core meeting both sides needs at least three clique vertices and a cycle on the other side, so its
order is at least $k+3$; a core of rank at least 2 inside $B$ has at least $\lceil 3k/2\rceil-1 > k+2$ vertices
(this is where $k\ge 7$ is needed), and a core of rank 1 is a cycle. So the result has no core of order $k+2$, it adds $|B|$ vertices and
$|B|+\mathrm{rank}(B)$ edges, and the saving is the cycle rank of $B$.

Finding the best construction of this kind therefore means: find the least number of vertices of a graph of girth
at least $k$, cycle rank $j$, with no cycle of length $k+2$ (and, in the identification case, no short cycle through
the root). Suppressing degree-2 vertices turns this into a metric problem on kernels — connected cubic multigraphs
with $3j-3$ edges and non-negative integer lengths — and the real relaxation gives the constants $\sigma_j$. All of
these constants, with the same optimal graphs, are in Kennard, Wiemeler and Wilking (Theorem 2.1, for ranks up to 9);
least orders for given girth and rank up to 6 go back to Abajo and Diánez. The optimal kernels are:

| rank $j$ | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| $\sigma_j$ | $3/2$ | $2$ | $9/4$ | $8/3$ | $3$ | $10/3$ |
| kernel | theta | $K_4$ | $K_{3,3}$ | Wagner ($M_8$) | Petersen | Heawood minus an edge |

The congruence corrections come from integrality. For $K_{3,3}$ and $k\equiv 2\pmod 4$: the nine 4-cycles have
total length $4W$, and for any two rows the three 4-cycles through them have even total length, so the excess over
$3k$ in each such triple is even; a total excess of 2 cannot be split as $1+1$, so one 4-cycle has length exactly
$k+2$ and is itself a core. Hence no bridge construction exists at $H_4$ in that residue class, and the clique
must absorb one subdivision vertex. The rank-5 correction is the same argument on the four squares and eight
pentagons of the Wagner graph, and the rank-7 correction uses the 16 thetas of the Heawood graph (Section 3.8).

The explicit length prescriptions, one row per residue class with an increment that keeps all the cycle
inequalities, are in REPORT2 §7.1 (rank 4), REPORT3 §2 (ranks 5 and 6) and `thresholds/q7/PROOF.md` §2 (rank 7). They
were checked in three ways: a progression test over all cycles of the kernel, which covers every $k$ in a residue
class; explicit graphs with all cores counted ($k\le 150$ at rank 7, $k\le 80$ by the referee); and literal brute
force over all $\binom{n}{k+2}$ vertex subsets of the whole graph at the smallest cases ($5.6\cdot 10^9$ subsets at
$k=10$, rank 7).

### 4.2 Upper bounds: one core, then the rest

Every upper bound in this note follows the same plan. Suppose the claim fails at some $q$; take the earliest such
$q$ and a complement $H$ with exactly one edge too many. Minimum degree is at least 2 (at least 3 at a jump),
because deleting a vertex of degree at most 1 would contradict the previous value. Choose a core $S$ of order
below $m$ maximizing the excess $e(S)-|S|$, breaking ties by largest order. Then no core containing $S$ has order
in $[|S|+1,m]$, so $S$ is closed, the attached vertices form an independent set, and the contraction $H/S$ has
large girth. Bounding the edges of $H/S$ by girth and rank bounds, and the edges inside $S$ by the band theorem
and the earlier thresholds, contradicts the edge count.

Two things make this work far down into the small-$k$ range. First, the near-complete case: if $S$ has order
$m-1$ or $m-2$ and misses few edges, its contraction has girth at least $k$, so the rank-$(j+1)$ order bound
settles the jump, and the designated-vertex bound settles the plateau. Second, the finite ranges are done by
interval verifiers: for each $(m,N,d)$ the possible edge counts of $S$ are bisected and every rejection rule is
checked to hold for the whole interval, so a few hundred thousand interval tests cover about $5\cdot 10^9$
individual configurations per stage.

For the seventh threshold the near-complete case alone is not enough: the cutoff "at most $2t-7$ missing edges"
and the attachment bound meet only while $N\le 3m$, and $H_7 > 3m$. The gap is closed by a *shrink lemma*: a
closed core of order $t$ missing $p$ edges contains valid selections of every size down to about
$\sqrt{8p/3}$, so its contraction has girth at least $m-O(\sqrt m)$ whatever $p$ is. A graph on $H_7+2$ vertices
with girth $m-O(\sqrt m)$ cannot carry rank $3m$, which kills the remaining band. The lemma was brute-forced on
all graphs with up to 8 vertices where it says something, on about $2.7\cdot 10^9$ instances in total, with no failure.

Full proofs: [REPORT2](thresholds/REPORT2.md) §§3–7 (thresholds 2–4), [REPORT3](thresholds/REPORT3.md) §§2–7
(thresholds 4–6); the lab's independent fourth threshold in [q4/PROOF.md](thresholds/q4/PROOF.md),
[q4/ep2/PROOF.md](thresholds/q4/ep2/PROOF.md) and [x21_9/PROOF.md](thresholds/x21_9/PROOF.md); $k=7$ at
$q=14,\dots,17$ in [x22_25_9/PROOF.md](thresholds/x22_25_9/PROOF.md); the seventh threshold, Theorem H and the shrink
lemma in [q7/PROOF.md](thresholds/q7/PROOF.md) and [q7/ep2/PROOF.md](thresholds/q7/ep2/PROOF.md). The proof of
Theorem T is complete in Section 3.10.

### 4.3 Small $k$: exhaustive search

For $k=7$ the complement has 9-sets to avoid, and complete lists of graphs on 7 and 8 vertices are available, so
the thresholds can be settled by exhaustive search instead. A near-complete 8-core forces a girth-7 contraction,
which is enumerated; all other 7- and 8-cores are shown to be sparse; the resulting hereditary class ("no 9-core,
7-cores at most $c_7$ edges, 8-cores at most $c_8$") is then searched exhaustively by adding one minimum-degree
vertex at a time. This gives $X(21,9)=44$ and $X(22,9),\dots,X(25,9)=46,47,49,50$. The referee of the second run
re-proved the whole column $X(9,9),\dots,X(25,9)$ in 45 seconds with code written from the definitions, using
neither the lab's generator nor the table — and obtained $X(20,9)\le 43$ by direct search as well, so for $k=7$
the chain no longer depends on REPORT2 §8.

## 5. Comparison with the preprints

Three unrefereed 2026 preprints claim overlapping statements for large $k$. We have read all three but verified
none of their proofs.

**Henriksson**, *Prescribed order and minimum degree two in the complement of a graph*
([Zenodo 24988474](https://zenodo.org/records/24988474), v1, 8 December 2026; marked by its author as an
AI-generated draft needing independent verification). Theorem 1: for $k\ge 2^{16}$ and
$1\le q < \lceil 16k/5\rceil-6$,

$$f(n,k)=F(n,k)-\sum_{j=1}^{6}[q\ge H_j(k)],$$

with $H_1,\dots,H_6$ exactly as in this note. The range stops at $\lceil 16k/5\rceil-6$ because his rank-7 bound
is $W_7\ge 16k/5$; the true constant is $10k/3$, so the seventh threshold sits above his cutoff and
his formula is not contradicted by it. His §§13–14 give rank-4, rank-5 and rank-6 constructions from certificate
rows starting at $k=60,\dots,64$ with an increment per residue class, so his certificate covers the fourth,
fifth and sixth constructions for every $k\ge 60$, even though Theorem 1 is stated only for $k\ge 2^{16}$. His
Theorem 2 gives $F-f=O(n)$ once $k+2\ge 4(2\lceil\log_2 n\rceil+2)^2$, and his Theorem 3 an exact finite
optimization for $k^2\ge 10^4 n\log n$, with eventual periodicity of the correction along rational rays.

**Koch**, *Subgraphs of minimum degree two and Erdős problem 614*
([Zenodo 25134963](https://zenodo.org/records/25134963), version 4.0, 12 December 2026; aiXiv 2612.04275;
AI-assisted, with 76 auxiliary Lean checks and "independent review remains outstanding"). In his notation
$m=k+2$, $s=n-m+1$ and $\nu_m(j)$ is the first $n$ with excess at least $j$, so $\nu_m(j)=m-1+Q_j(k)$. The
relevant statements are:

- Corollary 12: for large $m$ and $2\le j\le m/4$,
  $m+(m-2)\sigma_j-j-1\le\nu_m(j)\le m+(m+1)\sigma_j+5j-7$, with $\sigma_j$ defined exactly as in Section 4.1;
  he lists $1+\sigma_j=2,\ 5/2,\ 3,\ 13/4,\ 11/3,\ 4$ for $j=1,\dots,6$, and states only
  $\sigma_7\ge 54/17$.
- Theorem 13: for $j\ge 1$ and $m\ge m_j=\max(65\,536,\,256(j+2))$,
  $\nu_m(j)\ge m+\lceil (m-2)\sigma_j\rceil-j$ — which is $Q_j\ge\lceil\sigma_j k\rceil-(j-1)$, our $H_j$ without
  the congruence correction — with equality whenever the denominator of an optimal rational metric for $\sigma_j$
  divides $m-2$ with quotient at least 3, and, for all residue classes, an explicit computable finite list giving $\nu_m(j)$
  exactly once $m\ge m_j$ and $m-2 > 72j(1+\lceil\log(4j+4)\rceil)$.
- Theorem 14: an exact algorithm for $f(n,k)$ when $m\ge 65\,536$ and $m\le n\le m^2/256$, polynomial in
  $\log n$ for bounded $n/m$.
- Theorem 4: for $m\ge C\log n$ and $n\ge m^2+C'm\log m$ and $n$ large,
  $M_m(n)=\lfloor(3n-3-\mathbf 1_{m\text{ odd}})/2\rfloor$ exactly, and $M_m(n)/n\to\max\lbrace 3/2,1+a^2/2\rbrace$
  when $m/\sqrt n\to a$.

So for $k+2\ge 65\,536$ Koch's work determines the jump positions in principle for every fixed $j$, and his
algorithm determines $f$ itself on $m\le n\le m^2/256$. His paper does not give any value below that cutoff, and for
the seventh constant it states only $\sigma_7\ge 54/17=3.176\ldots$. Put together with $\sigma_7=10/3$ from Kennard,
Wiemeler and Wilking, though, his Theorem 13 gives $Q_7\ge\lceil 10k/3\rceil-6$ for all $k+2\ge 65\,536$ and
$Q_7=10k/3-6$ when $6$ divides $k$. So for such large $k$ the main term of our seventh threshold follows from public
claims; what we add there is the explicit correction in the other residue classes.

**The graph constants.** Kennard, Wiemeler and Wilking, *Positive curvature, torus symmetry, and matroids*
(J. Eur. Math. Soc., online 20 May 2025, doi:10.4171/JEMS/1656; [arXiv:2212.08152](https://arxiv.org/abs/2212.08152), first version
December 2022), need optimal bounds on systoles of graphs for a problem in differential geometry. Their Theorem 2.1
gives $1/s(b)=1,\ 3/2,\ 2,\ 9/4,\ 8/3,\ 3,\ 10/3,\ 7/2,\ 4$ for first Betti number $b=1,\dots,9$, and these are
$\sigma_1,\dots,\sigma_9$. The paper is not about Problem #614, and neither Koch, nor Henriksson, nor our own earlier
drafts cite it. Abajo and Diánez (*Exact value of* $\mathrm{ex}(n;\lbrace C_3,\dots,C_s\rbrace)$ *for*
$n\le\lfloor 25(s-1)/8\rfloor$, Discrete Appl. Math., 2015, and earlier papers from 2007 and 2010) treat the integer
side for ranks up to 6; we have read only the abstracts.

**Caleshu** (GitHub `Caleshu/math-conjectures`, `ResearchNotes/Erdos614`, unrefereed, unchanged since
2026-11-29): the band $n\le 2k$ for all $k\ge 2$ on paper and $n\le(3k+2)/2$ in Lean, saving 1 on
$2k+1\le n < \lceil 5k/2\rceil$ and 2 at $\lceil 5k/2\rceil$ for $k\ge 660$, and the value on
$2k+1\le n\le\lfloor 9k/4\rfloor$ for $k\ge 65\,536$.

**Where our ranges go beyond the public claims.** Taking the three preprints and the public computer tables
(OEIS A400809/A400627 for $k=2,3$; Shmalo's tables, [Zenodo 25072443](https://zenodo.org/records/25072443), for
$k\le 6$; our own repository for $7\le k\le 13$) as the state of the art, the following appear to be new:

| statement | appears to be new for | public coverage before |
|---|---|---|
| $Q_2=\lceil 3k/2\rceil-1$ | $8\le k\le 659$ | tables $k\le 7$; Caleshu $k\ge 660$; Henriksson $k\ge 2^{16}$; Koch's near-diagonal paper $k\ge 10^5$ |
| $Q_3=2k-2$ | $7\le k\le 65\,533$ | tables $k\le 6$; Koch $k\ge 10^5$ and $k+2\ge 65\,536$; Henriksson $k\ge 2^{16}$ |
| construction with saving 4 at $H_4$ | $7\le k\le 59$ | Henriksson's certificate covers $k\ge 60$ |
| $Q_4=H_4$ exactly | $7\le k\le 65\,533$ | nothing below Henriksson's and Koch's cutoffs |
| $Q_5=H_5$ ($k\ge 21$), $Q_6=3k-5$ ($k\ge 28$) | $21\le k\le 65\,533$, $28\le k\le 65\,533$ | same |
| $Q_5(7)=16$, $Q_6(7)=18$, and $X(21,9),\dots,X(25,9)$ | $k=7$ | no public table reaches these cells |
| $Q_7=\lceil 10k/3\rceil-6+[k\text{ odd}]$ | $k=28$ and $30\le k\le 65\,533$; above that, the explicit formula when $6$ does not divide $k$ | nothing below the cutoffs; Henriksson's range stops below the seventh threshold; for larger $k$ see the remark after Koch's theorems |
| Theorem H (integer form for every $g$) | as far as we could find, see the caveat in §3.8 | the real constant is known (Kennard, Wiemeler, Wilking); Abajo and Diánez have an infinite family |
| Theorem T and its parity corollaries | all $n$, as far as we could find | for large $n$ it follows from Koch's Theorem 4 |

Every public small value we could find agrees with our formulas, and in every small-$k$ disagreement with the
large-$k$ formulas the true threshold comes later than the formula, never earlier. A separate matter, stated here
so that it is not mistaken for a new result: the lab also has an elementary, self-contained proof that
$X(n,m)=(1+o(1))\max\lbrace\binom{m-1}{2}+n,\ 3n/2\rbrace$ for $m\le n\le\exp(c\sqrt m)$, but Koch announced the
exact value in a longer range first, so that work is an independent proof of a known claim and is not part of this
note.

The literature searches behind the table covered the erdosproblems.com page, forum and proof claims, the
teorth/erdosproblems database, arXiv, Zenodo, aiXiv, OpenAlex, MathOverflow, OEIS, GitHub code, repository and issue
search, and Left to Solve, most recently on 2026-12-18. A short search for the seventh threshold on that day (the aiXiv
page of the problem, Zenodo records of the two weeks before, the forum thread, and a web search) found nobody stating a
seventh threshold of $f(n,k)$. The same search is what turned up the paper of Kennard, Wiemeler and Wilking, so
please take "appears to be new" for what it is: we looked and did not find it.

## 6. What is open

- **The fifth threshold for $8\le k\le 20$** and **the sixth for $8\le k\le 27$** (and $Q_6(6)\in[14,16]$). The
  constructions give $Q_5\le H_5$ for every $k\ge 7$ and $Q_6\le H_6$ for $k=8,9,11,12,13$ and $15\le k\le 27$,
  with $Q_6\le 18,27,38$ at $k=7,10,14$; the matching lower bounds are missing. At $k=7$ the fifth threshold is
  settled ($Q_5(7)=16$) and the sixth is the one certified failure of a formula.
- **The seventh threshold for $7\le k\le 27$ and $k=29$**: here $Q_7\le H_7$ is known for $k=9,11,12,13$ and
  $15\le k\le 29$, and $Q_7\le H_7+1$ for $k=7,8,10,14$. At $k=24,26,29$ equality is conditional (Section 3.9).
- **Jump values**: whether the saving at $H_7$ is exactly 7 for $k=24$ and $k=29$ is open, and for $k=26,28$ it is
  conditional in the same way.
- **One cell**: $X(26,9)\in\lbrace 52,53\rbrace$, i.e. whether the saving at $k=7$, $q=18$ is exactly 6.
- **Everything past the seventh threshold** for moderate $k$. Above $q\approx 4k$ the method of Section 4.2 no
  longer forces the clique-plus-sparse structure, and the regime eventually changes completely: for
  $n\gg k^2$ the extremal complements are clique-free with about $3n/2$ edges (Koch, Theorem 4).
- **Formal verification.** None of this is formalized in Lean. Theorem T is the obvious first target.

*In progress, not claimed here:* unrefereed computations cover parts of the fifth and sixth gaps above, and
later work may extend the small-$k$ ranges further. The only place where this note uses any of it is the
conditional row of the status table and part (d) of Section 3.9, and both say so.

## 7. How to reproduce

Run everything from the root of this repository. You need Python 3.9 or newer, bash and a C compiler (`cc`). Most
of it uses the standard library only; the scripts marked [np] also need `numpy`, `scipy` and `networkx` (we used
2.5, 1.18 and 3.7). No network. Keep assertions on: several scripts refuse to run under `-O`. Times are from one
Apple-silicon laptop with several jobs running side by side; the whole list takes about 40 minutes one after the
other, and no single command takes more than 8.

```sh
# Thresholds 2 to 4 (REPORT2)
python3 -B thresholds/verify2.py                    # 2 min, ends with "All integer checks passed."
python3 -B thresholds/audit2.py                     # 1 s, optional consistency tests, used in no proof

# Thresholds 4 to 6 (REPORT3)
python3 -B thresholds/kernels3.py                   # 1 s, ends with "Kernel checks passed."
python3 -B thresholds/verify3.py                    # 40 s, ends with "All bounds passed."

# Fourth threshold, the lab's independent proof
python3 -B thresholds/q4/q4.py 10 500 6 0 1         # 7 min, output as in q4/run_10_500.log
python3 -B thresholds/q4/q4.py 10 130 6 -1 1        # 5 s, negative control: must certify nothing
for m in 11 13 15 16 17 19 21 23; do python3 -B thresholds/q4/ep2/chain2.py $m 0 0; done    # 1 s each, "direct recursion: True"
python3 -B thresholds/q4/ep2/control.py             # 1 s, "wrong exclusions: 0"

# k = 7: X(21,9) = 44 and X(22,9), ..., X(25,9) = 46, 47, 49, 50
bash thresholds/x21_9/run.sh                        # 7 min, ends with "ALL CHECKS PASSED: X(21,9) <= 44"
bash thresholds/x22_25_9/run.sh                     # 3 min, ends with "ALL CHECKS PASSED"

# Seventh threshold: kernels, Theorem H, constructions. Run the first three in this order.
python3 -B thresholds/q7/step1.py                   # [np] 80 s, the 2592 kernels and their real ratios
python3 -B thresholds/q7/step3.py                   # [np] 2 s, the Heawood kernel, minima in each residue class
python3 -B thresholds/q7/step4.py B                 # [np] 30 s, one construction per residue class
python3 -B thresholds/q7/step5.py                   # [np] 3 s, explicit graphs to k = 150, test for all larger k
python3 -B thresholds/q7/step8.py                   # [np] 13 s, integer packing certificates
python3 -B thresholds/q7/step9.py                   # [np] 1 s, parity certificate
python3 -B thresholds/q7/step2a.py 70               # [np] 50 s, all kernels for girth 7 to 70, "mismatches: 0"
python3 -B thresholds/q7/step6.py                   # [np] 1 s, side conditions of the analytic tail
python3 -B thresholds/q7/step10.py                  # [np] 2 min, nothing fits at H_7 for k = 7, 8, 10, 14
cc -O2 -o thresholds/q7/brute thresholds/q7/brute.c
python3 -B thresholds/q7/step7.py 7 8               # [np] 45 s, brute force over all (k+2)-subsets at k = 7, 8

# Seventh threshold: upper bounds
python3 -B thresholds/q7/ep2/test_shrink.py         # 3.5 min, shrink lemma, brute force
python3 -B thresholds/q7/ep2/verify7b.py 30 657     # 30 s, unresolved only for m = 30..38
python3 -B thresholds/q7/ep2/s7_inputs.py 24 36     # 8 min, the small cells with refereed inputs only
python3 -B thresholds/q7/ep2/s7.py 24 36            # 2 min, the same with the conditional input of Section 3.9 (d)
python3 -B thresholds/q7/ep2/control7.py 28 40      # 1 min, control: "control failures: 0"

# Theorem T: graphs that attain the parity bounds
cc -O2 -o thresholds/regime2/regime thresholds/regime2/regime.c
./thresholds/regime2/regime sa 12 odd 500000 1 0.3 0     # all cores even: 16 = (3*12-4)/2 edges
./thresholds/regime2/regime sa 13 even 500000 1 0.3 0    # all cores odd: 18 = 3*(13-1)/2 edges
```

The two `run.sh` scripts rewrite the shipped logs; the new ones should differ only in timing numbers. Longer runs that
are not in the list: `bash thresholds/x21_9/run.sh full` (a second route to $X(21,9)\le 44$, about 5
more minutes) and `step7.py 9 10` (the brute force at $k=9,10$, up to $5.6\cdot 10^9$ subsets; logged in
`thresholds/q7/brute10.out` for $k=10$).

*What the machine checks and what it does not.* The verifiers cover the finite ranges, the kernel enumerations,
the exhaustive searches at $k=7$ and all the numerical comparisons. The analytic tails ($m\ge 200$ for Theorem B,
$m\ge 300$ for Theorem C, $m\ge 500$ for Theorems E–G, $m\ge 658$ for Theorem I) are hand arguments; the referees
re-derived them line by line and evaluated their constants in exact arithmetic over wide finite ranges.
`thresholds/referees/` holds the code the referee sessions wrote, which shares nothing with the verifiers: second
implementations of the finite screening, independent kernel and cycle enumerations, independent exhaustive
generators for the $k=7$ columns, brute-force tests of every lemma on small graphs, and "negative controls" that
feed the verifiers configurations which really exist and check that they are not rejected.

*Weak points we know of.*

- Everything rests on our own Theorem A and our own tables. Theorem A is a hand proof with computer base cases,
  refereed twice at about 90%. A mistake there would reach every line of this note.
- The referees are AI sessions, most of them from the same model family as the author of the lab's part. They can
  share blind spots. Their percentages are their own estimates, not peer review.
- The chain is long. The seventh threshold needs REPORT2, REPORT3, Theorem H and the shrink lemma, and the cells
  $k=28$ and $30\le k\le 36$ depend mostly on one program (`thresholds/q56/s56.py` with `thresholds/q4/`) that has been
  reviewed only in part.
- Some runs for the seventh threshold use a floating-point solver (HiGHS). Exact certificates replace it for
  Theorem H, but the statement that no rank-7 attachment fits at $H_7$ for $k=7,8,10,14$ still relies on the solver
  reporting infeasibility, in two different formulations.
- We have read the preprints of Section 5 but did not verify their proofs.

## 8. Credits, AI use and prior work

- **The problem:** Erdős; Faudree, Rousseau and Schelp, *Problems in graph theory from Memphis*, in The
  Mathematics of Paul Erdős II (1997), 7–26. **Baseline and conjecture:** Erdős, Reid, Schelp and Staton, Discrete
  Math. 158 (1996) 283–286. **Asymptotics near the diagonal, and failure of the conjecture for $n\ge 2k+3$:**
  Pikhurko and Thomason, Discrete Math. 248 (2002) 125–141. **Complement form:** Tang and Ma (forum comment on
  erdosproblems.com, 2026-01-07). **Earlier tables:** OEIS A006855/A400809 ($k=2$), A400627/A400628 ($k=3$),
  Shmalo ([Zenodo 25072443](https://zenodo.org/records/25072443), $k\le 6$).
- **Graph constants:** Kennard, Wiemeler and Wilking ([arXiv:2212.08152](https://arxiv.org/abs/2212.08152), JEMS 2025)
  for $\sigma_1,\dots,\sigma_9$; Abajo and Diánez for extremal graphs of given girth and small rank.
- **Lab (Claude, Anthropic):** the exact tables ([WRITEUP.md](WRITEUP.md)) and Theorem A
  ([PROOF_ALL_K.md](PROOF_ALL_K.md)); a first attempt at Theorem B (the theta construction and the dense-core
  case); the stability statements of Theorem D; the subdivided $K_4$ for the third threshold, written down by the
  referee of Astra's first report; the second, independent proof of the fourth threshold, including $X(21,9)=44$;
  the $k=7$ values $X(22,9),\dots,X(25,9)$ with $Q_5(7)$ and $Q_6(7)$; the integer form in Theorem H and the seventh
  threshold, including the shrink lemma; Theorem T; this note.
- **GPT-6.3 Astra (OpenAI):** the second, third, fourth, fifth and sixth thresholds (REPORT, REPORT2, REPORT3),
  the stability proofs, $X(20,9)=43$, and the integer verifiers. Astra worked from prompts and background files
  prepared in the lab, which included Henriksson's thresholds as a target, and did not consult outside sources.
- **Referees:** thirteen separate AI sessions that did not write the material they checked — one for Astra's
  first report, three for REPORT2, two for REPORT3 (each covering half of it), three for the lab's fourth threshold,
  one for the $k=7$ fifth and sixth thresholds, two for the seventh, and one for Theorem T. Their reports are in
  [thresholds/referees/](thresholds/referees/README.md).
- **AI use:** all of the mathematics and code in this note was produced and checked by AI systems (Claude and
  GPT-6.3 Astra) working under human direction. No human expert has checked it, it has not been peer reviewed,
  and none of it is formalized in Lean, so please read it as a claim. If you find a problem we would really like
  to hear about it.
