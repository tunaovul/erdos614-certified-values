# Erdős Problem #614: the first ten thresholds of $f(n,k)$

**Updated** on 22 December 2026 with the ninth threshold for $`k\ge 69`$ and the tenth for $`k\ge 70`$ (Sections
3.11 and 3.12), and with a claim about the saving at $`Q_8`$ for $`17\le k\le 23`$ (Section 3.11). Nothing about the
first eight positions has changed. Sections 3.11 to 3.13 of the previous version are now 3.13 to 3.15.

**Corrected** on 19 December 2026 after a further AI referee report on REPORT8. The table of values has not
changed. The corrected statements are the savings at $Q_8$ for small $k$, the cases $k=10$ and $k=14$ of the eighth
threshold, the wording of the fixed-rank theorem, and some sentences on the constructions, the upper-bound plan
and Koch's range.

## Summary

[Erdős Problem #614](https://www.erdosproblems.com/614) (Faudree, Rousseau and Schelp, *Problems in graph theory
from Memphis*, 1997):

> Let $f(n,k)$ be minimal such that there is a graph with $n$ vertices and $f(n,k)$ edges where every set of $k+2$
> vertices induces a subgraph with maximum degree at least $k$. Determine $f(n,k)$.

Erdős, Reid, Schelp and Staton gave graphs with $F(n,k)=\frac{(n-k-1)(n+k-2)}{2}$ edges and conjectured that
$f=F$. Write $q=n-k-1$ and call $F-f$ the *saving*. For fixed $k$ the saving is a nondecreasing step function of
$q$ that starts at $0$, so it is described by the places $Q_1(k)\le Q_2(k)\le\dots$ where it first reaches
$1,2,\dots$. This note collects what is now known about the first ten steps. Write

$$H_j(k)=\lceil \sigma_j k\rceil-(j-1)+\varepsilon_j(k),\qquad
\sigma_1,\dots,\sigma_8=1,\ \tfrac32,\ 2,\ \tfrac94,\ \tfrac83,\ 3,\ \tfrac{10}3,\ \tfrac72,$$

with congruence corrections $\varepsilon_j=0$ except $\varepsilon_4=[k\equiv 3 \pmod 4]$,
$\varepsilon_5=[k\bmod 6\in\lbrace 1,3\rbrace]$, $\varepsilon_7=[k\text{ odd}]$ and
$\varepsilon_8(k)=(0,2,1,1,1,2)_r$ for $k\equiv r\pmod 6$; the eighth one is written more naturally as
$H_8(k)=21a+(0,6,8,12,15,20)_r-7$ for $k=6a+r$. Then, relative to the inputs listed in Section 1:

- $Q_j(k)=H_j(k)$ for $j=1$ and every $k\ge 2$; for $j=2$ and every $k\ge 4$; for $j=3$ and every $k\ge 6$; for
  $j=4$ and every $k\ge 7$; and for $j=5$ and every $k\ge 7$.
- $Q_6(k)=3k-5$ for every $k\ge 8$ except $k=10$ and $k=14$, where $Q_6$ is $26$ and $38$, one more than the
  formula.
- $Q_7(k)=H_7(k)$ for every $k\ge 9$ except $k=10$ and $k=14$, where it is one more ($29$ and $42$); at $k=7$
  and $k=8$ it is one more as well ($20$ and $22$).
- $Q_8(k)=H_8(k)+[k\bmod 6\in\lbrace 2,4\rbrace]$ for $k=8$ and every $k\ge 15$. The remaining positions are
  $Q_8=19,21,26,32,34,35,41,45$ for $k=6,7,9,10,\dots,14$. They come from REPORT8, which
  one later AI referee session accepted after repairs (Section 3.10), as it did the general theorem of Section 3.14.
- $`Q_9(k)=4k-8`$ for every $`k\ge 69`$, with no congruence correction, and for every $`k\ge 70`$, writing
  $`k=10a+r`$ with $`0\le r<10`$,
  ```math
  Q_{10}(k)=\frac{42k+v_r}{10}-9=42a+(0,6,10,15,18,23,26,31,35,39)_r-9,\qquad v=(0,18,16,24,12,20,8,16,14,12).
  ```
  The saving at these two positions is exactly 9 and 10. Each comes from reports by one model family refereed by
  the other (Sections 3.11 and 3.12). Below $`k=69`$ the ninth and tenth positions are known only at $`k=2,3,4`$,
  from the tables.
- At $k=6$ all four of these formulas fail: $Q_5,\dots,Q_8=14,16,18,19$ against $H_5,\dots,H_8=12,13,14,14$. At
  $k=7$ the fifth formula holds ($Q_5=16=H_5$) and the others do not: $Q_6=18\ne 16$, $Q_7=20=H_7+1$,
  $Q_8=21=H_8+1$. Lower down the formulas fail at small $k$ too: $H_2$ at $k=2$, $H_3$ at $k=2,4,5$, $H_4$ at
  every $k\le 6$. Section 3 has the whole table of $Q_1,\dots,Q_8$ for $2\le k\le 14$.
- So $Q_1,\dots,Q_8$ are determined for every $k\ge 2$. Because the saving is nondecreasing in $q$, and $Q_j$ is
  by definition the first $q$ at which it reaches $j$, the saving itself follows for every $q < Q_8$: it is the
  number of $j\le 8$ with $Q_j\le q$. At $q=Q_8$ itself it is exactly $8$ for $k\ge 24$, and
  $9,9,9,8$ for $k=2,3,4,5$. A newer report claims exactly $`8`$ for $`17\le k\le 23`$ as well (one referee,
  Section 3.11). For $`6\le k\le 16`$ this is open (Section 6). For $`k\ge 70`$ the saving is now known for every
  $`q\le Q_{10}`$.
- In the exceptional cases that we analysed, the formula fails because at $q=H_j$ no integer realisation of the
  extremal metric graph gives a valid attachment, usually because of a cycle of length exactly $k+2$
  (Section 3.13). The tenth threshold has the same kind of correction (Section 3.12).

The constant $\sigma_j$ is the least total length of a connected metric graph of cycle rank $j$ all of whose
cycles have length at least $1$. These constants are known: Kennard, Wiemeler and Wilking determined all of
$\sigma_1,\dots,\sigma_9$ (JEMS 2025, [arXiv:2212.08152](https://arxiv.org/abs/2212.08152), Theorem 2.1), among them
$\sigma_7=10/3$ and $\sigma_8=7/2$. We recomputed $\sigma_7$ before we found their paper, and $\sigma_8$ and
$\sigma_9$ afterwards; all three agree with theirs. What this note adds at the seventh and eighth steps is the
exact integer version, with its congruence corrections, and what it says about $f(n,k)$. At the ninth and tenth
steps it adds the thresholds themselves for $`k\ge 69`$ and $`k\ge 70`$. Their paper stops at rank nine, and the
tenth constant, $`\sigma_{10}=21/5`$, is computed here (Section 3.12); we have not found it elsewhere.

The first threshold is the lab's earlier theorem. The second, third, fifth, sixth and eighth were proved by
GPT-6.3 Astra (OpenAI), starting from that theorem and from the lab's exact tables. The fourth has two
independent proofs, Astra's and the lab's. The seventh is the lab's for large $k$ and Astra's at small $k$; the
lab settled the fifth, sixth and seventh thresholds at every small $k$ a second time, with its own programs, and
the two sides agree in all 66 cells they have in common (Section 1). The ninth was derived twice, by the lab
(Claude Opus 5.5) for $`k\ge 738`$ and by Astra for $`k\ge 3200`$; Astra then brought it down to $`k\ge 69`$ and
found the tenth. All of it was then checked by separate AI referee sessions, and each of the three reports
behind the ninth and tenth by a model of the other family. No human expert has checked any of this and none of it
is formalized in Lean. Section 5 compares the results with Henriksson ($k\ge 2^{16}$), Koch ($k+2\ge 65536$) and Caleshu ($k\ge 660$), who
claim overlapping statements for large $k$ in unrefereed preprints.

## 1. Status

"REPORT2", "REPORT3", "REPORT5" and "REPORT8" are the full proof files `thresholds/REPORT2.md`,
`REPORT3.md`, `REPORT5.md` and `REPORT8.md` by GPT-6.3 Astra (Section 7). Percentages are the referees' own
estimates; where a referee gave two, the first is "correct given its stated inputs" and the second is its overall
estimate. All statements below up to the eighth threshold are relative to three inputs: the band theorem
(Theorem A), the exact tables through 20 vertices, and $X(20,9)=43$. All referees were AI sessions; their reports are in
[thresholds/referees/](thresholds/referees/README.md), and the two that read REPORT5 are called F and G there.
"NINTH_opus", "NINTH_astra" and "EXPLICIT" are the three reports behind the ninth and tenth thresholds, in
[thresholds/ninth_tenth/](thresholds/ninth_tenth/README.md) together with their four referee reports. Those
rows have different inputs, listed in Sections 3.11 and 3.12.

| Statement | Range of $k$ | By | How checked |
|---|---|---|---|
| exact values of $f(n,k)$ up to 18–23 vertices | $2\le k\le 8$ | lab | two independent exhaustive solvers; [WRITEUP.md](WRITEUP.md) §2 |
| exact values up to $n=2k+1$ | $9\le k\le 13$ | lab | computer induction, both graph lists built twice; [WRITEUP.md](WRITEUP.md) |
| **Theorem A**: $Q_1=k$, i.e. $f=F$ for $n\le 2k$ and $f(2k+1,k)=F-1$ | all $k\ge 2$ | lab | hand proof, computer base $k\le 7$; 2 referee sessions (about 90%); computer-certified for $k\le 13$; [PROOF_ALL_K.md](PROOF_ALL_K.md) |
| **Theorem B**: $Q_2=\lceil 3k/2\rceil-1$ | $k\ge 4$ | Astra | hand proof + integer verifier; 2 referee sessions (85–90%, 95%); REPORT2 §3 |
| **Theorem C**: $Q_3=2k-2$; $5,4,7,9$ for $k=2,\dots,5$ | all $k\ge 2$ | Astra | hand proof + verifier, $k\le 6$ from the tables; 1 session (90%); REPORT2 §§4–6 |
| $X(20,9)=43$, i.e. $Q_3(7)=12$ | $k=7$ | Astra | core enumeration (REPORT2 §8); redone by 2 sessions, the second by direct exhaustive search with no structural lemma |
| **Theorem D**: two stability statements ($G_{\mathrm{weak}}$, $\Delta$) | $k\ge 4$, $k\ge 8$ | Astra (statements: lab) | 1 session each (90%, 87%); REPORT2 §§5–6 |
| **Theorem E**: $Q_4=H_4$ | all $k\ge 7$ | Astra, and independently lab | REPORT3 §§4–7, two referee sessions, each covering half of the argument (94% overall); lab's own verifier in two parts, one referee session for each part (90%, 88%); the two proofs agree wherever both apply |
| $X(21,9)=44$, i.e. $Q_4(7)=14$ and $f(21,7)=166$ | $k=7$ | lab, and independently Astra | exhaustive search in a hereditary class; 1 session (97%), with an independent generator; REPORT3 §7.1 |
| **Theorem F**: $Q_5=H_5$ | $k\ge 21$ | Astra | REPORT3 §§2–6; two referee sessions, each covering half of the argument (85% overall, 95% given REPORT3 §§1–4) |
| $Q_5=H_5$ | $14\le k\le 20$ | lab | `thresholds/q56/`; 1 referee session (95%, 82%) which rebuilt the whole scheme in another language and got the same survivors in every cell |
| $Q_5=H_5$ | $8\le k\le 13$ | Astra, and independently lab | REPORT5 §§4–5.1; the lab's own two-stage computation; 1 referee session on the lab's side ($k=8$ by its own direct search, 99%; 94% for $9\le k\le 13$). REPORT5's own small $k$ stage-5 runs were not refereed separately |
| $Q_5(6)=14$, $Q_5(7)=16$ | $k=6,7$ | lab | exhaustive search; $k=7$: 1 session (98–99%) which re-proved the whole column; $k=6$: 1 session (99%) which redid both directions with its own generator |
| **Theorem G**: $Q_6=3k-5$ | $k\ge 28$ | Astra | REPORT3 §§2–6; two referee sessions, each covering half of the argument (82% overall, 95% given §§1–4) |
| $Q_6=3k-5$ | $k=18$, $20\le k\le 27$ | lab | `thresholds/q56/`; 1 referee session (95%, 82%), second implementation as above |
| $Q_6=3k-5$, and $Q_6=26,38$ at $k=10,14$ | $8\le k\le 27$ | Astra, and independently lab | REPORT5 §§4, 5.1, 7, 8 and REPORT3 §8.2; the lab's own computation. Referee G, with its own generator: 98% at $k=10$, 95% at $k=14$; referee of the lab's side: 99% at $k=8$, 94% for $9\le k\le 13$, 93% for $14\le k\le 23$ |
| $Q_6(6)=16$ | $k=6$ | Astra, and independently lab | REPORT5 §§7–8 and the lab's search; 2 referee sessions, each with its own direct search and no structural lemma (99.5%, 99%) |
| $Q_6(7)=18$, $X(22,9),\dots,X(25,9)=46,47,49,50$ | $k=7$ | lab | exhaustive search; 1 session (98–99%) which re-proved the whole column $X(9,9),\dots,X(25,9)$ with its own code |
| **Theorem H**: least order of a graph of girth $\ge g$ and cycle rank 7 is $H_7(g)$; and of rank 8 is $H_8(g)$ (the real constants $10/3$ and $7/2$ behind them are due to Kennard, Wiemeler and Wilking) | all $g\ge 7$; $g\ge 4$ for rank 8 | lab (rank 7), Astra (rank 8) | rank 7: kernel enumeration + integer certificates, 1 session (96%) which replaced every floating-point bound by an exact one, and referee F reproduced the enumeration; rank 8: REPORT5 §2.2, referee F (98%, 96%) |
| **Theorem I**: $Q_7=H_7$ | $k=28$ and all $k\ge 30$ | lab | constructions + interval verifier + analytic tail; two referee sessions, each covering half of the argument (given REPORT2 and REPORT3: 95% for $k\ge 37$; about 75% for $k\le 36$, where a partly reviewed program does almost all the work) |
| $Q_7=H_7$ | $k=24,26,29$ | lab | `thresholds/q7/ep2/` with `q56/`; 1 referee session (92%, 78%) with a second implementation; referee F reached the same conclusion for $24\le k\le 60$ with its own recursion |
| $Q_7=H_7+[k\in\lbrace 7,8,10,14\rbrace]$ | $7\le k\le 23$, $k=25,27$ | Astra, and independently lab | REPORT5 §§3, 4, 5.1, 7, 8; the lab's own computation. Referee G, with its own generator and in part its own exclusion: 99.5% at $k=7$, 99% at $k=8$, 98% for $9\le k\le 13$, 94% at $k=14$; referee of the lab's side: 99% at $k=7$, 95% at $k=8$, 94% for $9\le k\le 13$, 93% above |
| $Q_7(6)=18$ | $k=6$ | lab, and independently Astra | direct exhaustive search; 2 referee sessions reproduced it in both directions with their own generators (one of them at 99%, the other reporting it as an extra finding of its own search, without a figure); REPORT8 §4 obtains it separately |
| $X(26,9),X(27,9),X(28,9)=52,53,55$; $X(21,8),\dots,X(25,8)=40,41,43,44,46$ | $k=6,7$ | lab | direct exhaustive search, no structural lemma and no table; 1 session (99%) with identical level counts from its own generator |
| $H_8(g)=21a+(0,6,8,12,15,20)_r-7$ for $g=6a+r$ | all $g\ge 4$ | Astra | REPORT5 §2.2; referee F (98%, 96%), by hand plus its own integer programs |
| **The eighth threshold**: $Q_8=H_8+[k\bmod 6\in\lbrace 2,4\rbrace]$, and the saving is exactly 8 there | all $k\ge 24$ | Astra | REPORT5 §§2–5; referee F (94%, 83%), with its own interval verifier to $k=1400$, its own constructions and its own re-derivation of the uniform argument |
| the same formula, positions only | $k=8$ and $15\le k\le 23$ | Astra | REPORT5 §9; referee F (92%, 81%), with its own recursion and its own witnesses |
| $Q_8=19,21,26,32,34,35,41,45$ | $k=6,7,9,\dots,14$ | Astra | REPORT8 §2; 1 later session of GPT-6.3 Astra, the author's own model family (96% at $k=10$ after a repair), see §3.10 |
| **The fixed-rank theorem**: for each $j$, $H_j$ and $Q_j$ are $\sigma_j k$ plus an eventually periodic rational correction, and $Q_j-H_j$ is an eventually periodic integer, with explicit bounds | each fixed $j$, $k$ past an explicit cutoff | Astra | REPORT8 §3; the same later session |
| **Theorem T**: a tight graph has at most $(3n-g)/2$ edges; parity corollaries | all $n$ | lab | hand proof; 1 session (98%, corollaries 97%), exhaustive for $n\le 11$ |
| saving exactly 8 at $`Q_8`$ | $`17\le k\le 23`$ | Astra | NINTH_astra; 1 session, Claude Opus 5.5 (82%), after a one-line repair of the search program, which the referee reran with identical counts. The program is not in this repository |
| saving exactly 8 at $Q_8$ | $`6\le k\le 16`$ | | **open**; see §6 |
| **The ninth threshold**: $`Q_9=4k-8`$, and the saving is exactly 9 there | all $`k\ge 738`$ | lab (Claude Opus 5.5) | NINTH_opus §§2–3; 1 session, GPT-6.3 Astra (99%), with its own exact rerun of the numerical scans for $`740\le m\le 10^4`$; it corrected one count in a classification that the threshold does not use |
| the same | all $`k\ge 3200`$ | Astra | NINTH_astra; 1 session, Claude Opus 5.5 (93%), with its own kernel lists and circuit code, and a direct check of the construction for $`1875\le k\le 20000`$ |
| the same | all $`k\ge 69`$ | Astra | EXPLICIT §§N, U with NINTH_opus; 2 sessions, Claude Opus 5.5 (80%) and Claude Fable 5.2 (95% for $`k\ge 448`$, 85% for $`78\le k<448`$, 70% for $`69\le k\le 75`$). Both found the same wrong constant; it was repaired and every certificate rerun (§3.11) |
| $`\sigma_{10}=21/5`$, attained only on one cubic kernel $`Z`$ on 18 vertices | | Astra | EXPLICIT §O; both sessions above, each with its own LP over all 455 candidate kernels |
| **The tenth threshold**: $`Q_{10}=(42k+v_r)/10-9`$, and the saving is exactly 10 there | all $`k\ge 70`$ | Astra | EXPLICIT §§O, U; the same 2 sessions (80%; 93% for $`k\ge 448`$, 85% for $`83\le k<448`$, 65% for $`70\le k\le 75`$), each with its own integer program for the metric part; same repair |
| $`Q_9=9,9,13`$ and $`Q_{10}=10,10,15`$ | $`k=2,3,4`$ | lab | read off the exact tables |
| $`Q_9`$, $`Q_{10}`$ | $`5\le k\le 68`$, $`5\le k\le 69`$ | | **open**; see §6 |
| $`Q_j`$ for $`j\ge 11`$ | $`k\ge 4`$ | | **open**; see §6 (at $`k=2,3`$ the tables give more) |

"Checked by an AI referee session" means: a separate session that did not write the proof re-derived every step,
wrote its own tests, and reported no gap. Seventeen such sessions stand behind the first eight
thresholds, one more has since read REPORT8 and asked for the corrections made here, and four more read the reports
behind the ninth and tenth. That is a careful consistency check, not peer review.

**Two independent determinations at small $k$.** The fifth, sixth and seventh thresholds for small $k$ were
settled twice, once by Astra (REPORT5) and once in the lab, with different programs. A cell-by-cell comparison of
all 66 cells with $j=5,6,7$ and $k\le 23$ shows no disagreement, and the one cell REPORT5 leaves open, $Q_7(6)$,
is settled on the lab's side. This is not a blind check: the lab session had read two earlier drafts of REPORT5
and its main program before computing, so it knew the claimed values for $Q_5$, $Q_6$ and $Q_7(k\ge 12)$, and it
knew which cells were open. The six cells that were open there were computed with no value to compare against.
The programs are the lab's own, grown from the refereed `q56` and `q7` code, and three of their rules overlap in
idea with REPORT5 §4. For $k\le 5$ both sides read the same tables, so there the agreement means nothing.

### 1.1 One corrected inequality

Referee F found a wrong inequality in REPORT5 §4.3: the text claims that the $x$ vertices of degree two in a core
on $t$ vertices span at least $2x-x(t-x)$ edges, where the correct count is $x-\lfloor x(t-x)/2\rfloor$. Two
triangles sharing a vertex are a counterexample ($t=5$, $x=4$, two such edges against the claimed four).

Referee G then checked the programs and found that they use the wrong form too, at three places, which several
other scripts inherit. The direction of the error is the one that makes the conclusion easier — it makes
independence of the attachments easier to establish — so this had to be settled rather than waved away. It
changes nothing, for two reasons that the two sessions obtained separately. First, a proof: the rule is used only
when the test holds for every $x$ between $\lfloor (t-1)/2\rfloor$ and $t$, the two forms differ only at $x=t-1$
and $x=t$, and the common demand at $x=t-2$ already implies the correct demands at those two values. Second, a
rerun: with the term corrected, every program prints the same output line for line — all survivor lists, masks
and caps — in the cells that carry $Q_6(6)$, $Q_6(10)$, $Q_6(14)$ and $Q_7(7),\dots,Q_7(14)$. The lab's own
programs never had the count: they use the older independence test of REPORT3 §4.2, and a text search found the
expression in none of them. Astra's REPORT8 §1 gives the correction and reports that all five affected tests,
plus the baseline and control scripts, were rerun with no reported count changed.

## 2. Definitions and notation

- $f(n,k)$ is as in the problem. Put $q=n-k-1$ and
  $F(n,k)=\frac{q(n+k-2)}{2}=qk+\binom{q}{2}$.
  $F$ is the number of edges of the complement of $K_{k+1}$ with $q$ pendant vertices, so $f\le F$.
- The **saving** is $\sigma(n,k)=F(n,k)-f(n,k)\ge 0$. For fixed $k$ it is nondecreasing in $q$ (see below). The
  symbols $\sigma_1,\sigma_2,\dots$, always with a numeric subscript, mean something else: the metric constants of
  Section 4.1, written this way because Koch uses that notation. No formula below mixes the two.
- The **thresholds** are $Q_j(k)=\min\lbrace q:\sigma(k+1+q,k)\ge j\rbrace$. Since $\sigma$ is nondecreasing in
  $q$, the saving at $q$ is exactly the number of $j$ with $Q_j(k)\le q$. Knowing $Q_1,\dots,Q_J$ therefore
  determines the saving for every $q < Q_J$, and the saving at $Q_J$ is exactly $J$ if and only if
  $Q_{J+1} > Q_J$.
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

REPORT2 writes $C(v)$ for $\binom v2$ and $N$ for $q$. The reports prove their upper bounds in the form

$$X(m-1+N,\,m)\le\binom{m-1}{2}+N+j-1\qquad (N=Q_j-1),$$

together with the same statement with $j$ in place of $j-1$ at $N=Q_j$ (the "jump test", which says
$Q_{j+1} > Q_j$), and a construction at $N=Q_j$. By the previous paragraph these give the whole step function.

## 3. Results

Here is the whole answer at small $k$ for the first eight positions, and what is known of the ninth and tenth.
The values for $2\le k\le 5$ are read off the exact tables; the rest is the subject of the sections below. For
$k\ge 15$ all eight positions are given by the formulas of the Summary, with $Q_8=H_8+[k\bmod 6\in\lbrace 2,4\rbrace]$
and $Q_j=H_j$ for $j\le 7$.

| $k$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $Q_1$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| $Q_2$ | 4 | 4 | 5 | 7 | 8 | 10 | 11 | 13 | 14 | 16 | 17 | 19 | 20 |
| $Q_3$ | 5 | 4 | 7 | 9 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 |
| $Q_4$ | 6 | 6 | 8 | 10 | 12 | 14 | 15 | 18 | 20 | 23 | 24 | 27 | 29 |
| $Q_5$ | 7 | 7 | 9 | 11 | 14 | 16 | 18 | 21 | 23 | 26 | 28 | 32 | 34 |
| $Q_6$ | 7 | 8 | 11 | 12 | 16 | 18 | 19 | 22 | 26 | 28 | 31 | 34 | 38 |
| $Q_7$ | 8 | 8 | 12 | 13 | 18 | 20 | 22 | 25 | 29 | 32 | 34 | 39 | 42 |
| $Q_8$ | 9 | 9 | 13 | 13 | 19 | 21 | 23 | 26 | 32 | 34 | 35 | 41 | 45 |
| $`Q_9`$ | 9 | 9 | 13 | · | · | · | · | · | · | · | · | · | · |
| $`Q_{10}`$ | 10 | 10 | 15 | · | · | · | · | · | · | · | · | · | · |

Equal entries in a column mean that the saving goes up by two at once there: that happens at $Q_2(3)=Q_3(3)=4$,
at $Q_5(2)=Q_6(2)=7$, at $Q_6(3)=Q_7(3)=8$ and at $Q_7(5)=Q_8(5)=13$. It also happens at $Q_8$
for $k=2,3,4$. There the tables give $f(12,2)=45$, $f(13,3)=54$ and $f(18,4)=121$ against $F=54,63,130$, so the
saving at $q=Q_8$ is 9 and $Q_9=Q_8$. At $k=5$ it is 8, since $f(19,5)=135$ and $F=143$.
Everywhere else in the first eight rows consecutive positions differ, so the saving goes up in unit steps. For every
$k\ge 6$ the steps up to and including $Q_7$ all have size one.

In the last two rows a dot means that the position is not determined here. The three known columns come from the
tables as well: $`f(13,2)=54`$ and $`f(14,3)=63`$ against $`F=65,75`$ (saving 11 and 12 at $`q=10`$, so the saving
jumps by 2 and 3 there and $`Q_{11}=Q_{10}`$ at both), and
$`f(19,4)=138`$, $`f(20,4)=155`$ against $`F=147,165`$ (saving 9 and 10 at $`q=14,15`$). At $`k=5`$ the tables
stop at $`q=14`$, where the saving is still 8, so $`Q_9(5)\ge 15`$. From $`k=6`$ to $`k=68`$ the ninth position
is open. Inside this table, the construction of Section 3.11 gives $`Q_9\le 4k-8`$ at $`k=8`$ and $`k=12`$, so
$`Q_9(8)\in\lbrace 23,24\rbrace`$ and $`35\le Q_9(12)\le 40`$.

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

This was the first threshold with two independent proofs of the upper bound; the fifth to the seventh now have
two independent determinations as well, at least at small $k$ (Section 1). REPORT3 §§4–7 proves it for all $k\ge 7$
in one scheme (a core maximizing $e-v$, a screening verifier for $9\le m\le 499$ with 24 residual cases settled by
hand, and an analytic argument for $m\ge 500$). The lab proved it separately: a finite verifier for
$10\le m\le 499$ built on different lemmas, the case $k=7$ by exhaustive search, and REPORT2 §7.3 for $k\ge 498$.
The two disagree nowhere, and the one sparse configuration that neither screening removes ($m=11$, a core on 10
vertices with 15 edges and no core of order 4 or 5) is removed by a different argument in each.

For $k\le 6$ the formula is false: the tables give $Q_4(k)=6,6,8,10,12$ for $k=2,\dots,6$ while
$H_4(k)=2,5,6,9,11$.

### 3.6 The fifth and sixth thresholds (GPT-6.3 Astra, and independently the lab)

Let $H_5(k)=\lceil 8k/3\rceil-4+[k\bmod 6\in\lbrace 1,3\rbrace]$ and $H_6(k)=3k-5$.

**(F) $Q_5(k)=H_5(k)$ for every $k\ge 7$.** Theorem F of REPORT3 is the range $k\ge 21$. REPORT5 §§4–5.1 extends
it to every $k\ge 8$, and the lab settled $8\le k\le 20$ separately: $14\le k\le 20$ by the program in
`thresholds/q56/` and $8\le k\le 13$ by a second computation, with $k=8$ by direct search over all graphs. The
value $Q_5(7)=16$ is the exhaustive $k=7$ column of Section 3.7.

**(G) $Q_6(k)=3k-5$ for every $k\ge 8$ except $k=10$ and $k=14$, where $Q_6=26$ and $38$.** REPORT3's Theorem G
is the range $k\ge 28$ without exceptions, which is consistent: the two exceptions are below it. The lab's `q56`
program gives $k=18$ and $20\le k\le 27$; REPORT5 §§4, 5.1, 7 and 8 and the lab's second computation give
$8\le k\le 27$ including the two exceptions, and $Q_6(6)=16$. The value $Q_6(7)=18$ is again Section 3.7.

The constructions reach further down than the upper bounds: saving at least 5 at $H_5$ for every $k\ge 7$, and
saving at least 6 at $H_6$ for $k=8,9,11,12,13$ and every $k\ge 15$. At $k=7,10,14$ no rank-6 attachment fits at
$H_6$, and the first one appears at $q=18,26,38$. The $k=10$ construction at $q=26$ is Astra's (REPORT5 §3.1, an
explicit kernel with lengths, identified along one edge); the lab tested the whole 37-vertex graph against all
$1{,}852{,}482{,}996$ twelve-element subsets, and referee G rebuilt it independently. At $k=14$ the construction
at $q=38$ is the Petersen identification of REPORT3 §8.2. At $k=6$ both formulas fail by more:
$Q_5(6)=14$ against $H_5(6)=12$ and $Q_6(6)=16$ against $H_6(6)=13$.

### 3.7 The columns at $k=6$ and $k=7$ (lab)

For $k=7$ the complement problem is $X(v,9)$, and the column is now known up to 28 vertices:

| $q$ | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| $n$ | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 |
| $X(n,9)$ | 43 | 44 | 46 | 47 | 49 | 50 | 52 | 53 | 55 |
| saving | 3 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 7 |

Hence $Q_4(7)=14=H_4(7)$, $Q_5(7)=16=H_5(7)$, $Q_6(7)=18$ and $Q_7(7)=20$, while $H_6(7)=16$ and $H_7(7)=19$.
The last three cells, $X(26,9),X(27,9),X(28,9)=52,53,55$, are new here; the earlier version of this note had
$X(26,9)\in\lbrace 52,53\rbrace$ undecided, and it is 52, so the saving at $q=18$ is exactly 6.

For $k=6$ the problem is $X(v,8)$ and the column is now known up to 25 vertices, the first two cells from the
tables of [WRITEUP.md](WRITEUP.md) and the rest from the same exhaustive search:

| $q$ | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|
| $n$ | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
| $X(n,8)$ | 37 | 38 | 40 | 41 | 43 | 44 | 46 |
| saving | 4 | 4 | 5 | 5 | 6 | 6 | 7 |

Hence $Q_5(6)=14$, $Q_6(6)=16$ and $Q_7(6)=18$, and the saving at $q=18$ is exactly 7. $Q_8(6)=19$ needs one more
cell, $X(26,8)\ge 48$, which is an explicit graph from REPORT8 (Section 3.10).

The sixth formula therefore fails at $k=7$, and the reason is visible: the $K_{k+1}$-plus-bridge construction at
$q=16$ would need a graph of girth at least 7 on 16 vertices with 21 edges, and the maximum is 20. (Henriksson
claims his formula only for $k\ge 2^{16}$, so this is not a counterexample to his theorem; it does show that the
formula does not extend.) Section 3.13 explains the other failures the same way.

These two columns are the part of the note that needs no structural lemma at all: they come from a generator that
lists every graph of minimum degree at least 2 without a core of order $k+2$, and two referee sessions reproduced
the cells with their own generators, one of them with graph counts identical to the author's at every order and
excess (Section 4.3).

### 3.8 Rank 7, rank 8 and girth (Theorem H; lab and GPT-6.3 Astra)

**Theorem H.** For every $g\ge 7$, the least number of vertices of a graph of girth at least $g$ and cycle rank at
least 7 is $H_7(g)=\lceil 10g/3\rceil-6+[g\text{ odd}]$. If in addition every cycle through a designated vertex has
length at least $g+1$, the least order is $H_7(g)+1$.

**Rank 8 (REPORT5 §2.2).** For every $g\ge 4$, the least order at cycle rank at least 8 is

$$H_8(g)=21a+(0,6,8,12,15,20)_r-7\qquad (g=6a+r,\ 0\le r < 6),$$

which is $\lceil 7g/2\rceil-7+(0,2,1,1,1,2)_r$. At $g=3$ it is 6 instead. The multiple of $g$ is the Heawood
graph with all 21 lengths equal, so $g\equiv 0\pmod 6$ is the case with no correction. The proof deletes a
longest of the at most 21 positive paths, which leaves connected rank 7, so $W\ge\lceil 21T_7/20\rceil$; that
gives the formula except at $r=5$, where equality would force the Heawood graph with all lengths $a+1$ and a
deficit of two, and any two of its edges lie on a common hexagon, which breaks the girth. Referee F re-derived
this by hand, checked the Heawood case with its own integer programs for $g=4,\dots,30$, and verified that the
other 109 triangle-free kernels of rank 8 never go below the bound (98% given its inputs, 96% overall).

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

Two later sessions went over the same ground again. REPORT5 §2.1 recertifies the rank-7 bound with integer cycle
packings and a parity test over all parity classes, and does the same at ranks 8 and 9, obtaining
$\sigma_8=7/2$ and $\sigma_9=4$ — the values Kennard, Wiemeler and Wilking had already proved. Referee F
reproduced the kernel lists from scratch (2, 6, 22, 110, 792 connected cubic triangle-free classes on
$8,\dots,16$ vertices, the known counts) with rational primal and dual solutions for every one of them, and got
the least ratios $10/3$, $27/8$, $7/2$ at rank 7, $7/2$, $11/3$, $15/4$ at rank 8 and $4$ at rank 9. So the
constants now have two independent recomputations here on top of the published proof.

### 3.9 The seventh threshold (Theorem I; lab and GPT-6.3 Astra)

Let $H_7(k)=\lceil 10k/3\rceil-6+[k\text{ odd}]$. Then

$$Q_7(k)=H_7(k)+[k\in\lbrace 7,8,10,14\rbrace]\quad\text{for every } k\ge 7,\qquad Q_7(6)=18.$$

(a) *Attainment.* The saving is at least 7 at $q=H_7(k)$ for $k=9,11,12,13$ and every $k\ge 15$; at
$q=H_7(k)+1$ for $k=7,8,10,14$, where an exhaustive search shows that no rank-7 attachment fits at $H_7$ (that
search was done twice on the lab's side and once more by referee G with its own graph lists; REPORT5 §3.2 rules
out the same configurations at $k=8,10,14$ from cycle-packing certificates instead).

(b) *Exact value*, large $k$. Theorem I of the lab gives $Q_7=H_7$ for $k=28$ and every $k\ge 30$: a screening
verifier that resolves every cell for $39\le m\le 657$, an analytic tail for $m\ge 658$, and a second program,
the lab's own engine, for $k=28$ and $30\le k\le 36$. REPORT5 now covers the same range independently — every
$k$ from 14 to 39 in `verify5.py`, $40\le k\le 699$ in an interval verifier, and one uniform argument for
$k > 699$ (§5.2) — and referee F re-derived §5.2 line by line and ran its own interval verifier over
$36\le k\le 1400$ and its own small recursion over $24\le k\le 60$, finding nothing left.

(c) *Exact value* at $k=24,26,29$. These came from the lab's `q7/ep2` run with input from `q56/` that no referee
had seen when the earlier version of this note was written. A referee session has now read `q56/`, rebuilt it in
another language and confirmed those cells (92% given the inputs, 78% overall), and both REPORT5 §5.1 and
referee F's own recursion reach them too. They are no longer conditional.

(d) *Exact value* for $7\le k\le 23$ and $k=25,27$. REPORT5 §§3, 4, 7 and 8 and the lab's second computation both
give these, including the four exceptional cells. Referee G checked them one by one with its own generator,
reproving the last cell outright for $8\le k\le 13$ and $k=10$ at stage 6 (94–99.5%); the referee of the lab's
side reports 93–99%. $Q_7(6)=18$ is the direct $k=6$ column of Section 3.7.

(e) *Jump.* The saving at $q=Q_7$ is exactly 7 — equivalently $Q_8 > Q_7$ — for $k=6,7$ by the exhaustive
columns of Section 3.7; for $8\le k\le 12$ and $14\le k\le 29$ by the lab's computation, together with the
refereed cells at $k=26,28$ (one cell at $k=12$ was left out of the run and the referee closed it); and for every
$k\ge 24$ by REPORT5 §§5.1–5.2 with referee F's verifier above. The lab's run left $k=13$ open.
There it follows from $Q_8(13)=41$ (Section 3.10), so $X(53,15)=137$.

### 3.10 The eighth threshold (GPT-6.3 Astra)

With $H_8$ as in Section 3.8,

$$Q_8(k)=H_8(k)+[k\bmod 6\in\lbrace 2,4\rbrace]\qquad\text{for } k=8 \text{ and every } k\ge 15,$$

and the saving at $q=Q_8$ is exactly 8 for every $k\ge 24$. This is REPORT5: §§2–3 for the certificates and the
constructions, §§4–5 for the exclusions at $24\le k\le 699$ and for every $k > 699$, and §9 for $k=8$ and
$15\le k\le 23$. Referee F checked all of it (94% given its inputs and 83% overall for $k\ge 24$; 92% and 81%
for $k=8$ and $15\le k\le 23$), rebuilding the constructions, the interval verifier and the small recursion from
the text; it also reports, without this being claimed in the report, that the saving at $Q_8$ is exactly 8 for
$17\le k\le 23$ as well.

The new feature here is that the formula needs a correction in two residue classes and that this correction never
goes away: at $k\equiv 2$ and $k\equiv 4\pmod 6$ the position is above $H_8$ for **every** such $k\ge 8$. It is one
above, except at $k=10$, where it is three above, and at $k=14$, where it is two above.
Both referee F and the author list all optimum integer metrics of total $T_8$ at those residues — 21 of them at
$r=2$ and 42 at $r=4$ — and in every one of them exactly four of the 28 hexagons have length $k+2$, and those
four have no common vertex. One cycle of length $k+2$ can sometimes be absorbed by splitting a vertex on it, which is what the
identification constructions do when the other conditions of Section 4.1 hold. Four with no common vertex cannot, so
no graph of that total length can serve.
Referee F obtained the list without the author's parity shortcut, which makes this the best-checked single point
of the eighth step.

**The remaining positions.** A later report, REPORT8 §2, computes

$$Q_8=19,\ 21,\ 26,\ 32,\ 34,\ 35,\ 41,\ 45\qquad\text{for } k=6,\ 7,\ 9,\ 10,\ 11,\ 12,\ 13,\ 14,$$

by the same scheme, using the seventh-threshold values as input, with explicit witnesses checked circuit by
circuit and exhaustive exclusions for the rest. One later AI referee session, run with GPT-6.3 Astra
itself in a separate session, accepted the eight values relative to the same inputs. It is of the same model family
as the author, so it is a weaker check than the others. It had to rebuild some of the programs, because they were
not supplied. It found that the search at $k=10$ in REPORT8 §2 misses 6,720 integer solutions: there are 119,889
of girth at least ten, not 113,169. Two recounts agree, and none of the 119,889 can be repaired, so $Q_8(10)=32$ stands.
Taken with the refereed range, the eighth formula holds for every $k\ge 8$ except $k=10$, where $Q_8$ is two
above it, and $k=14$, where it is one above — the same two exceptions as at the sixth and seventh thresholds.

### 3.11 The ninth threshold (Claude Opus 5.5 and GPT-6.3 Astra)

For every $`k\ge 69`$,

```math
Q_9(k)=4k-8,
```

and the saving at $`q=4k-8`$ is exactly 9, so $`Q_{10}(k)>Q_9(k)`$. In the notation of the Summary this is
$`\lceil\sigma_9k\rceil-8`$ with $`\sigma_9=4`$, with no correction in any residue class. Three reports carry it.
They are in [thresholds/ninth_tenth/](thresholds/ninth_tenth/README.md), and each was refereed by a model of the
other family.

- **NINTH_opus** (the lab, Claude Opus 5.5) proves it for every $`k\ge 738`$. *Construction:* one cubic kernel of
  rank 9 on 16 vertices, eight integer metrics on it (one per residue class modulo 8), and an increment that
  passes from $`k`$ to $`k+8`$ without creating a cycle of length $`k+2`$. Subdividing gives a graph of order
  $`4k-8`$, rank 9 and girth $`k`$ with no cycle of length $`k+2`$, and a bridge to $`K_{k+1}`$ gives saving 9
  at $`q=4k-8`$ for every $`k\ge 40`$ and for $`k=8,12,16,18,20,21,22,24,26,28,30,32,33,34,36,37,38`$. *Lower
  bound:* the clique reduction of REPORT8 §3 (Section 3.14), redone with deletion thresholds that depend on the
  current order, a shrink step that goes down to about $`4\sqrt{mb}`$ vertices instead of $`m/2`$, and the girth
  bound fed straight into the rank bound. Its numerical conditions hold from $`m=740`$ on: exact integer checks up
  to $`m=10^4`$ and an analytic tail beyond. The same report classifies every optimal metric graph of rank 9:
  24 cubic kernels on 16 vertices, 23 of them resolutions of $`K_{4,4}`$ and one with a triangle. *Referee:*
  GPT-6.3 Astra, CORRECT, 99% for the threshold. It re-derived the reduction, reran the numerical conditions
  for every $`m`$ from 740 to $`10^4`$ with its own program, and proved the kernel census complete by its own
  reduction argument. It found one wrong count in the classification (17 kernels whose optimal face is the
  $`K_{4,4}`$ point alone, not 18) and a caching error in one face program, and it supplied the missing
  certificates for the face dimensions; none of this enters the threshold. It also notes that the small
  correction to REPORT8 §3 proposed in NINTH_opus is not needed: REPORT8's bound was right as stated.
- **NINTH_astra** (GPT-6.3 Astra) proves it independently for every $`k\ge 3200`$, with no external theorem:
  its own reduction (adapted from REPORT8 §3, with another cutoff), its own recomputation of
  $`\sigma_1,\dots,\sigma_9`$ from exact packing certificates on its own lists of cubic kernels, and a
  construction on the same kernel, which it describes as two theta graphs whose internal vertices are joined by a
  matching. One integral direction there changes every tight cycle by exactly one, so a single family of metrics
  covers every residue, odd $`k`$ included. *Referee:* Claude Opus 5.5, CORRECT, 93%, with its own circuit
  enumeration and kernel invariants, an exact recheck of the certificates, and a direct check of the
  construction for every $`1875\le k\le 20000`$. The two reports found the kernel separately; we checked
  afterwards that kernel 21 of NINTH_opus and graph 9 of NINTH_astra are isomorphic.

  NINTH_astra also proves that **the saving at $`Q_8`$ is exactly 8 for $`17\le k\le 23`$**, by finite
  exclusions at the upper bounds $`q=55,56,62,65,68,72,76`$ that the REPORT8 constructions give, without using
  the earlier threshold theorems. The referee rates this CORRECT WITH REPAIRS, 82%. One pruning test in the
  search program was stronger than its proof allows: it rejected when $`2b-2z-c>lP`$, and only
  $`2(b-z-c)>lP`$ is proved. With the test corrected, the referee's rerun gives the same counts at every stage
  and no survivors. That program is not in this repository. Referee F of REPORT5 had found the same values with
  an unreviewed program of its own (Section 6).
- **EXPLICIT** (GPT-6.3 Astra) brings the ninth threshold down to $`k\ge 69`$. It shows that up to
  $`n=5m-17`$, that is $`q=4k-8`$, a counterexample must be $`K_{k+1}`$ with an attachment: for
  $`71\le m\le 77`$ by the certificates of its Section U (`capfive.py`), for $`75\le m\le 850`$ by those of
  Section N (`short.py`), and from $`m=740`$ on by NINTH_opus. Koch's Lemma 16 then bounds such an attachment: a
  connected rooted graph that passes the rooted tests and has rank at least $`j`$ needs $`q+j\ge k\sigma_j+1`$.
  At rank 9 this is $`q\ge 4k-8`$, and rank 10 would need more because $`\sigma_{10}\ge 54/13`$. The
  construction is the one of NINTH_opus. *Referees:* Claude Opus 5.5, CORRECT WITH REPAIRS, 80%, and Claude
  Fable 5.2, CORRECT WITH REPAIRS, 95% for $`k\ge 448`$, 85% for $`78\le k<448`$ and 70% for $`69\le k\le 75`$.
  Both reran the certificate programs and got the same outputs.

*The repair.* Both referees of EXPLICIT found the same wrong constant in its Section N. A vertex set of minimum
degree 8 is split at random there, each vertex permanent with probability $`1/2`$, and every vertex then needs two
permanent neighbours among eight listed ones. The text charged that cost only to the non-permanent half and bounded
the expected permanent fraction by $`1/2+5/256`$; the right value is $`1/2+10/256=69/128`$. So a set of order
$`u`$ has at least $`\lceil 59u/128\rceil`$ independently removable vertices, not $`0.48u`$, and the largest order
compatible with fewer than $`T`$ removals is $`v=\lfloor 128(T-1)/59\rfloor`$ instead of
$`\lfloor (25T-1)/12\rfloor`$. The two agree for $`19\le T\le 30`$, the new value is smaller for $`T\le 18`$,
and every certificate has $`T\le 30`$. The repair proposed by the Opus referee was applied to the two program lines
that compute $`v`$, and every program that depends on them was rerun. All certificates still pass; 141 rows of
`short.out` change, all with $`m\le 202`$ and none with a smaller endpoint; the tenth-threshold search is
unchanged. The smallest margin is one vertex, at $`k=69`$ ($`m=71`$, $`n=338`$), as before. The Fable referee's
alternative, to keep the old programs and take probability $`43/100`$, would also have worked. The corrected
section, the list of changes and the reruns are in
[thresholds/ninth_tenth/repair/](thresholds/ninth_tenth/repair/SECTION_N_FIXED.md).

*Where it is weakest.* For $`69\le k\le 75`$ the certificates of Section U have margins of one to nine vertices
and use three extra devices (five reserved vertices in all, a sharper count of the edges leaving a core, trimmed
increments). The Fable referee checked each of them and found them sound, but an error of one vertex in that count
would remove $`k=69`$ and $`k=70`$. From $`m=85`$ on the slack is at least 15 vertices and grows, and for
$`k\ge 738`$ the formula does not need EXPLICIT at all.

*Inputs*, as the referees list them: $`\sigma_9\ge 4`$, which is Theorem 2.1 of Kennard, Wiemeler and Wilking at
Betti number 9 and was recomputed separately in NINTH_opus and in NINTH_astra; the method of REPORT8 §3,
re-derived; and, for EXPLICIT only, Koch's Lemma 16 and his expansion of a root into the clique (version 4,
unrefereed; the Opus referee checked both proofs in his source). Theorem A and the exact tables are not among
them. EXPLICIT also quotes some steps from an earlier unrefereed note, REGIME.md, which is not in this repository;
the Fable referee re-derived the ones the ninth and tenth thresholds use.

**Small $`k`$.** Below $`k=69`$ the ninth position is known only at $`k=2,3,4`$, where $`Q_9=Q_8`$ (Section 3). The
construction gives $`Q_9\le 4k-8`$ at the values of $`k`$ listed above, and $`Q_9>Q_8`$ holds for $`k\ge 24`$
(Section 3.10) and, by NINTH_astra, for $`17\le k\le 23`$. The method of NINTH_opus fails below $`m=740`$, where
its girth bound becomes too weak, and EXPLICIT claims nothing below $`k=69`$.

*The girth problem.* The least order of a graph of girth at least $`k`$ and cycle rank 9 is $`4k-8`$ for every
even $`k\ge 4`$, every $`k\ge 24`$ and $`k=21`$ (NINTH_opus, Theorem 2; its referee extended it to all even $`k`$
with a single kernel). That is the rank-9 counterpart of Theorem H. The cases $`k=23`$ and odd $`k\le 19`$ are open.

### 3.12 The tenth threshold (GPT-6.3 Astra)

For every $`k\ge 70`$, with $`k=10a+r`$ and $`0\le r<10`$,

```math
Q_{10}(k)=\frac{42k+v_r}{10}-9=42a+(0,6,10,15,18,23,26,31,35,39)_r-9,\qquad (v_0,\dots,v_9)=(0,18,16,24,12,20,8,16,14,12),
```

and the saving there is exactly 10. In the notation of the Summary,
$`Q_{10}=\lceil\sigma_{10}k\rceil-9+(0,1,1,2,1,2,0,1,1,1)_r`$ with $`\sigma_{10}=21/5`$. This is EXPLICIT §O,
extended from $`k\ge 76`$ to $`k\ge 70`$ by its Section U. The first values are $`Q_{10}=285,291,295,300,303`$ for
$`k=70,\dots,74`$, where $`Q_9=272,276,280,284,288`$.

*The constant.* $`\sigma_{10}=21/5`$. A kernel of rank 10 with a loop, a parallel pair, a triangle or a
quadrilateral costs at least $`\sigma_9+1/4=17/4`$, by deleting a longest edge of that short circuit. The others
are cubic graphs of girth at least 5 on 18 vertices. There are 455 of them, and exact packing certificates show that
exactly one costs less than $`17/4`$: a graph $`Z`$ of girth 6 with 771 simple circuits and cost $`21/5`$. Its
optimal metric is $`V/10`$, where every edge has $`V_e\in\lbrace 1,2\rbrace`$, and 36 circuits are tight under
it. Both referees reproduced the list (455 pairwise non-isomorphic graphs, the known number) and found the same
unique minimum $`21/5`$, and the next value $`17/4`$, with their own linear programs. The program that produced the
certificates, `survey.py`, is not in this repository; the edges of $`Z`$ and the vector $`V`$ are the first two
lines of `thresholds/ninth_tenth/programs/tenth.py`.

*The threshold.* A full-clique configuration with saving 10 contracts to a graph of rank 10 and girth at least
$`k`$ with at most $`q+9`$ edges, and for $`k>28`$ only $`Z`$ is cheap enough. With its lengths written as
$`aV+x`$, `tenth.py` lists every integer excess pattern on the 36 tight circuits that could beat the formula. Only
two survive, each one unit short of the formula: at $`r=2`$ (18 metrics) and at $`r=8`$ (3 metrics). Each of them
has tight cycles of length exactly $`k+2`$ that no placement of the root can repair, which is the mechanism behind
the correction of the eighth threshold in the classes 2 and 4 modulo 6 (Section 3.10). At the formula itself the
ten vectors printed by `tenth.py` give the construction: a bridge, except at $`r=8`$, where the root is a
subdivision vertex on one edge of $`Z`$. That the extremal graphs are $`K_{k+1}`$ with an attachment up to
$`q=Q_{10}`$ comes from the same certificates as for the ninth: Section U for $`72\le m\le 77`$, `short.out` for
$`78\le m\le 850`$, and EXPLICIT's Section F beyond.

*Referees.* Claude Opus 5.5, CORRECT WITH REPAIRS, 80%. It calls the metric part the most solid result in the
file, and its own mixed-integer program over all root placements (bridge, root inside an edge with equal or with
different labels, root at a vertex with every label pattern, up to the 12 symmetries of $`Z`$) gives exactly the
formula, and nothing earlier, for $`k=70,\dots,89`$ and ten larger values up to $`k=409`$. Claude Fable 5.2,
CORRECT WITH REPAIRS, 93% for $`k\ge 448`$, 85% for $`83\le k<448`$ and 65% for $`70\le k\le 75`$. Its own
integer program for the least total length on $`Z`$, for $`60\le k\le 120`$, finds the two one-unit improvements
at $`r=2,8`$ and no others; its brute force over every root placement and label partition at $`k=72,78,82,88`$
excludes them, with a positive control at $`k=74`$; and it checked the ten constructions for
$`70\le k\le 169`$. The repair of Section 3.11 applies here too, since the same certificates are used.

*Inputs.* Those of the ninth threshold, together with the longest-edge inequality of NINTH_astra, which bounds
$`\sigma_{11}`$ from below and, with Koch's Lemma 16, shows that the saving at $`Q_{10}`$ is exactly 10.

**Below $`k=70`$.** The tables give $`Q_{10}=10,10,15`$ at $`k=2,3,4`$ (Section 3); nothing else is known, and
$`k=69`$ is not claimed.

**What is not claimed.** EXPLICIT also describes the whole clique regime and the switch to the parity formula for
every $`k\ge 4625`$, and writes the later thresholds $`Q_{11},Q_{12},\dots`$ as a finite search over templates.
Both referees marked these parts GAP: much of the argument is compressed or quoted from REGIME.md, which they could
not see, and the expression for the later thresholds is their definition evaluated by brute force. The regime
description would not be new in any case (Koch, Theorems 11 and 4). Nothing from these parts is used or claimed
here; we note only that the switch to the parity formula described there matches Koch's Theorem 4.

### 3.13 Why the formulas fail where they do

For $j\le 8$ the exceptions that we analysed follow one pattern. The best construction known at a given rank $j$ is
$K_{k+1}$ with an attachment: a graph of girth at least $k$ and cycle rank $j$, joined by one bridge or by
identifying an internal vertex of a marked path with a clique vertex (Section 4.1). The attachment is a
subdivision of a kernel with integer edge lengths, so the question "is the formula right at $k$?" becomes "does
the extremal metric graph have an integer realisation of the optimal total length that can be attached?" For a
bridge this means that no cycle has length exactly $k+2$, because such a cycle is itself a forbidden core. For an
identification the root and the labels at it matter too, and one such cycle through the root can be allowed.

The lab listed, for each exceptional pair, **all** graphs of the required order, rank and girth and tried every
way of attaching them, and Astra proved the same exclusions from cycle-packing certificates. The outcome:

| $(j,k)$ | $H_j$ | what happens at $q=H_j$ | first $q$ that works |
|---|---|---|---|
| $(6,7)$ | 16 | no integer metric of that total exists at all (girth 7 on 16 vertices allows only 20 edges) | 18 |
| $(6,10)$ | 25 | every shortest metric has an unavoidable cycle of length $k+2$ | 26 |
| $(6,14)$ | 37 | the same | 38 |
| $(7,7)$ | 19 | the same | 20 |
| $(7,8)$ | 21 | the same | 22 |
| $(7,10)$ | 28 | the same | 29 |
| $(7,14)$ | 41 | the same | 42 |
| $(8,k)$, $k\equiv 2,4 \pmod 6$, $k\ge 8$, $k\ne 10,14$ | $H_8$ | four such cycles with no common vertex (Section 3.10) | $H_8+1$ |
| $(8,10)$ | 29 | the same at $q=29$, and REPORT8 excludes $30$ and $31$ | 32 |
| $(8,14)$ | 43 | the same at $q=43$, and REPORT8 excludes $44$ | 45 |

In this table $H_j$ is the value of the formula in the Summary, also where a graph of that order does not exist. The
eighth threshold is also one above the formula at $k=7$ ($Q_8=21$, $H_8=20$, REPORT8).

This is the obstruction already met at the fourth threshold, where $k\equiv 2\pmod 4$ forces one 4-cycle of
$K_{3,3}$ to have length exactly $k+2$ (Section 4.1). There it can be repaired by letting the clique absorb one
subdivision vertex. (The correction $\varepsilon_4$ is a different matter. It comes from integrality at
$k\equiv 3\pmod 4$.) At the places in the table the repair is impossible. At $k=6$ the obstruction is coarser still: a theta graph with three paths of length 3 is itself a
core of order $8=k+2$, which rules out most shapes, and all four of $Q_5,\dots,Q_8$ come out above the formulas.

So the lab's reading, which the computations support for $7\le k\le 14$ and $j=5,6,7$, is that for every $k\ge 7$
the true threshold is the least $q$ at which $K_{k+1}$ with a rank $j$ attachment avoids order $k+2$: no other
structure ever does better. That is a statement about these ranks and this range, not a theorem.

### 3.14 A general theorem for every fixed rank (GPT-6.3 Astra)

REPORT8 §3 proves, for each fixed $j$, that both the least order $H_j$ and the threshold $Q_j$ are a rational
slope in $k$ plus an eventually periodic correction, which is rational in general, and that $Q_j-H_j$ is an
eventually periodic integer. Put $A=j+2$, $D=3j+2$, $L=(D+9)^D$,
$K=\max\lbrace 2^{20}A^3,(D+6j+2)L^2\rbrace$ and $P=\operatorname{lcm}(1,\dots,L)$. There is a rational
$\sigma_j$ and there are effectively computable functions $a_j,c_j$ on the residues modulo $P$ such that for
every $k\ge K$

$$H_j(k)=k\sigma_j+1-j+a_j(k),\qquad Q_j(k)=H_j(k)+c_j(k),$$

with $a_j,c_j\ge 0$, $c_j$ an integer, $a_j+c_j\le 6j$, and both vanishing when $P$ divides $k$. The proof has
two halves. The first shows that past $2^{20}A^3$ a first occurrence of saving $j$ must consist of a full
$K_{k+1}$ with an attachment of rank exactly $j$, and identifies exactly which cycles matter: the expansion of a
rooted graph of girth at least $k$ avoids order $k+2$ if and only if no cycle of length $k+2$ avoids the root,
every cycle through the root has length at least $k+1$, root cycles of length $k+1$ have equal labels at their two incidences, and root cycles of length $k+2$ have
unequal ones. The second is a cone argument: once one alternative is chosen in each condition, the admissible metrics on each of the finitely
many templates form a pointed cone whose extreme rays have integral generators with coordinates bounded by $L$. The
coefficients on the zero-defect generators can be reduced and the removed part replaced by copies of one of them, which
brings every optimum back below $K$, so from $K$ on the correction is the
least of a finite list of constants indexed by arithmetic progressions.

The bounds are enormous and are meant only to be uniform; the theorem says that the shape of the answer is
eventually periodic and computable, not that the periods are small. The eighth threshold is an example where the
correction really does persist on whole residue classes. The later referee session of Section 3.10
accepted the theorem and its bounds. The
homogenization idea is credited there to Koch's version 4 (Section 5), whose claimed list of jump positions
already implies eventual periodicity for the threshold in his much larger range; what is new here is the
comparison with the integer girth minimum, the clique reduction proved from scratch in a fixed-rank range, and an
explicit point from which the periodicity is pure.

### 3.15 Theorem T (parity; lab)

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
(this is where $k\ge 7$ is needed), and a core of rank 1 is a cycle. So the result has no core of order $k+2$. With a bridge it adds $|B|$
vertices and $|B|+\mathrm{rank}(B)$ edges, and with an identification one fewer of each. In both cases the saving is
the cycle rank of $B$. For $k=6$ the graphs were checked directly.

Finding the best construction of this kind therefore means: find the least number of vertices of a graph of girth
at least $k$, cycle rank $j$, with no cycle of length $k+2$ (and, in the identification case, no short cycle through
the root). Suppressing degree-2 vertices turns this into a metric problem on kernels — connected cubic multigraphs
with $3j-3$ edges and non-negative integer lengths — and the real relaxation gives the constants $\sigma_j$. All of
these constants, with the same optimal graphs, are in Kennard, Wiemeler and Wilking (Theorem 2.1, for ranks up to 9);
least orders for given girth and rank up to 6 go back to Abajo and Diánez. The optimal kernels are:

| rank $j$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| $\sigma_j$ | $3/2$ | $2$ | $9/4$ | $8/3$ | $3$ | $10/3$ | $7/2$ |
| kernel | theta | $K_4$ | $K_{3,3}$ | Wagner ($M_8$) | Petersen | Heawood minus an edge | Heawood |

At rank 9 there are many optima, $`\sigma_9=4`$: the 23 cubic resolutions of $`K_{4,4}`$, with length 0 on the
matching that contracts to $`K_{4,4}`$ and $`1/4`$ elsewhere, and one cubic kernel with a triangle (NINTH_opus,
Theorem 4). One of the resolutions has an 11-dimensional optimal face whose integer points reach every residue of
$`k`$, and that is why the ninth formula has no congruence correction. At rank 10 the optimum
$`\sigma_{10}=21/5`$ is attained on a single cubic graph $`Z`$ on 18 vertices (EXPLICIT §O, Section 3.12).

The congruence corrections come from integrality. For $K_{3,3}$ and $k\equiv 2\pmod 4$: the nine 4-cycles have
total length $4W$, and for any two rows the three 4-cycles through them have even total length, so the excess over
$3k$ in each such triple is even; a total excess of 2 cannot be split as $1+1$, so one 4-cycle has length exactly
$k+2$ and is itself a core. Hence no bridge construction exists at $H_4$ in that residue class, and the clique
must absorb one subdivision vertex. The rank-5 correction is the same argument on the four squares and eight
pentagons of the Wagner graph, and the rank-7 correction uses the 16 thetas of the Heawood graph (Section 3.8).

The rank-8 correction is the same mechanism without a repair, and it is described in Section 3.10. The part of the
rank-10 correction at $`k\equiv 2,8\pmod{10}`$ is of the same kind (Section 3.12).

The explicit length prescriptions, one row per residue class with an increment that keeps all the cycle
inequalities, are in REPORT2 §7.1 (rank 4), REPORT3 §2 (ranks 5 and 6), `thresholds/q7/PROOF.md` §2 (rank 7) and
REPORT5 §3.1 with the arrays printed in REPORT8 §1 (ranks 7 and 8). They
were checked in three ways: a progression test over all cycles of the kernel, which covers every $k$ in a residue
class; explicit graphs with all cores counted ($k\le 150$ at rank 7, $k\le 80$ by the referee); and literal brute
force over all $\binom{n}{k+2}$ vertex subsets of the whole graph at the smallest cases ($5.6\cdot 10^9$ subsets at
$k=10$, rank 7, and $5.2\cdot 10^{10}$ in referee G's rerun of the small cells).

For the newer constructions REPORT5 §10.1 adds a check of a different kind: a verifier written in another
language reads 77 construction rows as plain data — type, rank, base $k$, period, the identification index and
one quadruple per path — and reconstructs every core from first principles, with 693,804 explicit subset tests
for the small rows and a divisibility argument along each progression for the rest. It uses none of the author's
cycle lists or search certificates. Referee F and referee G each rebuilt the rows a third time, as whole graphs,
and found the claimed order, saving and absence of a $(k+2)$-core in every one.

### 4.2 Upper bounds: one core, then the rest

Every upper bound in this note follows the same plan. Suppose the claim fails at some $q$; take the earliest such
$q$ and a complement $H$ with exactly one edge too many. Minimum degree is at least 2 (at least 3 at a jump),
because deleting a vertex of degree at most 1 would contradict the previous value. Choose a core $S$ of order
below $m$ maximizing the excess $e(S)-|S|$, breaking ties by largest order. Then no core containing $S$ has order
in $[|S|+1,m]$, so $S$ is closed. In the cases that are needed the attached vertices form an independent set and the contraction
$H/S$ has large girth. Closure gives this except when $S$ has order $m-1$, where the support tests of the reports
are needed as well. Bounding the edges of $H/S$ by girth and rank bounds, and the edges inside $S$ by the band theorem
and the earlier thresholds, contradicts the edge count.

Two things make this work far down into the small $k$ range. First, the near-complete case: if $S$ has order
$m-1$ or $m-2$ and misses few edges, its contraction has girth at least $k$, so the rank $(j+1)$ order bound
settles the jump, and the designated-vertex bound settles the plateau. Second, the finite ranges are done by
interval verifiers: for each $(m,N,d)$ the possible edge counts of $S$ are bisected and every rejection rule is
checked to hold for the whole interval, so a few hundred thousand interval tests cover about $5\cdot 10^9$
individual configurations per stage.

For the seventh threshold the near-complete case alone is not enough: the cutoff "at most $2t-7$ missing edges"
and the attachment bound meet only while $N\le 3m$, and $H_7 > 3m$ for large $m$. The gap is closed by a *shrink lemma*: a
closed core of order $t$ missing $p$ edges contains valid selections of every size down to about
$\sqrt{8p/3}$, so its contraction has girth at least $m-O(\sqrt m)$ as long as $p=O(m)$, which is the
range that is left. A graph on $H_7+2$ vertices
with girth $m-O(\sqrt m)$ cannot carry rank $3m$, which kills the remaining band. The lemma was brute-forced on
all graphs with up to 8 vertices where it says something, on about $2.7\cdot 10^9$ instances in total, with no failure.
REPORT5 §4.1 sharpens the count by one term and the two referees rechecked the sharpened version exhaustively on
all labelled graphs with 5, 6 and 7 vertices.

The seventh and eighth thresholds at small $k$ needed three more tools, all in REPORT5 §§7–8 and all re-run by
referee G. *Terminal-set recording:* when the case analysis cannot finish, it records for each surviving pair
(order $t$, edge count $s$) the exact set of core orders the dense piece would have to avoid, keeps only the
inclusion-minimal sets, and hands each one to a generator that looks for such a graph; where such
graphs exist, the conditions outside the core exclude them. *Hereditary search:* the class "no core of order $m$, every smaller core has excess at most $h$" is closed
under deleting vertices and edges, so it can be built up one minimum-degree vertex at a time. With the number
of edges that a counterexample would need it dies out at about 20 vertices, and that is what kills the sparse case. *Star deletion:* from the resulting cap at 20 vertices
one climbs to the target order by deleting a vertex together with its lowest-degree neighbours and bounding the
degree lists that could survive. The lab's second computation replaces the first of these by direct searches with
an ear-based generator and reaches the same verdicts.

Full proofs: [REPORT2](thresholds/REPORT2.md) §§3–7 (thresholds 2–4), [REPORT3](thresholds/REPORT3.md) §§2–7
(thresholds 4–6), [REPORT5](thresholds/REPORT5.md) §§2–9 (thresholds 5–8, small $k$ and large $k$) and
[REPORT8](thresholds/REPORT8.md) (the remaining eighth positions and the fixed-rank theorem);
the lab's independent fourth threshold in [q4/PROOF.md](thresholds/q4/PROOF.md),
[q4/ep2/PROOF.md](thresholds/q4/ep2/PROOF.md) and [x21_9/PROOF.md](thresholds/x21_9/PROOF.md); $k=7$ at
$q=14,\dots,17$ in [x22_25_9/PROOF.md](thresholds/x22_25_9/PROOF.md); the seventh threshold, Theorem H and the shrink
lemma in [q7/PROOF.md](thresholds/q7/PROOF.md) and [q7/ep2/PROOF.md](thresholds/q7/ep2/PROOF.md); the ninth and
tenth thresholds in [NINTH_opus](thresholds/ninth_tenth/NINTH_opus.md),
[NINTH_astra](thresholds/ninth_tenth/NINTH_astra.md) and [EXPLICIT](thresholds/ninth_tenth/EXPLICIT.md), with the
corrected Section N of the last in [repair/](thresholds/ninth_tenth/repair/SECTION_N_FIXED.md). The proof of
Theorem T is complete in Section 3.15.

### 4.3 Small $k$: exhaustive search

For $k=7$ the complement has 9-sets to avoid, and complete lists of graphs on 7 and 8 vertices are available, so
the thresholds can be settled by exhaustive search instead. A near-complete 8-core forces a girth-7 contraction,
which is enumerated; all other 7- and 8-cores are shown to be sparse; the resulting hereditary class ("no 9-core,
7-cores at most $c_7$ edges, 8-cores at most $c_8$") is then searched exhaustively by adding one minimum-degree
vertex at a time. This gives $X(21,9)=44$ and $X(22,9),\dots,X(25,9)=46,47,49,50$. The referee of the second run
re-proved the whole column $X(9,9),\dots,X(25,9)$ in 45 seconds with code written from the definitions, using
neither the lab's generator nor the table — and obtained $X(20,9)\le 43$ by direct search as well, so for $k=7$
the chain no longer depends on REPORT2 §8.

The columns of Section 3.7 go further by dropping the structure altogether. A graph of minimum degree at least 2
can be taken apart by peeling vertices of degree at most 1, then removing a largest cycle component, or an ear
(a path or a cycle with a tail whose removal lowers $e-v$ by exactly one), or a vertex of minimum degree at least
3. Reversing those steps lists every candidate up to isomorphism, with no pruning except a table of which
(order, excess, minimum degree) can still reach the target. This settles the cells
$(21,41),(22,42),(23,44),(24,45)$ at $m=8$, $(23,48),(25,51),(26,53),(27,54),(28,56)$ at $m=9$ and
$(26,58),(27,60)$ at $m=10$ — hence the two columns, $Q_7(6)=18$, $Q_7(7)=20$, $Q_5(8)=18$ and $Q_6(8)=19$ — with
no lemma and no table at all, in minutes. Two referee sessions wrote their own generators, by a different method,
and got the same verdict in every cell they ran; one of them reports graph counts identical to the author's at
every order and excess. That is as direct as anything in this note gets, and it is what makes $k=6$ and $k=7$
independent of the long input chain.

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
- Theorem 13: for $j\ge 1$ and $m\ge m_j=\max(65536, 256(j+2))$,
  $\nu_m(j)\ge m+\lceil (m-2)\sigma_j\rceil-j$ — which is $Q_j\ge\lceil\sigma_j k\rceil-(j-1)$, our $H_j$ without
  the congruence correction — with equality whenever the denominator of an optimal rational metric for $\sigma_j$
  divides $m-2$ with quotient at least 3, and, for all residue classes, an explicit computable finite list giving $\nu_m(j)$
  exactly once $m\ge m_j$ and $m-2 > 72j(1+\lceil\log(4j+4)\rceil)$.
- Theorem 14: an exact algorithm for $f(n,k)$ when $m\ge 65536$ and $m\le n\le m^2/256$, polynomial in
  $\log n$ for bounded $n/m$.
- Theorem 4: for $m\ge C\log n$ and $n\ge m^2+C'm\log m$ and $n$ large,
  $M_m(n)=\lfloor(3n-3-\mathbf 1_{m\text{ odd}})/2\rfloor$ exactly, and $M_m(n)/n\to\max\lbrace 3/2,1+a^2/2\rbrace$
  when $m/\sqrt n\to a$.

So for $m=k+2\ge m_j$ with $m-2 > 72j(1+\lceil\log(4j+4)\rceil)$ Koch's work determines the jump positions in principle for every fixed $j$, and his
algorithm determines $f$ itself on $m\le n\le m^2/256$. His paper does not give any value below that cutoff, and for
the seventh constant it states only $\sigma_7\ge 54/17=3.176\ldots$. Put together with $\sigma_7=10/3$ from Kennard,
Wiemeler and Wilking, though, his Theorem 13 gives $Q_7\ge\lceil 10k/3\rceil-6$ for all $k+2\ge 65536$ and
$Q_7=10k/3-6$ when $6$ divides $k$. So for such large $k$ the main term of our seventh threshold follows from public
claims; what we add there is the explicit correction in the other residue classes.

The same holds one step further. With $\sigma_8=7/2$ from the same paper, Koch's Theorem 13 gives
$Q_8\ge\lceil 7k/2\rceil-7$ for every $k+2\ge 65536$, with equality whenever $6$ divides $k$ — the denominator
of the optimal rank-8 metric is 6, since it is the Heawood graph with all lengths equal. That agrees with our
formula, which on multiples of 6 is exactly $\lceil 7k/2\rceil-7$; in the other five residue classes $H_8$ itself
lies 1 or 2 above that bound, and in classes 2 and 4 the threshold is one above $H_8$. His second condition, $m-2 > 72j(1+\lceil\log(4j+4)\rceil)$,
is also satisfied for $j=8$ well below his main cutoff, so his computable list covers the other classes as well
in that range, though no value is written out. What we add at the eighth step is the explicit formula, its
correction in the two residue classes $2$ and $4$ modulo $6$, and the whole range below the cutoff. His version 4
also states the eventual periodicity of the correction along rational rays; the fixed-rank theorem of Section
3.14 proves a statement of that shape from scratch in a narrower setting, takes the homogenization idea from his
paper, and compares the threshold with the integer girth minimum, which his does not.

The ninth and tenth steps compare the same way. With $`\sigma_9=4`$ from the same paper, Koch's Theorem 13 gives
$`Q_9\ge 4k-8`$ for every $`k+2\ge 65536`$, with equality on the residue classes his denominator criterion covers,
for instance whenever 4 divides $`k`$ (length 0 on a perfect matching and $`1/4`$ elsewhere, on a resolution of
$`K_{4,4}`$), and a computable list, with no values written out, for the others. Our formula agrees; what we add
is that the correction vanishes in every residue class, and the range $`69\le k\le 65533`$. Koch does not
mention a tenth constant, and Kennard, Wiemeler and Wilking stop at Betti number nine. Given
$`\sigma_{10}=21/5`$, his Theorem 13 would give $`Q_{10}\ge\lceil 21k/5\rceil-9`$ for $`k+2\ge 65536`$, with
equality when 10 divides $`k`$ (the optimal metric on $`Z`$ has denominator 10). Our formula agrees in that class
and in the class $`r=6`$, and lies 1 or 2 above the bound in the other eight.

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
$2k+1\le n\le\lfloor 9k/4\rfloor$ for $k\ge 65536$.

**Where our ranges go beyond the public claims.** Taking the three preprints and the public computer tables
(OEIS A400809/A400627 for $k=2,3$; Shmalo's tables, [Zenodo 25072443](https://zenodo.org/records/25072443), for
$k\le 6$; our own repository for $7\le k\le 13$) as the state of the art, the following appear to be new:

| statement | appears to be new for | public coverage before |
|---|---|---|
| $Q_2=\lceil 3k/2\rceil-1$ | $8\le k\le 659$ | tables $k\le 7$; Caleshu $k\ge 660$; Henriksson $k\ge 2^{16}$; Koch's near-diagonal paper $k\ge 10^5$ |
| $Q_3=2k-2$ | $7\le k\le 65533$ | tables $k\le 6$; Koch $k\ge 10^5$ and $k+2\ge 65536$; Henriksson $k\ge 2^{16}$ |
| construction with saving 4 at $H_4$ | $7\le k\le 59$ | Henriksson's certificate covers $k\ge 60$ |
| $Q_4=H_4$ exactly | $7\le k\le 65533$ | nothing below Henriksson's and Koch's cutoffs |
| $Q_5=H_5$ | $7\le k\le 65533$ | same |
| $Q_6=3k-5$, and the two exceptions $Q_6=26,38$ at $k=10,14$ | $6\le k\le 65533$ | same |
| the columns $X(21,8),\dots,X(25,8)$ and $X(21,9),\dots,X(28,9)$, with $Q_5,\dots,Q_7$ at $k=6,7$ | $k=6,7$ | no public table reaches these cells |
| $Q_7=\lceil 10k/3\rceil-6+[k\text{ odd}]$, and the four exceptions at $k=7,8,10,14$ | $6\le k\le 65533$; above that, the explicit formula when $6$ does not divide $k$ | nothing below the cutoffs; Henriksson's range stops below the seventh threshold; for larger $k$ see the remark after Koch's theorems |
| $Q_8=H_8+[k\bmod 6\in\lbrace 2,4\rbrace]$ | $8\le k\le 65533$, $k\ne 10,14$; above that, the explicit correction when $6$ does not divide $k$ | nothing below the cutoffs; above them, Koch's Theorem 13 with $\sigma_8=7/2$ gives the main term and the exact value when $6$ divides $k$ |
| $`Q_9=4k-8`$ | $`69\le k\le 65533`$; above that, that the correction vanishes in every residue class | nothing below the cutoffs; above them, Koch's Theorem 13 with $`\sigma_9=4`$ gives the main term and the exact value when 4 divides $`k`$ |
| $`\sigma_{10}=21/5`$ and $`Q_{10}=(42k+v_r)/10-9`$ | $`k\ge 70`$, as far as two short searches found | Kennard, Wiemeler and Wilking stop at Betti number 9; Koch has no tenth constant |
| Theorem H and $H_8(g)$ (integer form for every $g$) | as far as we could find, see the caveat in §3.8 | the real constants are known (Kennard, Wiemeler, Wilking); Abajo and Diánez have an infinite family |
| Theorem T and its parity corollaries | all $n$, as far as we could find | for large $n$ it follows from Koch's Theorem 4 |

Every public small value we could find agrees with our formulas, and in every small $k$ disagreement with the
large $k$ formulas the true threshold comes later than the formula, never earlier. A separate matter, stated here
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

**The eighth threshold and the fixed-rank theorem have not been through that protocol.** They were proved after
the last search. The comparison above with Koch and Henriksson comes from reading their papers, which is where we
would expect any overlap to be, and the two rows of the table are stated on that basis alone. Treat them as
"not yet looked for" rather than "looked for and not found".

**The ninth and tenth thresholds have not been through it either.** They were compared with Koch's version 4 and
with the paper of Kennard, Wiemeler and Wilking, as above, and on 22 December 2026 two web searches looked for the
tenth constant. Kennard, Wiemeler and Wilking prove optimal bounds for regular matroids up to rank nine only, and
no source with a value at rank ten turned up. MathSciNet and the erdosproblems.com forum were not checked, and
$`\sigma_{10}=21/5`$ is a statement about graphs, not about all regular matroids of rank ten.

## 6. What is open

- **The saving at $`q=Q_8`$ for $`6\le k\le 16`$**, equivalently whether $`Q_9>Q_8`$ there. It is proved for every
  $`k\ge 24`$. For $`17\le k\le 23`$ it is claimed by NINTH_astra (Section 3.11), with one referee at 82% after a
  repair, and its search program is not in this repository; referee F's own unreviewed program had given the same
  answer there. Below $`k=17`$ nothing is claimed here; the exact tables answer it for $`k\le 5`$, and for
  $`k=2,3,4`$ the answer is no (the saving at $`Q_8`$ is 9 there, Section 3), which is a reminder not to expect
  unit steps at small $`k`$.
- **The ninth position for $`5\le k\le 68`$ and the tenth for $`5\le k\le 69`$.** The construction gives
  $`Q_9\le 4k-8`$ for $`k\ge 40`$ and some smaller $`k`$ (Section 3.11), but no lower bound beyond $`Q_9\ge Q_8`$
  is proved below $`k=69`$. Below that the certificates of EXPLICIT do not reach $`q=4k-8`$, and finite exclusions
  of the REPORT5 kind would be needed.
- **$`Q_j`$ for every $`j\ge 11`$.** Nothing here claims an eleventh threshold, and $`\sigma_{11}`$ is not known.
  EXPLICIT writes the later thresholds as a finite search over templates, which both of its referees marked GAP. The
  fixed-rank theorem of Section 3.14 says what the answer must eventually look like for each $`j`$, with cutoffs far
  beyond anything one could enumerate.
- **Eight positions have a weaker check:** $Q_8$ at $k=6,7,9,10,\dots,14$ (Section 3.10). They are
  proved relative to the same inputs as everything else, and they agree with the refereed formula at
  $k=9,11,12,13$, but the only session that checked them is of the author's own model family.
- **The ninth and tenth thresholds at $`69\le k\le 75`$** rest on certificates with margins of one to nine
  vertices (Section 3.11); a second, independent computation there would help.
- **Everything past the tenth threshold** for moderate $`k`$. The clique-plus-sparse structure is now certified up
  to $`q=Q_{10}\approx 21k/5`$ for every $`k\ge 70`$ (Section 3.12), but the regime eventually changes completely:
  for $`n\gg k^2`$ the extremal complements are clique-free with about $`3n/2`$ edges (Koch, Theorem 4).
- **Formal verification.** None of this is formalized in Lean. Theorem T is the obvious first target.

*New in this version:* the ninth threshold for $`k\ge 69`$ and the tenth for $`k\ge 70`$ (Sections 3.11 and 3.12),
and, with one referee, the saving at $`Q_8`$ for $`17\le k\le 23`$. *Closed in the version before:* the fifth
threshold for $8\le k\le 20$, the sixth for $6\le k\le 27$, the seventh for $6\le k\le 27$ and $k=29$, the cell
$X(26,9)$ (it is 52), the jump values at $k=24$ and $k=29$, and the three cells that were conditional on unrefereed
input, which a referee then checked. The eighth threshold was new in that version.

## 7. How to reproduce

Run everything from the root of this repository. You need Python 3.9 or newer (3.10 for the ninth and tenth
thresholds), bash and a C compiler (`cc`). Most of it uses the standard library only; the scripts marked [np] also
need `numpy`, `scipy` and `networkx` (we used 2.5, 1.18 and 3.7). No network. Keep assertions on: several scripts
refuse to run under `-O`. Times are from one Apple-silicon laptop with several jobs running side by side; the whole
list takes about 40 minutes one after the other, and no single command takes more than 8.

**What is not here yet.** The commands below cover everything up to and including the lab's seventh threshold,
and the certificates of EXPLICIT behind the ninth and tenth.
The programs behind REPORT5, REPORT8 and the lab's second small $k$ computation are not in this repository; the
reports themselves are (`thresholds/REPORT5.md`, `thresholds/REPORT8.md`), each with its own reproduction section
naming its scripts and their expected output, and the referee reports in `thresholds/referees/report5_F/` and
`report5_G/` describe what the two sessions ran. So the eighth threshold, the small $k$ fifth to seventh
thresholds and the columns of Section 3.7 cannot be re-run from this repository as it stands. We would rather say
that than ship code nobody can check against a log.

For the ninth and tenth thresholds the repository has the programs of EXPLICIT that carry its Sections N, U and O,
after the repair, with their outputs (`thresholds/ninth_tenth/programs/`). The programs of NINTH_opus and
NINTH_astra, and EXPLICIT's `survey.py` (the 455 kernels of rank 10), are not here. So the ninth threshold for
$`k\ge 738`$ and for $`k\ge 3200`$, and the value of $`\sigma_{10}`$, cannot be re-run from this repository;
the referee reports in `thresholds/ninth_tenth/referees/` describe what each session ran.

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
python3 -B thresholds/q7/ep2/s7_inputs.py 24 36     # 8 min, the same run with the sixth-threshold input removed
python3 -B thresholds/q7/ep2/s7.py 24 36            # 2 min, with it: this is what gives k = 24, 26, 29
python3 -B thresholds/q7/ep2/control7.py 28 40      # 1 min, control: "control failures: 0"

# Theorem T: graphs that attain the parity bounds
cc -O2 -o thresholds/regime2/regime thresholds/regime2/regime.c
./thresholds/regime2/regime sa 12 odd 500000 1 0.3 0     # all cores even: 16 = (3*12-4)/2 edges
./thresholds/regime2/regime sa 13 even 500000 1 0.3 0    # all cores odd: 18 = 3*(13-1)/2 edges

# Ninth and tenth thresholds (EXPLICIT, after the repair). Python 3.10 or newer, standard library only.
# The programs print to stdout and read the shipped short.out; compare with the files in programs/.
mkdir -p scratch
python3 -I thresholds/ninth_tenth/programs/short.py > scratch/short.out        # 16 s, section N, identical to programs/short.out
python3 -I thresholds/ninth_tenth/programs/capfive.py > scratch/capfive.out    # 1 s, section U, "passes" lines for m = 70..77
python3 -I thresholds/ninth_tenth/programs/tenth.py > scratch/tenth.out        # 3 s, section O; only two timing fields differ
python3 -I thresholds/ninth_tenth/programs/recheck.py > scratch/recheck.out    # 2 s, "section U: fail [], smallest margin (1, 71, 338)"
```

The two `run.sh` scripts rewrite the shipped logs; the new ones should differ only in timing numbers. Longer runs that
are not in the list: `bash thresholds/x21_9/run.sh full` (a second route to $X(21,9)\le 44$, about 5
more minutes) and `step7.py 9 10` (the brute force at $k=9,10$, up to $5.6\cdot 10^9$ subsets; logged in
`thresholds/q7/brute10.out` for $k=10$).

*What the machine checks and what it does not.* The verifiers cover the finite ranges, the kernel enumerations,
the exhaustive searches at $k=6,7$ and all the numerical comparisons. The analytic tails ($m\ge 200$ for Theorem B,
$m\ge 300$ for Theorem C, $m\ge 500$ for Theorems E–G, $m\ge 658$ for Theorem I, $m\ge 702$ for the seventh and
eighth thresholds in REPORT5 §5.2) are hand arguments; the referees
re-derived them line by line and evaluated their constants in exact arithmetic over wide finite ranges.
`thresholds/referees/` holds the code the referee sessions wrote, which shares nothing with the verifiers: second
implementations of the finite screening, independent kernel and cycle enumerations, independent exhaustive
generators for the $k=7$ columns, brute-force tests of every lemma on small graphs, and "negative controls" that
feed the verifiers configurations which really exist and check that they are not rejected.

*Weak points we know of.*

- Everything up to the eighth threshold rests on our own Theorem A and our own tables. Theorem A is a hand proof
  with computer base cases, refereed twice at about 90%. A mistake there would reach all of those lines.
- The referees are AI sessions, most of them from the same model family as the author of the lab's part. They can
  share blind spots. Their percentages are their own estimates, not peer review.
- The chain is long. The seventh and eighth thresholds need REPORT2, REPORT3, Theorem H and the shrink lemma,
  and at small $k$ they need the exact tables as well. The cells $k=28$ and $30\le k\le 36$ of the seventh
  threshold used to depend mostly on one partly reviewed program; they now also follow from REPORT5 §5.1 and from
  referee F's own interval verifier, so that particular weak point is gone.
- Eight positions at the eighth threshold (Section 3.10) and the fixed-rank theorem (Section 3.14) were checked
  only by a session of the author's own model family.
- Referee F found a wrong inequality in REPORT5 §4.3 and referee G found it in the programs as well; it is in the
  direction that makes the conclusion easier. Two separate arguments and a full rerun show that it changes no
  result (Section 1.1), but it is the kind of slip that a reader should know about.
- Some runs for the seventh threshold use a floating-point solver (HiGHS). Exact certificates replace it for
  Theorem H, and the statement that no rank-7 attachment fits at $H_7$ for $k=7,8,10,14$ — which used to rest on
  the solver reporting infeasibility — is now settled three times over by exhaustive integer enumeration: by
  REPORT5 §3.2, by the lab's own listing of all graphs of the required order, rank and girth, and by referee G
  with its own lists.
- The ninth and tenth thresholds rest on three long and compressed reports. Their referees found one wrong constant
  in EXPLICIT (repaired, every certificate rerun), one wrong count in a classification of NINTH_opus that the
  threshold does not use, and one unsound pruning test in the program behind the side result of NINTH_astra
  (corrected by the referee, with the same counts). For $`69\le k\le 75`$ the margins are one to nine vertices.
  Below $`k=738`$, and for the tenth threshold throughout, the argument also uses two statements from Koch's
  unrefereed preprint, whose proofs one referee checked.
- Several of the newer claims rest on programs that are not in this repository (see the top of this section).
- We have read the preprints of Section 5 but did not verify their proofs.

## 8. Credits, AI use and prior work

- **The problem:** Erdős; Faudree, Rousseau and Schelp, *Problems in graph theory from Memphis*, in The
  Mathematics of Paul Erdős II (1997), 7–26. **Baseline and conjecture:** Erdős, Reid, Schelp and Staton, Discrete
  Math. 158 (1996) 283–286. **Asymptotics near the diagonal, and failure of the conjecture for $n\ge 2k+3$:**
  Pikhurko and Thomason, Discrete Math. 248 (2002) 125–141. **Complement form:** Tang and Ma (forum comment on
  erdosproblems.com, 2026-01-07). **Earlier tables:** OEIS A006855/A400809 ($k=2$), A400627/A400628 ($k=3$),
  Shmalo ([Zenodo 25072443](https://zenodo.org/records/25072443), $k\le 6$).
- **Graph constants:** Kennard, Wiemeler and Wilking ([arXiv:2212.08152](https://arxiv.org/abs/2212.08152), JEMS 2025)
  for $\sigma_1,\dots,\sigma_9$, among them the $10/3$ and $7/2$ behind the seventh and eighth thresholds and the
  $`4`$ behind the ninth; Abajo and Diánez for extremal graphs of given girth and small rank. The tenth constant,
  $`\sigma_{10}=21/5`$, is from EXPLICIT; we have not found it in the literature (Section 5).
- **Lab (Claude, Anthropic):** the exact tables ([WRITEUP.md](WRITEUP.md)) and Theorem A
  ([PROOF_ALL_K.md](PROOF_ALL_K.md)); a first attempt at Theorem B (the theta construction and the dense-core
  case); the stability statements of Theorem D; the subdivided $K_4$ for the third threshold, written down by the
  referee of Astra's first report; the second, independent proof of the fourth threshold, including $X(21,9)=44$;
  the $k=7$ column $X(22,9),\dots,X(28,9)$ and the $k=6$ column $X(21,8),\dots,X(25,8)$, with the thresholds they
  give at those two values of $k$; the integer form in Theorem H and the seventh
  threshold, including the shrink lemma; the fifth threshold for $14\le k\le 20$ and the sixth for $k=18$ and
  $20\le k\le 27$ (`thresholds/q56/`), which also carry the seventh at $k=24,26,29$; a second, independent
  determination of the fifth, sixth and seventh thresholds at every small $k$ (Section 1); Theorem T; the ninth
  threshold for $`k\ge 738`$, the rank-9 girth formula and the classification of optimal rank-9 metric graphs
  (Claude Opus 5.5, NINTH_opus); the repair of EXPLICIT's Section N, as its Opus referee proposed; this note.
- **GPT-6.3 Astra (OpenAI):** the second, third, fifth, sixth and eighth thresholds and the fourth as well
  (REPORT, REPORT2, REPORT3, REPORT5, REPORT8), the stability proofs, $X(20,9)=43$, the integer rank-8 order
  formula, the small $k$ seventh threshold, the fixed-rank theorem, and the integer verifiers; the ninth threshold
  for $`k\ge 3200`$ and its extension to $`k\ge 69`$, the tenth threshold and $`\sigma_{10}=21/5`$, and the saving
  at $`Q_8`$ for $`17\le k\le 23`$ (NINTH_astra, EXPLICIT). Astra worked from prompts and background files
  prepared in the lab, which included Henriksson's thresholds as a target and, for REPORT5 and REPORT8, the lab's
  own results and a copy of Koch's version 4; it did not consult outside sources itself. For EXPLICIT it was given
  both ninth-threshold reports, an earlier unrefereed note (REGIME.md) and the source of Koch's version 4.
- **Referees:** seventeen separate AI sessions that did not write the material they checked — one for Astra's
  first report, three for REPORT2, two for REPORT3 (each covering half of it), three for the lab's fourth threshold,
  one for the $k=7$ fifth and sixth thresholds, two for the seventh, one for Theorem T, two for REPORT5 (F, on the
  eighth threshold, the rank certificates and the large ranges; G, on every small cell), one for the lab's `q56`
  computation and one for the lab's second small $k$ computation. Their reports are in
  [thresholds/referees/](thresholds/referees/README.md). REPORT8 was read later by one
  more session, of GPT-6.3 Astra, whose corrections are included here. The three reports behind the ninth and tenth
  thresholds were read by four more sessions, each from the other model family than the author: GPT-6.3 Astra for
  NINTH_opus, Claude Opus 5.5 for NINTH_astra, and Claude Opus 5.5 and Claude Fable 5.2 for EXPLICIT
  ([thresholds/ninth_tenth/referees/](thresholds/ninth_tenth/README.md)).
- **AI use:** all of the mathematics and code in this note was produced and checked by AI systems (Claude and
  GPT-6.3 Astra) working under human direction. No human expert has checked it, it has not been peer reviewed,
  and none of it is formalized in Lean, so please read it as a claim. If you find a problem we would really like
  to hear about it.
