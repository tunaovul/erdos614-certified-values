# Section N, corrected

Part 1 derives the corrected small-set bound. Part 2 records the recheck. Part 3 is the corrected text of section N, a drop-in replacement for section N of [../EXPLICIT.md](../EXPLICIT.md). Only the two places listed in [CHANGES.md](CHANGES.md) differ from the original.

[This repair follows the proposal of the Opus referee ([../referees/explicit_by_opus.md](../referees/explicit_by_opus.md), Claim 2, issue 1). As in EXPLICIT.md, `work/` in part 3 means `../programs/` here.]

## 1. The corrected small-set bound

**Lemma (PROVED).** Let Y be a vertex set of order u < m that induces minimum degree at least eight. Then there is a set P ⊆ Y such that:
- every vertex of Y has at least two neighbours in P, and
- |Y \ P| ≥ ⌈59u/128⌉.

So P is a core, and the ⌈59u/128⌉ vertices of Y \ P are independently removable options of the core Y: any subset of them can be removed and the rest of Y is still a core containing P.

**Proof.**
1. For each y ∈ Y, fix a list L(y) of eight neighbours of y inside Y.
2. Put each vertex of Y into R independently with probability 1/2.
3. For each y ∈ Y, let a(y) = max(0, 2 − |L(y) ∩ R|), and add a(y) vertices of L(y) \ R. Call the result P. Then |L(y) ∩ P| ≥ 2 for every y ∈ Y.
   - This holds whether y itself is in R or not. Permanent vertices must be repaired too, because P has to be a core.
   - Additions only enlarge P, so no repair undoes another.
4. Since |L(y) ∩ R| ~ Bin(8, 1/2),
   E a(y) = 2·2^−8 + 1·8·2^−8 = 10/256 = 5/128.
5. By linearity, E|P| ≤ E|R| + Σ_y E a(y) = u/2 + 5u/128 = 69u/128.
6. Some outcome has |P| ≤ 69u/128. Since |P| is an integer, |P| ≤ ⌊69u/128⌋, and hence |Y \ P| ≥ u − ⌊69u/128⌋ = ⌈59u/128⌉. ∎

`../programs/bound.py` checks the value 5/128 by brute force over all 2^8 patterns, using exact fractions; its output is `../programs/bound.out`.

**Consequence for the A column.** Suppose a row precludes T independent removals in every core below m. Then every set below m of minimum degree at least eight has order u with ⌈59u/128⌉ ≤ T − 1, that is,
  u ≤ v := ⌊128(T − 1)/59⌋.
Peeling degree through seven then gives e(X) ≤ 7|X| + A − 7b with A = 7b + max(0, C(v,2) − 7v), exactly as before.

**What was wrong.** The old text bounds the final fraction by 1/2 + 5/256 = 133/256 ≈ .5195. That is 1/2 + (1/2)·(10/256): the repair cost is charged only to the non-permanent half of the vertices. But permanent vertices also need two permanent neighbours, which is why C's own formula (2·.65 + 14·.35)·.65^13 has no non-permanence factor. The correct final fraction is 1/2 + 10/256 = 69/128 ≈ .539. The guaranteed fraction of removals is therefore 59/128 ≈ .461, not .48, and the old v = ⌊(25T − 1)/12⌋ (the largest v with .48v < T) is not justified.

**Effect on v.** These values come from `../programs/bound.out`.

| T | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19…30 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| old ⌊(25T−1)/12⌋ | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 27 | 29 | 31 | 33 | 35 | 37 | equal | 64 |
| new ⌊128(T−1)/59⌋ | 10 | 13 | 15 | 17 | 19 | 21 | 23 | 26 | 28 | 30 | 32 | 34 | 36 | equal | 65 |

- The new v is at most the old one for every 6 ≤ T ≤ 30.
- They are equal for 19 ≤ T ≤ 30, and the new one is larger from T = 31 on.
- Every row of short.out (old and rerun) has T ≤ 30, and every section U row has T ∈ {13, 14}.

So at the same (m, n) the corrected A is never larger than the old one. It is smaller in the 141 rows of short.out with T ≤ 18 (m = 60…202), and by 19 or 21 in every capfive row.

**Remark (alternative, not used).** With permanent probability 43/100, the expected final fraction is .51953… < .52 (exact rational check in `../programs/bound.py`). That would restore the figure .48 and the old v. The repair above keeps the text's own choice 1/2 and adds the integer rounding instead.

## 2. Recheck with the corrected bound (COMPUTED)

The programs are in `../programs/` and are run from the root of the repository with `python3 -I`, one at a time, short.py first. Their outputs are `../programs/*.out`. The row-by-row check is `../programs/recheck.py`, with output `recheck.out`; it compares with the pre-repair output `short_prerepair.out`.

Section U (capfive.py), k = 69…75. A row passes when total < m; the margin is m − total.

| m | k | n | used for | A (old→new) | total (old→new) | margin | pass |
|---|---|---|---|---|---|---|---|
| 71 | 69 | 338 | Q_9 | 652→633 | 70→70 | **1** | yes |
| 72 | 70 | 343 | Q_9 | 659→640 | 70→69 | 3 | yes |
| 72 | 70 | 356 | Q_10 | 659→640 | 71→70 | 2 | yes |
| 73 | 71 | 348 | Q_9 | 666→647 | 69→69 | 4 | yes |
| 73 | 71 | 363 | Q_10 | 666→647 | 71→70 | 3 | yes |
| 74 | 72 | 353 | Q_9 | 673→654 | 69→69 | 5 | yes |
| 74 | 72 | 368 | Q_10 | 673→654 | 70→70 | 4 | yes |
| 75 | 73 | 358 | Q_9 | 680→661 | 69→68 | 7 | yes |
| 75 | 73 | 374 | Q_10 | 680→661 | 70→69 | 6 | yes |
| 76 | 74 | 363 | Q_9 | 687→668 | 68→68 | 8 | yes |
| 76 | 74 | 378 | Q_10 | 687→668 | 69→69 | 7 | yes |
| 77 | 75 | 368 | Q_9 | 694→675 | 68→68 | 9 | yes |
| 77 | 75 | 384 | Q_10 | 694→675 | 69→69 | 8 | yes |

U's table of endpoints (338, 356, 363, 368, 374, 378, 384) is unchanged. None of these rows needs U's "equality suffices" relaxation.

Section N (short.py), m = 75…850:

| check | result |
|---|---|
| all 791 rows of the rerun short.out (m = 60…850) | pass (total < m; the margin at the endpoint is 1 by construction of the search) |
| all 791 rows of the **old** short.out, same (m, n, P), corrected A | all pass, smallest margin 1 (m = 71, n = 283) |
| Q_9: endpoint ≥ 5m − 17 for 75 ≤ m ≤ 850 (short.py assertion) | holds; smallest slack 6 vertices (m = 75: 364 vs 358) |
| Q_10: 5n ≥ 26k − 28 for 78 ≤ m ≤ 850 (assertion in tenth.py, reduce.py) | holds; smallest slack 25 vertices (m = 78: 415 vs 390) |
| certificate exactly at the needed order (n = 5m − 17, and ⌈(26k−28)/5⌉ for m ≥ 78; best P of short.py's grid) | exists for every m = 75…850; smallest margin m − total = 1 (m = 75, n = 358) |

The rerun short.out has 141 rows changed, all with m ≤ 202. 110 endpoints are larger and none is smaller. Rows m ≥ 203 are identical, including m = 740 (n = 124713).

Other programs:
- tenth.out is identical to the original.
- reduce.out is identical apart from a timing field (1.3 → 1.31).
- audit.out is identical ("short checks passed").
- ends.out and lastrows.out have A smaller by 19 or 21, totals never larger, and the same or more "passes" lines.
- For m ≥ 450, section F and NINTH_opus do not use cap() and are not affected.

**Sensitivity (not part of the certificate).** Without the integer rounding, v = ⌊(128T − 1)/59⌋, the largest v with 59v/128 < T. This is larger than the old v for every T (`../programs/recheck_plain.out`). Then:
- The row m = 71, n = 338 reaches total 71 = m. It would pass only under U's equality relaxation.
- All other U rows still pass.
- N at the needed order then fails at m = 75 (that row is covered by U) and has margin ≥ 2 for m ≥ 76.

So the rounding step of the lemma is used only at k = 69, and there it is needed only for the strict inequality.

## 3. Corrected text of section N

## N. Shorter windows down to m=60 and the ninth jump

**PROVED with COMPUTED bounds.** For every \(60\le m\le850\), take the second column of work/short.out as an inclusive upper bound on n. Throughout this range the answer uses just the full clique, that is
\[
 f(n,k)=F-\sum_{j=1}^{n^2} A_j(q)\qquad(n\ge b).
\]
The trivial rank cap in this expression is for convenience at small m. Take the union with every other proved range. **COMPUTED** by python3 -I work/short.py with subsidiary work/smallcap.py, output work/short.out. Each row contains its own parameters. In particular rows \(75\le m\le850\) reach \(5m-17\). A few upper endpoints are \(364,447,831,2487,13625,37531\) at \(m=75,80,100,150,300,449\) respectively. This is a certificate of inclusion, without a claim that the ranges are maximal.

### Small-set bound underlying a row

**PROVED.** Write n now for the row endpoint; order bounds and edge costs also apply at every smaller order down to b. In a counterexample to the full clique, B's contraction and stopping test work without assuming \(m\ge450\). Start the upper bound x on loss L at \(B-b-\lceil.26m^2\rceil\) assuming a small set of excess at least \(.26m^2\). Set \(d_0=\lceil.16m\rceil\). Until \(2x<d_0(m-7-d_0)\), take the largest integer \(i\le b\) satisfying \(3i^2-22i\le8x\). The stopping test gives girth greater than \(2h\) for \(h=\lfloor(m-i-1)/2\rfloor\). Since \(j\ge1\), Moore bounds L by the largest integer y with \((n+2y)^h\le n^{h+1}\). The function \(u(u^{1/h}-1)\) is increasing for \(u\ge1\). Check strict progress and replace x by this y.

Now B's proof with \(d<d_0\) works. For the subdivision at z the cost is at most
\[
 s=\lfloor n/\lfloor(m-2-d)/2\rfloor\rfloor\lceil(d+2)/2\rceil .
\]
For every \(1\le d<d_0\) the certificate checks \(2L\ge d(m-6-2d)\ge s+d+1\) (the second inequality by computation). Use A with \(t=3,U=n+s\), without a root. For \(d=0\), at most b distinct labels move. Use \(U=n+2m,t=3\) with a root and the sharpened exponent
\(\lfloor(\lfloor(k-1)/2\rfloor-3)/2\rfloor\).
Indeed if no path piece of length three remains after splitting at the mark, every path between branches has length at most two except possibly one of length at most four. An explored simple path can incur at most two extra steps from that exception. This proves the exponent by A's branching argument. Both powers-of-two tests are checked. Thus in the counterexample all small sets have excess below \(.26m^2\).

The T and \(h_0\) columns of short.out use C with T options and target girth above \(2h_0\). Restore \(T-2h_0\) options, so the survival probability is at least
\(\pi=(T-2h_0)(T-2h_0-1)/(T(T-1))\).
The union of surviving cycles covers at most \(m-|X|-1\le m-T-4\) exterior vertices, since the permanent core has at least three vertices. Thus \(|Y|\le(m-T-4)/\pi\). The row checks
\[
 .26m^2+1+(m-T-4)/\pi+n(n^{1/h_0}-1)/2<B-b
\]
by taking integer powers. This precludes T independent removals. A set of order u below m with minimum degree at least eight now permits at least \(\lceil59u/128\rceil\) independent removals, by C's random argument choosing the permanent set with probability \(1/2\). Every vertex, permanent or not, needs two permanent neighbours among eight listed ones, since the permanent part must itself be a core; it needs two additions with probability \(2^{-8}\) and one with probability \(8\cdot2^{-8}\). So the expected final fraction is at most \(1/2+10/256=69/128\), some choice attains at most this, and the number of removals is an integer. Put \(v=\lfloor128(T-1)/59\rfloor\), the largest u with \(\lceil59u/128\rceil<T\). Then every set below m of minimum degree at least eight has order at most v. Peeling degree through seven gives for every set X below m
\[
 e(X)\le 7|X|+A-7b,\qquad A=7b+\max(0,\binom v2-7v).
\]
The maximum uses convexity for the remaining order between 0 and v. This is the A column, checked for each row.

### Final saturation at the row endpoint

**PROVED.** Apply L with \(\rho=P'/1000>3\) (column P) and
\[
 h=2p(2\rho-1,n),\quad
 W=B-b+1-\rho-(A-b\min(\rho,7))-(\rho-1)n,\quad
 \lambda=W/(2h-3).
\]
Here \(1000W\) is the spare column. We used \(e(S)-\rho|S|\le A-b\min(\rho,7)\). Stop at \(r\ge h-1\), since maximal permanent size below m then leaves a gap at least h and an increment of size exactly h either fits or is forbidden. There are at most \(2h-3\) reserved vertices. The retained surplus even after deducting the permanent surplus is at least \(\rho\), enough for the contracted root since Moore's mean-degree upper bound is strictly below \(2\rho\).

The number of vertices in charged permanent steps is initially bounded by \(J=\lfloor(n+2A)/\lambda\rfloor\), or zero if \(\lambda\ge n-1\). Repeatedly lower J to \(\lfloor(n+A+\binom J2)/\lambda\rfloor\) when this improves it. Indeed the sum of their original degrees counts internal edges of the closed permanent core once except that edges *between charged vertices* may count twice. Use at most n cross edges as in L. The resulting bound is the charge column.

Use a cost recurrence counting reservations **together** with noncharged permanent vertices. Future costs at \(r\ge h-1\) are zero. At r take the worst of h (room for a trial charge as in L), \(i+f_{r+i}\) for \(1\le i\le r+1\), and the following costs for all shortest cycle lengths \(3\le g\le h\), exterior sizes \(s=g-1,g\) with \(s\ge r+2\). As before this is monotone. Write \(d=p(\rho-1,n),\ e=p(\rho-2,n)\).

* Use the best over L's intervals of the quantity \(s+4d-2+f_{r+t}\). At most one incidence per outside vertex is lost. From each end we now explore all starting edges except the one already used on the complementary arc. Until a stop, for u reached vertices **including** the end, the ignored edge plus the tree use at most u incident edges, so the reached count grows by a factor at least \(\rho-1\). The first stop costs at most \(2d-1\) vertices besides the end by the two tree paths of depths at most \(d-1,d\). Ignoring one edge applies at the initial end only. A return there via that edge, if possible, also gives a stop.
* Also allow \(s+4e-2+f_{2r+1}\). Rotate a block of exactly \(r+1\) over the cyclic order of the s exterior vertices (skip the root), so some block meets budget. A remaining exterior vertex loses at most two contacts. For \(g\ge5\), three contacts on a shortest cycle would give a shorter cycle by the closest two (and a vertex on it has no chord). For \(g=4\) three contacts from off it include consecutive vertices, and for a triangle the block has at most two vertices. The complementary portion has two ends to support, possibly the same if only one vertex remains. The preceding growth argument now has factor \(\rho-2\). At a common end use two starts, choosing the second by forbidding the first edge used in the first support; thus the common end has two distinct neighbours. If a root lies inside the chosen block, both pieces are supported upon including the block. As in M, the root is already permanent.

The last column is the resulting initial future cost. Adding the charge gives the total column, strictly less than m. The search over n and P only locates useful rows; the final inequalities are checked anew at each chosen endpoint.

### Consequence

**QUOTED** from NINTH_opus.md Theorem 2 and Corollary 3, \(Q_9(k)\le4k-8\) for \(k\ge40\) by a bridge construction. **QUOTED** from NINTH_astra.md, Reduction and Small circuits, the minimum real total length at unit girth satisfies \(\sigma_9=4,\ \sigma_{10}\ge108/26\). **QUOTED** from Koch Lemma 16, a connected rooted graph passing the rooted tests of rank at least j requires \(q+j\ge k\sigma_j+1\).

**PROVED.** Consequently
\[
 \boxed{Q_9(k)=4k-8,\qquad Q_{10}(k)>4k-8\quad(k\ge73).}
\]
Indeed at \(q=4k-8\) the order is \(5m-17\), covered by N and then L–M and the full result (or the supplied ninth theorem at \(k\ge738\)). Apply the two rank bounds at and below that position. In particular the saving there is exactly nine.
