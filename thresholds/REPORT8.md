> The remaining eighth-threshold positions and the fixed-rank theorem, as GPT-6.3 Astra (OpenAI) wrote them.
> File names were adapted to this repository; the programs and logs it names are not shipped here. **One later
> referee session, of GPT-6.3 Astra itself, has read this report** (THRESHOLDS.md, Sections 3.10 and 3.14, and
> `referees/report8/`). Its §1 corrects the inequality in
> REPORT5 §4.3 and reports the reruns.

# Erdős #614 — completing the eighth threshold and fixed ranks

## 1. Corrections and construction data for REPORT5

**PROVED.** In §4.3 replace the paragraph starting “A stronger independence test” by the following.

In the case of an edge between attachments, with $d=1$, take the ends in $S$ as marks (possibly coincident). No unmarked vertex can be removed keeping degree two after the path supplies its credits. Hence every unmarked vertex has a degree-two neighbour in $S$. If $D$ is the set of all $x$ degree-two vertices, $2x\ge t-2$, and at least $x-2$ members of $D$ are nonisolated in $S[D]$. Also $2e(D)=2x-e(D,S\setminus D)\ge2x-x(t-x)$. Consequently
$$
 e(D)\ge \max\{0,\lceil(x-2)/2\rceil,x-\lfloor x(t-x)/2\rfloor\}.
$$
For every $x$ from $\lfloor(t-1)/2\rfloor$ through $t$ test whether $s$ can be at most $2x$ minus this lower bound plus the forbidden-order cap on the other $t-x$ vertices. If all fail, the attachments are independent. For $d\ge2$ use closure and maximality as before.

The earlier last term counted incidences. F's two triangles sharing a vertex give $x=4,t=5,e(D)=2$. The correction is in both tests in `verify5.py` and in `thirteen5.py`.

### The arrays (zero-based, as used in REPORT5)

Use the following edge orders. The first is Heawood. The separate cycle packings for the exclusion argument remain in `pack5.txt`, in the order specified in REPORT5 §2.1. The second specifies the stage-seven graph for comparison. Each row in the two arrays is **added** to the constant vector $a$ for $k=6a+r$, in order $r=0,\ldots,5$. B8 is for the girth problem, Q8 for the threshold construction. Use a bridge at vertex 0 for Q8 at $k\ge24$. At 8 and 15–23 use the same rule with zero trees contracted and the §9 exception at 22 (increase edge 1 by one and identify its first interior vertex with a clique vertex).

```
H (0, 1) (0, 2) (0, 3) (1, 4) (1, 5) (2, 6) (2, 7) (3, 8) (3, 9) (4, 10) (4, 11) (5, 12) (5, 13) (6, 10) (6, 12) (7, 11) (7, 13) (8, 10) (8, 13) (9, 11) (9, 12)
R (0, 1) (0, 2) (0, 3) (1, 4) (1, 5) (2, 6) (2, 7) (3, 8) (3, 9) (4, 6) (4, 8) (5, 7) (5, 9) (6, 10) (7, 11) (8, 11) (9, 10) (10, 11)
B8
 0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0
-1  1  1  0  1  1  0  1  0  0  1  0  1  0  0  0  0  0  0  0  0
 1  0  0  0  1  0  1  0  1  0  0  0  0  1  0  0  1  1  0  0  1
 1  0  1  0  1  0  1  0  1  1  0  1  0  1  0  1  1  1  0  0  1
 1  1  0  1  1  0  1  1  1  0  1  0  1  1  1  1  1  1  0  0  1
 1  1  1  1  1  1  1  1  1  1  1  0  1  1  1  1  1  1  1  1  1
Q8
 0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0  0
 1  1  1 -1  0 -1  0  0 -1  1  1 -1  1  1  1 -1  1 -1  1  1  1
 1 -1  1 -1  1  1  1 -1  1  1  1  1 -1  1 -1  1  1  1  1 -1  1
 0  0  1  0  1  1  1  1  1  1  1  1  1  1  0  1  0  0  0  0  0
 2  0  0  2  0  2  0  0  2  0  0  0  0  2  0  0  2  0  2  2  0
 1  1  1  1  1  1  1  1  1  1  1  1  1  1  1  0  1  1  1  1  1
```

### Reruns — COMPUTED

Run from the worktree root with the three C++ search programs compiled as in REPORT5 §6 (also compile the profile generator if rebuilding the tables). Use `python3 -B work/NAME.py` in fresh interpreters, assertions on. I reran all five corrected tests and the baseline and control scripts. **No reported count changed.** The logs are `rerun8_*.log` in this directory. Relevant comparisons with §§5–10 are as follows.

| script | checks |
|---|---|
| verify5 | stage seven at 7–13 has 9,8,11,7,14,5,14 pairs, all other final counts and all jump counts zero through the last jump at (8,53) |
| twelve5 | branch counts 1,6,1,3,1 in table order, 8 masks, all stored rows reproduced |
| thirteen5 | 82,29,2,2 branches and 19,14,2,2 masks, 37 rows reproduced |
| sparse5 | same above-cap lists, 20 filtered tests, same contraction leaf and root counts, zero passes. Stored graphs 16662,232860,124194,347299,4322445,764264. Final caps 40,52,63,71,89,98 |
| eight5 | cap 65, then 5 sets with minimal masks 2488,3384,4824,9832 giving 0,0,0,4237 leaves and no signatures. Counts for 16–23 are 1,0,0,0,1,0,1,0 |
| bounds5, controls5 | all baseline assertions, 32768 labelled graphs, 32 boundary tests, 6469 lists, 55 and 2010 positive contraction controls, 108 attained positions |

As in REPORT5 §7.2, any forbidden set contains a minimal one in the finite list, so the four masks at 15 suffice. The obstruction of REPORT5 §3.2 applies from 8 in the two indicated residues. For $k\ge15$ the strict positions alone determine savings **below** $Q_8$. Only the last jump test is needed for inclusion of $Q_8$ at $k\ge24$. The interval checks in REPORT5 run separately for each $k$.

## 2. The remaining eighth positions

**COMPUTED** by exhaustive checks and **PROVED relative to the stated inputs**. As in REPORT5, graphs are simple and undirected. A core is a nonempty vertex set inducing minimum degree at least two. It need not be connected. Put $C(t)=\binom t2$, $m=k+2$, $B=C(k+1)$, $n=k+1+N$. The saving is the maximum edge count avoiding an $m$-core minus $B+N$. $Q_j$ is the first $N$ with saving at least $j$. Leaf padding preserves the saving of a witness. $H_j(k)$ is the least order of a graph of girth at least $k$ and cycle rank at least $j$, with rank edges minus vertices plus components. Set $T_j=H_j+j-1$.

| $k$ | $H_8(k)$ | best $N=Q_8(k)$ | difference | last excluded $(n,E)$ |
|---:|---:|---:|---:|---:|
|6|14|19|5|25,47|
|7|20|21|1|28,56|
|9|26|26|0|35,78|
|10|29|32|3|42,94|
|11|34|34|0|45,107|
|12|35|35|0|47,120|
|13|41|41|0|54,139|
|14|43|45|2|59,157|

Together with REPORT5 the complete row at $k=2,\ldots,14$ is
$$9,9,13,13,19,21,23,26,32,34,35,41,45.$$
For $k\ge15$ it is $H_8(k)+[k\bmod6\in\{2,4\}]$, with $H_8(6a+r)=21a+(0,6,8,12,15,20)_r-7$. These are positions, with no inference of an eighth jump of size one at every small $k$.

**Inputs and scope.** I use REPORT5's §1 inputs, its rank and metric bounds, §§4,7–8's reductions, profiles, edge bounds and search methods with §1 above correcting §4.3, and the established earlier positions as in the question. In particular the minimum-degree-three steps use $Q_7(7),Q_7(9),Q_7(12)=20,25,34$, respectively. Section 4 below starts from $Q_6(6)=16$ and independently proves $Q_7(6)$. Thus these finite results are **CONDITIONAL** on those inputs in the same sense as REPORT5. They do not rely on Koch or on the lab's second small $k$ computation. Section 3 is an independent general proof. **CONJECTURE** — none used or required.

### 2.1. Integer realizations first

At six use the explicit graphs checked in §4. Else use Heawood in §1 edge order with the **actual lengths** below. Contract zeros before subdivision. Join by a single bridge from vertex 0 to $K_{k+1}$, except where an edge number indicates identification of its first interior vertex with a clique vertex instead.

| $k$ | lengths | total | join |
|---:|---|---:|---|
|7|`211212112111121121221`|29|identify 5|
|9|`112122222222221211111`|33|bridge|
|10|`312112222313311232013`|39|bridge|
|11|`222222222222222122222`|41|bridge|
|12|`222222222222222222222`|42|bridge|
|13|`333121221331333131333`|48|bridge|
|14|`431313333333341311313`|53|identify 13|

`witness8.py` checks every circuit. All lengths are at least $k$ on circuits, at least $k+1$ through an identification, and never $k+2$. Each circuit after zero contraction lifts by tree paths. The order cost is total minus seven, minus one more for identification. The number of added edges is $N+8$. The criterion proved in §3.3 (all labels equal here) checks the expansions including mixed cores. I used integer optimization for discovery at ten. All verification here is exact.

### 2.2. Excluding cheaper clique realizations

The cases at six are handled in §4. For the other rows it suffices to test the last excluded order and exactly $B+N+8$ edges, by padding and deletion. If there is a $K_{k+1}$, each exterior vertex has at most one edge to it. Its contraction has $N+1$ vertices, $N+8$ edges, girth at least $k$, and root cycles at least $k+1$ by REPORT3 §4.3. It satisfies the tests in §3.3. Contracting a unit edge at the root, or deleting an isolated root, gives $N\ge H_8$. This settles 9,11,12,13. At seven, minimum degree three off the root would require at least 60 incidences against 56. The independent metric check below also covers seven.

At ten and fourteen the contraction is connected of rank exactly eight. Indeed rank nine would require order at least $4k-8>N+1$ by REPORT5 §2, and more than one component would increase rank. At seven, if using only the metric test, rank nine would require order at least 20 after saving a vertex at the root. At order 20 a rank-nine graph of girth seven is impossible. Its reduced cubic metric would have weight at most 28, hence exactly 28. By deletion a nonbridge has length at most $28-T_8(7)=1$. Bridges may be taken of length zero and there are just 24 edges.

**Shortening and reversing.** The following details allow more than one unit above the unrooted optimum.

1. If the root is acyclic, remove a unit of tree cost by contraction or pruning, and keep an unrooted metric with no bad circuit (length $k+2$). If cyclic, contract an incident edge on a cycle. In either case prune trees, contract bridges, suppress paths, and expand degrees by zero trees. The weight $W$ is between $T_8$ and $N+7$. The split is made in the cyclic part, as justified next.
2. No bridge can separate cyclic sides in the shortened graph. A bridge separating two cyclic sides of ranks $i,8-i$ costs at least $k(\sigma_i+\sigma_{8-i})$ in cyclic length alone. The least such sum of ratios is $1+10/3$ by REPORT5 §1–2 (the other sums are $9/2,14/3,9/2$). Even after shortening the ratio $W/k$ is strictly smaller, so such a bridge was impossible (the shortened edge was on a cycle). Thus the pruned graph has no bridges separating cyclic sides. Prune hanging trees before contracting a cyclic root edge. Its two ends retain degree at least two. Every circuit of length $\le k+2$ in the expanded metric projects to a simple cycle after zero contraction, since a split into two would require length at least $2k$.
3. For each metric first allow a bridge if there are no bad circuits. Otherwise all bad circuits must meet the point to be split. For a split in a path interior this path must be on all bad circuits, and short cycles of lengths $k$ and $k+1$ using the path cannot both occur. Restoration adds one to both, imposing opposite requirements on the same pair of labels. At a branch point coalesce zero trees. Try every nonempty proper subset of incident positive paths on the root side. A circuit meeting the point gains one exactly if its two incidences separate. Reject a bad cycle left off the root, a restored root cycle of length $k$, or contradictory label equalities and inequalities from §3.3. When the incidences separate, use the added edge as one of the two root incidences. These are necessary conditions. Allowing extra labels or additional candidate split points only weakens the exclusion.

The path cap is $W-T_7$, by deleting a nonbridge and suppressing, as in REPORT5 §3.2. In these tests this cap is at most four and less than $k$, so the shortened branches have no loops after coalescing. At seven the cap is two, excluding even triangles. At ten and fourteen loops, doubles and triangles are excluded by $23k/6>W$. Here are the exhaustive counts from `metric8.py`. **No vector passes**. Counts are for fixed edge orders and may include isomorphic metrics.

| $k$ | shortened $W$ | Heawood girth vectors | other packing rows tested | other vectors |
|---:|---:|---:|---:|---:|
|7|27|1820|28|157|
|10|36|42|0|0|
|10|37|3024|1|31|
|10|38|113169|20|6739|
|14|50|21|0|0|
|14|51|2464|0|0|

**Heawood enumeration.** The 28 hexagons have incidence matrix $A$ of rank 21 and column sum eight. Row reduce $[A\mid I]$ exactly to $[I;0]$ on the left and call the right block $B'/d$. For each parity vector of hexagon lengths (all binary sums of columns) take the smallest lifts $s_0$ at least $k$ with those parities. The lengths must be $s_0+2a$, $a$ a multiplicity vector of sum $(8W-\sum s_0)/2$. Skip negative sums. Split the sorted multiset into halves. The bottom seven rows of $B'$ must annihilate $s_0+2a$. Index half-multisets by an additive integer encoding of the seven components and look up the complementary sum. Retain the ordered joins, allowing a repeated middle element. The top 21 rows give the candidate edge lengths after division by $d$. Check integrality, nonnegativity and girth. The encoding need not be injective. In Python recheck the bottom equations and the total weight.

For $(10,38)$ the halves reach size six. `hex8.cpp` uses an unsigned 64-bit linear combination of the bottom rows, testing both halves of an even target modulo $2^{64}$ when dividing by two. Recheck all seven equations exactly. Six indices fit in 30 bits. There are 361592 joins, 114954 nonnegative integral solutions before the full girth test, 113169 after. Only 2772 reach the Python split test because the C++ program already intersects the coalesced vertex sets of the bad circuits. Any common interior point would also give a common endpoint.

**Other kernels.** Use the 115 non-Heawood rows and coverage of REPORT5 §2.1, rechecking integer cycle weights $f_C$ with edge loads $b_i\le d$. Skip $dW<k\sum f_C$. The exact remaining budget starts at
$$
 dW-k\sum f_C=\sum_i(d-b_i)x_i+\sum_C f_C(x(C)-k).
$$
`other8.cpp` assigns one edge at a time in a fixed order. Debit the first terms on assignment and each cycle term when complete. Keep the remaining total length attainable in the box. For a touched circuit with previous sum $s$ and $r$ edges still to come **after** this choice, require the current value to reach $k-s-r\,\mathrm{cap}$ and, for positive $f_C$, not exceed $k-s+\lfloor\mathrm{budget}/f_C\rfloor$. The remaining total before this choice must reach $k-s$. These tests cannot remove a solution. Every circuit is tested at its final edge. Node counts at $(7,27),(10,37),(10,38)$ are 703396,119271,130002584. The last two rows at fourteen are Heawood-only since $11k/3>51$.


### 2.3. Excluding all other structures

Here and below counts refer to programs run with assertions enabled. The graph searches are exhaustive up to the reductions proved in REPORT5 and the additional tests here. The earlier girth and single-order caps used by the programs have their original hypotheses.

**Small excess.** Let $h$ be the maximum edges minus vertices on cores of order less than $m$. For the following caps $h_*$ use exactly the hereditary bound of REPORT5 §§8.3–4. If there is no such core, the same bound applies. Each row excludes $B_0$ edges at order 20, and then gives an upper bound $M(n)$ strictly below the required $E$. The first row is for §4.

| $m$ | $h_*$ | $B_0$ | stored graphs | $n$ | $M(n)$ | $E$ |
|---:|---:|---:|---:|---:|---:|---:|
|8|6|32|498336|25|44|47|
|9|4|32|293813|28|52|56|
|11|5|32|10915110|35|75|78|
|12|4|30|10692116|42|93|94|
|13|4|31|8260410|45|106|107|
|14|4|31|9550810|47|113|120|
|15|4|29|68776305|54|132|139|
|16|4|29|0|59|153|157|

Briefly, reverse successive minimum-degree deletions (tie by smallest neighbour degree sum). Edge envelopes are obtained by subtracting at most $\lfloor2e/v\rfloor$ at a deletion and using $e\le v+h_*$ for $v\le m$ by peeling. At $m=16$ the lower envelope 21 at 16 already exceeds 20. Reverse steps try all eligible neighbour sets, imposing the minimum degree and tie rule, with interchangeable twins and full graph keys. The deficit recursion of REPORT5 §8.3 bounds possible future additions. Check violations through the latest vertex by peeling, testing surviving sets at or below $m$, and branching on further exclusions above $m$. Lift $M(20)=B_0-1$ by deletion averaging and REPORT5's star test. Specifically at trial $e$ and order $v$, $d_0=e-M(v-1)$ is a degree lower bound. A vertex of degree $a$ with $i$ neighbours of degree $d_0$ implies $e-a-(d_0-1)i\le M(v-1-i)$ whenever that cap is available. Sum the resulting neighbourhood caps over possible degree lists and compare with $d_0$ times the number of vertices of degree $d_0$. The full details and proofs of the two algorithms are in REPORT5 §§8.3–4.

**Larger excess.** Use the largest $S$ maximizing excess below $m$ as in REPORT5 §4.1. Write $t=|S|$, $s=e(S)$, $d=m-t$, $U$ the rest with $u=n-t$, $T$ the $l$ vertices of $U$ attached to $S$. The core is closed, $e(U)=b=E-s-l$. At 7,9,12 the test $N$ equals $Q_7$. Minimum degree is at least three by deleting a vertex and using the seventh position. Else take the earliest failure and pad at an original vertex outside $S$. Thus the vertices in $T$ have degree at least $\delta=2$ in the whole graph (three in the first group). Attaching leaves there changes no cores or attachment set.

Use the corrected REPORT5 §4 search, including its supplied profiles through the dense supplement, with `third` from §7.3 as a cap on $U$ and on $U\setminus T$ in the profiled test. For the unprofiled test apply that cap to $U$ after recursion. Skip cases $s-t\le h_*$ by the preceding table. In addition if $t\ge k$ and the shrink bound $r_0$ of REPORT5 §4.1 is at most $k-1=m-3$, the marked sets at sizes $m-2$ and $m-3$ exclude attachment adjacency and common neighbours. Hence $l\le u/2$ and $E-s-u\le e(U\setminus T)$ since each vertex off $T$ sees at most one attachment. Decrement the upper bound on $l$ using the cap on $u-l$ with inherited forbidden orders, updating the lower bound on $b$.

Record terminal forbidden-order sets in $S$ as in REPORT5 §7.2. For a surviving already-profiled pair use just the empty forbidden set, a relaxation. Remove full cliques by §2.2. For each other pair retain the inclusion-minimal masks. The columns below give the presence of a residual full clique, number of sets after the relaxation but before minimization (excluding cliques), resulting mask jobs, jobs needing the new generator, and total signatures checked, counting repetitions across jobs.

| $k$ | clique | sets | jobs | new | signatures |
|---:|---:|---:|---:|---:|---:|
|7|1|2|2|0|3|
|9|0|2|2|2|2|
|10|1|9|6|5|57|
|11|0|82|17|17|40|
|12|0|14|6|6|2|
|13|0|108|41|41|7|
|14|1|329|74|74|1|

There are 138 distinct new jobs. `profile8.cpp` uses the same minimum-degree augmentation, with just the complete-graph and target edge upper bounds, and the deletion lower envelope. At the target require minimum degree two. For the masked orders prune a prefix if any such core contains the newest vertex, by the same peel-and-branch search, continuing deletions to the smallest forbidden size. This hereditary rejection cannot lose a target. At a leaf compute the spectrum $I$ of core sizes, the one- and two-deletion marked support flags, and the sizes of cores covering every endpoint of pairs unsupported at one deletion, precisely as in REPORT5 §4.3. There is no field overflow since orders here are at most 15. The signatures and counts are in `profiles8.txt`. The new data are kept out of the previous recursion.

**Final test of each signature.** Forbid in $U$ the set $Z$ consisting of $m$, the orders 3 through $d$, and every $m-i\ge3$ with $i\in I$. These follow by maximality or union. For each $l=0,\ldots,u$ use the following necessities, implemented by `outside` in `screen8.py`.

* Require $b\le\mathrm{third}(u,Z)$, and for $\delta=3$ also $2b\ge3u-l$. As in REPORT5 §4.3 use the support flags for independence and exclusion of three-vertex paths between attachments. With independence require $b\ge(\delta-1)l$, and at girth $g\ge5$ use $b\le l+G(u-l,\lceil g/2\rceil)$ by contracting one edge at each nonisolated attachment. Here $g$ is the first size from three not in $Z$. With paths excluded require $(\delta-1+[\text{independent}])l\le u$.
* Put $w=u-l$. Bound the two sides of the cut by $y=\mathrm{third}(l,Z)$ and $z=\mathrm{third}(w,Z)$. Decrease $y$ to zero under independence or at most $\lfloor l/2\rfloor$ with three-vertex paths excluded. For a covering core of size $i\le m-2$ use also $y\le\max(\lfloor l/2\rfloor,\mathrm{third}(m-i-1,Z))$ as in REPORT5 §4.3. Indeed every nonisolated attachment goes into that core. If there is a component of size at least three in $T$, every size from two up to the nonisolated count is available with minimum degree one, by growing connected sets and adjoining components. Size $m-i$ would be forbidden.
* At least $c=\max(0,b-y-z,(\delta-1)l-2y)$ edges cross, also at least $3w-2z$ when $\delta=3$. Require $c\le lw$ and $c\le w$ with paths excluded. For the least $r\ge4$ in $Z$ bound the balanced sum of degree-pair counts on each side by $r-3$ times the number of vertex pairs on the other side as in REPORT5 §7.3. Otherwise a $K_{2,r-2}$ occurs.
* **Additional cut bound.** If 7 and 8 are forbidden, $c\le l+C(w)+4$. In the bipartite graph of crossing edges the union of the quadrangles has at most six vertices. Each pair meets in at least two vertices, so adding one to a nonempty union of size at most six takes it to at most eight. Sizes seven and eight are forbidden since unions are cores. The nonempty union is connected. On $x=4,5,6$ vertices retain a spanning tree inside its vertex set, losing at most $\lfloor x^2/4\rfloor-(x-1)\le4$ edges. The remaining bipartite graph has no quadrangle, hence at most $l+C(w)$ edges by counting neighbour pairs at the $l$ vertices.

Only $(k,t,s)=(7,8,16)$ with $I=\{4,5,6,7,8\}$ survives. By triangle-freeness and equality in Mantel it is $K_{4,4}$. Every pair of marks, repetitions included, belongs to a core of every size 4 through 8 by taking at least two per part. Hence distinct attachments in $U$ have distance at least five. A path on two through five vertices would complete a forbidden core. In $U$ girth is at least six, each attachment has at least two neighbours, and those neighbours have degree at least three. The disjoint radius-two balls therefore require at least seven vertices each. Thus $l\le2$ and $b\ge56-16-2=38>G(20,6)=35$. This completes the exclusions.

### 2.4. Reproduction

Run from the worktree root with assertions on. Use the original REPORT5 programs and certificates in this directory, including the two corrected Python files of §1. All invocations below are sequential. For the separate errata reruns use REPORT5 §6. The following commands cover the new cases, including §4.

```sh
for p in fast5 profile8 dense8 hex8 other8; do
  TMPDIR="$PWD/work" clang++ -O3 -std=c++17 -fno-modules work/$p.cpp -o work/$p
done
python3 -B work/witness8.py
python3 -B work/metric8.py
cut -d ' ' -f 1-3 work/profiles8.txt > work/profile8.in
work/profile8 < work/profile8.in > work/profile8.out
cmp work/profile8.out work/profiles8.txt
python3 -B work/screen8.py
python3 -B work/low8.py
zsh work/six8.sh
```

The comparison is silent. Expect the witness rows of §§2.1,4, “No repairs”, “Screen checked 138”, the small-excess table and 33 zero-pass lines. The metric and screen outputs are also saved in `metric8.log` and `screen8.log`. The largest hereditary run is at $m=15$. For a quick check of the lifting step alone use `python3 -B work/low8.py --logs` to read the saved search outputs in `low8/` instead of regenerating them. Graph counts from the refinement-based augmentation can depend on tie ordering. Exclusion, or the profile sets in the masked generator, are the relevant outcomes.

## 3. The fixed-rank theorem — PROVED

For a positive integer $j$, put
$$
 A=j+2,\quad D=3j+2,\quad L=(D+9)^D,\quad
 K=\max\{2^{20}A^3,(D+6j+2)L^2\},\quad P=\operatorname{lcm}(1,\ldots,L).
$$
These very loose bounds are for uniformity. There is a rational $\sigma_j$ and there are effectively computable functions $a_j,c_j$ on residues modulo $P$ such that for every $k\ge K$,
$$
 H_j(k)=k\sigma_j+1-j+a_j(k),\qquad Q_j(k)=H_j(k)+c_j(k).
$$
Both offsets are nonnegative, $c_j$ is integer, and $a_j+c_j\le6j$. On multiples of $P$ both vanish. In particular $\sigma_j$ is the limit of either order divided by $k$. The correction may persist on entire residue classes, as it does at rank eight. No assertion that a particular period is minimal is intended.

### 3.1. Metrics

Use connected cubic multigraphs of rank $j$ ($2j-2$ vertices, $3j-3$ edges) or one loop for $j=1$. Include loops and parallel pairs as circuits. Minimize $\sum x_e$ with $x_e\ge0$ and all circuit lengths at least 1. Take the minimum over this finite family. Each optimum is attained at a rational vertex by intersecting with a bounded sublevel or using pointedness. Scaling the constraints to girth $k$ and imposing integrality gives $T_j(k)=H_j(k)+j-1$ for $k\ge3$ by the reduction in REPORT5 §2. In detail, delete nonbridges to the desired rank, prune, combine components by identification, contract bridges, suppress degree two and expand excess degrees by zero trees. None of the order reductions increases order. Every new circuit on expansion projects to a nonempty closed trail containing a circuit. Conversely zero edges form a forest and any circuit after contracting lifts by its unique tree paths. Subdivision is simple by girth. The same reductions apply to real metrics, measuring total weight.

A bouquet gives $\sigma_j\le j$. For rank $r\ge2$, after bridge contraction and cubic expansion take a longest positive edge. All positive edges are nonbridges, so deletion gives
$$
 \sigma_{r-1}\le(1-1/(3r-3))\sigma_r,\qquad \sigma_r\ge r^{1/3}.
$$
The latter follows by induction from $\sigma_1=1$ and $(1+1/(3r-3))^3\ge r/(r-1)$. In particular all gaps are positive. Scaling an optimal metric by $k+3$ and rounding lengths up costs at most $k\sigma_j+6j$ in total. A bridge from the resulting subdivision to $K_{k+1}$ works, since every core meeting the outside needs an outside cycle (a forest with at most one attachment edge cannot work). This proves the upper bounds needed below, including $Q_j\le k\sigma_j+6j+1-j$.

### 3.2. A direct reduction for fixed $j$

Take $k\ge2^{20}A^3$, $m=k+2$, $B=C(m-1)$. We prove independently of the large-order results of Koch that any first occurrence of saving at least $j$ uses a full clique and an exact rank $j$ attachment after surplus edges are deleted. At that occurrence $N=Q_j$, $n=m-1+N\le Am$, $E=B+N+j$. Clearly $N\ge1$.

In a graph avoiding order $m$, while the current order $v\ge m$, delete a vertex of degree below $b=\lfloor m/(2048A)\rfloor$. Otherwise a uniform $m$-subset has probability at most
$$
 mb\left(1-\frac{m-1}{v-1}\right)^{b-1}
 \le m^2 \exp(-m/(8192A^2))<1
$$
of having a deficient vertex. Condition on inclusion, choose $b$ neighbours and allow one exception, then sum over vertices. Here $(m-1)/(v-1)\ge1/(2A)$ and $b-1\ge m/(4096A)$. The last inequality holds at $m=2^{20}A^3$ since $128A>2\log_e(2^{20}A^3)$ and persists by differentiation. Thus we reach $m-1$ losing at most $m^2/2048$ edges. Further peeling degrees below two preserves or raises excess and leaves a nonempty core.

Choose $S$ maximizing excess below $m$, breaking ties by larger order, and put $t=|S|$, $s=e(S)$, $d=m-t$. Then
$$
 s\ge B-m^2/2048-(m-1)>B-m^2/1000,\qquad t>0.99m.
$$
Each other vertex sends at most one edge to $S$, by adjoining it. Contract $S$ to $z$ and discard internal edges. The resulting simple graph $G$ has girth at least $\lfloor m/2\rfloor$. Indeed a cycle uses $\ell$ outside vertices, and $\ell<d$ would contradict the choice of $S$ by union (the root path even increases excess). For $d\le\ell\le m/2$ shrink $S$ to $m-\ell$ vertices. For a cycle off $z$ maintain minimum degree two. For a cycle through $z$ protect its two attachment marks in $S$, crediting one degree at each occurrence. At size $i\ge m/2$ at most $2(m^2/1000)/(i-3)$ vertices can be tight, by the missing pairs. Each has at most two neighbours. Some unmarked vertex therefore has no tight neighbour and can be dropped. This gives the forbidden core.

Write $R=(4A)^3$. If $G$ had rank at least $R$, then
$$
 Am\ge |G|\ge4A\lfloor m/2\rfloor-R+1>Am.
$$
On the other hand its rank is at least $B-s+j+1-d$. Thus $B-s<R+d$. Since $B-C(t)=(d-1)(m-2+t)/2$, this forces $d=1$. Now $B-s<R$ leaves at least $m-1-2R$ universal vertices in $S$. A cycle off $z$ of length $\le m-3$ can be completed by any required number $\ge3$ of clique-side vertices including two universal vertices. A root cycle of length $\le m-2$ can likewise be completed including its marks. For a requested size three and distinct marks use one additional universal vertex and the two marks, each getting one credit. With coincident marks use two other universal vertices. At any larger size use two universal vertices besides the marks, then fill arbitrarily. Hence girth is at least $k$ and root cycles have length at least $k+1$.

If rank were at least $j+1$, then $N+1\ge k\sigma_{j+1}-j$, contradicting §3.1 since $k(\sigma_{j+1}-\sigma_j)\ge k/(3j)>6j+2$. Thus $s=B$, and the edge count forces connectivity and rank exactly $j$. This also excludes saving $>j$ at the jump by applying the same argument to one more edge, for which the rank lower bound increases by one.

### 3.3. Exactly which cycles matter

For $k\ge7$, expand a root of a simple graph of girth at least $k$ with root cycles of length at least $k+1$ to a clique of order $k+1$. Give each incident edge the label of its endpoint in this clique. The expansion avoids order $m$ **if and only if**

* no cycle of length $k+2$ avoids the root,
* root cycles of length $k+1$ have equal labels at the two incidences,
* root cycles of length $k+2$ have unequal labels there.

Each violation supplies an $m$-core. Conversely compress any clique vertices of a putative core back to the root. Outside degrees remain at least two. A cycle is necessary, since a forest with an edge has two leaves. Three or more clique vertices leave too few outside vertices for any cycle. With one or two clique vertices the root too has degree at least two. The compressed core (or entirely exterior core) has order at most $k+2<\lceil3k/2\rceil-1$, the rank-two lower bound by the theta or two cycles. Thus it is a cycle. With two clique vertices each must receive one of the two attachments. This proves the test. Equality constraints can be merged transitively before testing inequalities, with enough labels once $k$ is large.

The minimum total length $W$ among connected rooted graphs of rank $j$ under this test gives $Q_j=W-j$ in §3.2's range. It is at least $T_j+1$ by contracting an edge at the root (on a cycle if possible), which saves one and keeps girth at least $k$. Thus $Q_j\ge H_j$. More precisely, equality holds exactly when some minimum order connected rank $j$ graph of girth at least $k$ either has no $(k+2)$-cycle or admits the following repair. Split a vertex, distribute its incidences, join the parts by one unit edge and designate one part as root. Require the root girth and all three tests above. In the first case add a leaf root. Conversely contraction gives just such a graph, and an acyclic root cannot have hidden an exterior bad cycle. A cycle avoiding the split vertex would survive. In particular, if in every optimum the bad cycles form a nonempty family with no common vertex, the correction is positive. Existence of a bad cycle alone is insufficient as a test of an individual metric. The labels and new lengths matter as well.

### 3.4. Explicit eventual periodicity

Here is a cone argument for **both** minima. It uses the homogenization idea in Koch's supplied v4, section “Exact jump positions and a binary recurrence”. For the rooted problem prune nonroot leaves and suppress nonroot vertices of degree two, with path lengths positive integers. Minimality permits no pruning loss. A connected template of rank $j$ then has at most $2j$ vertices by degree sum (only the root can have degree below three), hence at most $3j-1$ edges. List these multigraphs and partitions of the root incidences, counting both ends of loops. All classes fit in the clique in our range. For each circuit choose a single allowed alternative for length minus $k$.
$$
\begin{array}{c|c}
\text{off root}&0,\ 1,\ \ge3\\
\text{through root, equal}&1,\ \ge3\\
\text{through root, unequal}&\ge2
\end{array}
$$
For $H$ take the unrooted templates of §3.1 with nonnegative lengths and all differences at least zero. Subdivision and the zero-tree rule give the converse in both descriptions.

Introduce a homogenizing variable $u$ multiplying constant terms, so $x_e\ge u$ in rooted templates, e.g. $x(C)=k+u$ for a chosen difference 1. Require $k\ge u\ge0$. These pointed cones have at most $D$ coordinates and rows of norm at most $\sqrt{D+9}$. Each extreme ray has a nonzero integral generator with coordinates at most $L$ by the active minors and Hadamard's bound. The same bound by Cramer's rule gives denominator at most $L$ for $\sigma_j$. Every cone point is a nonnegative combination of at most $D$ such generators (slice by coordinate sum and eliminate affine dependencies).

Use objective $V=\sum x_e$ unrooted, $V=\sum x_e-u$ rooted. The linear defect $V-k\sigma_j$ is nonnegative on the entire cone. For the rooted case save $u$ on one incident edge. A circuit using it goes through the root and has at least that much slack. Forget the root and apply §3.1, with $k=0$ immediate. At an optimum with $u=1$ defect is at most $6j$. In the ray representation the sum of coefficients on generators with $u>0$ is at most one. The sum on positive-defect generators is at most $6jL$ by the denominator bound.

All remaining generators have $u=0$, zero defect and positive $k$ coordinate, since zero length sum makes a nonnegative vector zero. If present pick one with $k$ coordinate $q$. Subtract from each remaining generator's coefficient the largest multiple of $q$ not exceeding that coefficient. The residual is an integral cone point with $u=1$ and
$$1\le k'\le L+6jL^2+DL^2<K.$$
The removed $k$ coordinate is divisible by $q$, so repetitions of the picked generator alone can replace everything removed with exactly the same objective. With no such generator the bound already applies to $k$. Conversely one may repeat any such generator indefinitely in its cone. This proves that from $K$ on the minimum defect is the least among a finite list of constants indexed by progressions of steps at most $L$. Every progression has started by then. For explicit enumeration it suffices to list bases with $1\le k' <K$ and defect at most $6j$, since the removed increments have zero defect. This bounds every base length by $Kj+6j+1$. This works even if a small base point would not itself encode a simple graph or have enough labels. Only the final point must do so. Taking the two minima and subtracting proves the theorem. To see the zero residue directly, scale an optimal rational basic metric by $k$ when its common denominator divides $k$ with quotient at least three. All circuit lengths are multiples of that quotient, so no $k+2$ occurs. A bridge attains equality.

**Relation to Koch.** In B. L. Koch, Zenodo 25134963, v4 (supplied CC BY 4.0 source), $\nu_m(j)=m-1+Q_j(m-2)$. The claimed list already implies eventual periodic offsets from the real slope for the threshold. Its explicit list range requires $m\ge\max(65536,256(j+2))$ **and** $m-2>72j(1+\lceil\log_2(4j+4)\rceil)$. A list may still have isolated values and progressions starting later. The argument here supplies a sufficient start for pure periodicity, compares to the integer girth minimum, and proves the needed clique reduction independently in a much narrower fixed-rank range. It does not verify the full uniform range, algorithmic complexity or transition results of v4. The eighth correction is consistent with Koch's divisible-girth equality.

## 4. Independent small-order check — COMPUTED, relative to REPORT5

I obtain $Q_7(6)=18$ and $Q_8(6)=19$. These calculations use my own programs, without any graph lists or exclusions from the lab's second small $k$ computation. As throughout, $m=k+2$, $N=n-k-1$ and saving means edges minus $C(k+1)+N$, with induced minimum degree two forbidden at order $m$.

**Witnesses.** For stage seven use REPORT3 §8.1's stage-six graph with the extra path $(1,17,18,16)$ and the six fresh clique vertices renumbered to start at 19. For stage eight join the following edges to a clique on $12,20,21,22,23,24,25$.

```
0-1 0-2 0-13 0-14 1-3 1-15 2-4 2-16 3-5 3-6 4-5 4-17
5-7 6-8 6-18 7-9 7-19 8-9 8-16 9-13 10-11 10-20 10-14
11-15 11-17 12-18 12-19
```

In particular the three incidences of the contracted root use two labels. I checked the entire graphs, including disconnected candidate sets, with `python3 -B work/witness8.py`. The first two rows are $(n,E)=(25,46),(26,48)$ and 1081575,1562275 eight-subsets respectively. Each has a deficient vertex. This direct test includes the possible order-eight theta at girth six.

**Exclusions.** Use $Q_6(6)=16$ from REPORT5. At a first earlier stage-seven jump we can assume exactly $21+N+7$ edges and $N=16,17$. Minimum degree is at least two by minimality. Two adjacent degree-two vertices would leave saving at least six at $N-2<16$, impossible. Having proved this exclusion, test $N=18$ at saving eight. Now minimum degree is at least three, since deleting a vertex of degree at most two would give saving at least seven at 17.

If all cores below order eight have excess at most six, apply REPORT5 §8.3–4 with `work/fast5 8 6 20 32` (excluded), then `sparse5.grow(20,31,25)`. The edge caps at orders 20–25 are 31,34,36,39,41,44. They contradict the respective requirements 44,45,47. Otherwise take a core of excess at least seven, maximizing excess and then order. Its order $t$ is 6 or 7 and $t+7\le s\le C(t)$. Thus $p=C(t)-s\le2t-7$ and REPORT3 §4.3 gives contraction girth at least six, with root cycles at least seven when $p\le t-3$.

Run the following from the repository root.

```sh
TMPDIR="$PWD/work" clang++ -O3 -std=c++17 -fno-modules work/dense8.cpp -o work/dense8
zsh work/six8.sh
```

The loop uses $v=N+8-t$, $e=21+N+j-s$ and the above off-root degree and cycle restrictions. The fourth argument is zero only for $K_7$. All 33 calls have zero passes (`six8.log`). Only $(N,t,p)=(16,7,0),(17,7,0),(17,7,1)$ reach leaves, with 119,5939,72 graph leaves and 151,7602,72 eligible roots.

The code extends my REPORT5 §8.2 search. To make the coverage explicit, list nonincreasing target degrees summing to $2e$. Only the last may be below the required minimum. Complete one unfinished vertex by choosing the entire remaining neighbourhood among vertices with demand. Require old distance at least five from it, and at least four between new neighbours. Equal-target vertices with identical current neighbourhoods are interchangeable. A deficient vertex needs enough eligible neighbours. Also the target degree sum over its neighbours is at most $v-1$ by disjoint second levels. Minimize this sum for the test by taking the smallest eligible degrees. Around a maximum-degree vertex the same bound gives $2D\le v$ (one possible degree-one neighbour), or $2D<v$ if all degrees are at least two.

Keep a mask of possible roots, initially all vertices or just the unique low vertex. Forbid degree-two adjacencies off the root. Thus twice the number of twos is at most the sum of all other degrees plus four, since at most two edges between twos can use the root. Each new edge completes exactly the cycles obtained from old simple paths between its endpoints. Intersect the mask with each 8-cycle and, when required, remove every vertex on a 6-cycle. These tests are invariant under the interchanges above. Test roots at leaves as in REPORT5 §8.2, searching directly for an exterior eight-core by satisfying the first deficient vertex or adding a new vertex to an already supported set. For a full clique merge labels on root 7-cycles and demand different labels on root 8-cycles. These necessities hold even at $k=6$ by direct completion. No sufficiency assumption at six is used.

## Summary

* **PROVED.** The corrected degree-two term is $x-\lfloor x(t-x)/2\rfloor$. The construction arrays are in §1.
* **COMPUTED.** No reported count changed in the five reruns.
* **COMPUTED relative to §2's inputs.** At $k=6,7,9,10,11,12,13,14$ the values of $Q_8$ are $19,21,26,32,34,35,41,45$.
* **COMPUTED independently.** $Q_7(6)=18$ using the prior sixth position. This completes all eight rows for $k\ge2$ relative to the stated inputs.
* **PROVED.** For every fixed rank the two orders have rational slope $\sigma_j$ and eventually periodic offsets, with explicit bounds in §3.
* A positive correction occurs precisely when every minimum metric fails the bridge and vertex-splitting tests in the large $k$ range.
* The result agrees with Koch's claimed progressions. It uses no assumption of his uniform large-order theorem.
