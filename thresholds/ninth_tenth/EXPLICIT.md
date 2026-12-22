# Explicit jumps in Erdős 614

**PROVED** applies throughout to assertions and arguments unless separately marked. Logs are binary. The new arguments are unrefereed. COMPUTED bounds are part of the indicated proofs. Commands assume the supplied folder as working directory, with Python assertions enabled.

## Main result and how to evaluate it

**PROVED with COMPUTED bounds.** The full cutoff obtained here is
\[
 \boxed{k_0=4625,\qquad m=k+2\ge4627.}
\]
The result includes every n through \(2m^2\), hence the entire initial clique range, the switch and an interval of order \(m^2\) beyond it. Put \(b=m-1,\ B=\binom b2,\ q=n-b,\ F=q(n+k-2)/2,\ P=\lfloor(3n-3-[m\ {\rm odd}])/2\rfloor\). For \(n<b\) the answer is zero. Otherwise compute the circuit tests \(A_j\) in G and set
\[
 D=k^2-2k+[m\ {\rm odd}],\quad R=\lceil5m\log m\rceil,\quad
 J=\sum_{j=1}^{R} A_j(D+2j),\quad q_*=D+2J+1.
\]
Then
\[
 \boxed{ f(n,k)=
 \begin{cases}
 F-\sum_{j=1}^{R}A_j(q),&0\le q\le q_*,\\
 \binom n2-P,&q>q_* .
 \end{cases} }
 \qquad
 \boxed{ Q_j(k)=
 \begin{cases}
 \sum_{x=0}^{D+2j}(1-A_j(x)),&1\le j\le J,\\
 D+2j,&j>J .
 \end{cases} }
\]
Use the second branch of the threshold formula up to the end of the proved range. The saving at the switch is J. The clique ties at \(q_*\), loses at \(q_*+1\), and has just one more possible tie at \(q_*+2\), tested in G. These are finite arithmetic formulas for **all** thresholds, including \(Q_{11},Q_{12},\ldots\). The tests can be very large. Section S gives a second, affine-list version.

The parity branch also holds beyond \(2m^2\) whenever \(m\ge55000,\ \log n\le\sqrt{m/50}\), or \(m\ge2^{48}\log n\). In particular for Koch's Theorems 11 and 4 one can take **\(n\ge2,\ 2^{48}\log n\le m\le n,\ C'=11\)** with binary logs. The maximum there is exactly the larger of P and the full-clique count. The charged-root term agrees with the full-clique term by A. For all these results \(n\ge m^2+11m\log m\) within the indicated domain suffices for parity. No claim of indefinite parity at fixed k is made.

**Smaller k.** In the union of N (second column of work/short.out), L, M, R and U below, use \(F-\sum_{j=1}^{n^2} A_j(q)\) for \(n\ge b\). For example this reaches \(n=124713\) when \(k=738\). The smaller windows start at \(k=58\). Additionally
\[
 Q_9=4k-8\quad(k\ge69),\qquad
 Q_{10}=(42k+v_{k\bmod10})/10-9\quad(k\ge70),
 \qquad v=(0,18,16,24,12,20,8,16,14,12).
\]
For the first eight thresholds use the supplied THRESHOLDS.md. The desired full range down to 738 remains open in this work. The main limitation is the order needed to support increments at edge density near \(3/2\).

**Proof map.** A–C reduce to the case with few edges on each small set. D–E prove the maximum in a first range. H–I, K, M, P and Q successively lower the complete cutoff to 4796, with the last three using computed bounds. T and U sharpen the last count to reach 4627. U also extends the ninth and tenth thresholds. J extends the logarithmic range. G gives the finite evaluation and comparison with parity. F, L, N and R treat shorter ranges. O proves the tenth formula independently of any numerical tests at higher ranks. S gives additional explicit consequences. The quoted background is identified locally. All references to Koch are to the supplied v4 of KOCH.tex, Zenodo 25134963, CC BY 4.0, unrefereed. The proof develops the approach in the supplied unrefereed REGIME.md with new quantitative arguments.

## A. Removing charges at the root

Write \(b=m-1, k=m-2, B=\binom b2, q=n-b\).
**QUOTED** from Bennet Luis Koch, *Subgraphs of minimum degree two and Erdős problem 614*, v4, Zenodo 25134963, CC BY 4.0 (supplied KOCH.tex, unrefereed), §The square-root transition, Expansion, and REGIME.md §2. The complement problem maximises edges avoiding a set of order m of induced minimum degree two (a core). A root in a connected simple graph of order q+1, rank \(r=e-v+1\), with incident ends labelled in \([b]\), can be expanded to a b-clique with the charged edges omitted, giving \(B+q+r-c\) edges, where c counts distinct charged pairs. Here for \(k\ge7\) require girth at least k, no root k-cycle, no nonroot m-cycle, unequal labels on root m-cycles. Charge each unordered unequal label pair on root \((m-1)\)-cycles. These conditions with c=0 characterize the contracted full-clique constructions (components may be joined by bridges). In particular the resulting graphs avoid m. The alternatives for a compressed forbidden set with at most two clique vertices reduce to a single simple cycle, since two cycles require at least \(\lceil3k/2\rceil-1>m\) vertices even in the theta case.

**PROVED.** For each charged pair select one of its labels. For each distinct selected label make a separate path of two edges from the root, moving *all* its incidences to the far end. This preserves rank, uses at most 2c vertices and preserves simplicity. Label each new path at the old root by its selected label. Cut a simple cycle visiting this tree at its visits to the tree (including the old root). Each nonempty excursion outside the tree, with both its ends identified at the old root, is one original simple root cycle. Indeed its interior is a simple path and its two boundary edges are distinct, with different exterior neighbours by original simplicity. Two excursions already cost at least \(2(k+1)>m\). With just one excursion the return uses the unique tree path. The length increases by at least two for different tree endpoints. At a common new endpoint the original labels were equal, so length m was impossible and length m-1 is legal away from the root. At the old root a remaining unequal m-1 pair would have been charged and moved. Thus all zero-charge tests hold.

**PROVED, deletion bound.** In a connected graph of order at most U, girth at least g, positive rank, we can lower the rank by one and free at least \(t-1\) vertices, preserving a specified root and retaining only old cycles with their old labels, provided
\[
 h=\lfloor(g-1)/2\rfloor,\qquad 2^{\lfloor(h-1)/(2(t-1))\rfloor}>U,\qquad t\ge2.
\]
In fact in the ordinary leaf-pruned graph there is a maximal degree-two path (between branches, allowing a loop) of length at least \(2t-1\), or the graph is a single cycle of length at least that much. Otherwise starting from a branch, forward exploration to depth h has at least the displayed number of leaves by binary branching at gaps at most \(2(t-1)\). Paths are simple and endpoints unique, since a closest repeat, or the first divergence and next meeting, gives a simple cycle of length at most 2h. Keep a possible tail to the root, marking the root or its contact in the pruned graph. Split the long path at the mark if internal and use the longer piece (base a single cycle at the mark). Delete this piece with interiors only. Losing l edges and l-1 vertices lowers e-v by one. For a deleted bridge path, reconnect by a new bridge between its old ends, then delete a nonbridge elsewhere to achieve the stated drop. The bridge connects distinct components and cannot introduce a cycle. A loop retains its base. If no root is required, the same proof uses exponent \(\lfloor(h-1)/(t-1)\rfloor\) and needs length t.

Consequently if the bound holds for \(g=k,t=3,U=q+1+2c\), any positive score r-c can be achieved with a full clique, by c deletions after moving labels and padding by leaves. New bridges at the root can be labelled arbitrarily. The reverse comparison uses zero charge.

## B. Dense core lemma

**PROVED.** Assume \(m\ge450,\ b\le n\le2m^2\), and H avoids m, has \(B+q+j\) edges, \(j>0\), and beats parity \(P=\lfloor(3n-3-[m\text{ odd}])/2\rfloor\). If any set of fewer than m vertices has edges minus order at least \(.26m^2\), then a full-clique complement achieves at least as many edges. So far we need no logarithmic-order realization theorem.

**QUOTED** (Alon, Hoory and Linial, *The Moore bound for irregular graphs*, Graphs Combin. 18 (2002), 53–57, as used in KOCH.tex §Realising orders). For girth \(>2h\), integer \(h\ge1\), on u vertices the mean degree is at most \(1+u^{1/h}\) (the weaker form suffices here).

**PROVED.** Peel vertices of degree at most one from the set, then choose a core S below m maximizing edges minus order, breaking ties by larger order. Put \(a=b-|S|,\ L=B-e(S)-a\), so \(L\le .24m^2\), and the missing edges p inside S number at most L. Contract S to z, deleting internal edges. The contraction is simple by maximality or avoidance and has order \(u=q+a+1\le n\) and edges \(u-1+j+L\). Direct subtraction gives
\[
 P-B-q=\lfloor(q-D)/2\rfloor,\qquad D=k^2-2k+[m\text{ odd}],
 \qquad n\le m^2+2j.
\]
Thus if the contraction has mean degree at most \(2+2\rho,\ \rho<1/2\), then \(L\le1+\rho m^2\).

Adapt the credited removals of NINTH_astra.md, Reduction, using the following stronger stopping test. A cycle with \(\ell\) vertices outside z cannot have \(\ell<m-|S|\), by adjoining them to S (at least \(\ell\) edges gained). Otherwise try shrinking S to \(m-\ell\), retaining the at most two attachment marks and crediting one degree for each occurrence. This would give the forbidden core. At a stuck size i every unmarked vertex must have a neighbour of credited degree two. Hence at least \((i-2)/2\) vertices are tight. The others span at most \(\binom{(i+2)/2}2\) edges and those touching tight vertices number at most 2i. Thus \(p\ge3i^2/8-2.75i\).

Here each row with \(L/m^2\le x\) gives girth \(>\alpha m\), then \(L/m^2<y\).

| x | \(\alpha\) | y |
|---|---|---|
| .24 | .18 | .20 |
| .20 | .25 | .14 |
| .14 | .36 | .09 |
| .09 | .48 | .067 |
| .067 | .54 | .06 |

Indeed \(3(1-\alpha)^2/8-2.75(1-\alpha)/450>x\), ruling out a stuck i above \((1-\alpha)m\). And
\[
 450^{-2}+\tfrac12((2\cdot450^2)^{1/(225\alpha-1.5)}-1)<y
\]
by direct substitution, bounding the Moore estimate with \(h=\lfloor\alpha m/2\rfloor\) since the expression decreases with m.

### The part of high minimum degree

Delete vertices from S of current degree below \(m/2+2\) until none remain. The remaining Q has \(d=b-|Q|<.16m\). Indeed after reaching deficit d the original L is at least
\[
 B-\binom{b-d}2-d(m/2+2)=d(m/2-3.5-d/2)
\]
since a missing vertex costs only one in the subtraction defining L. This exceeds \(.06m^2\) at \(d=\lceil.16m\rceil\). If the original a already reached this value, the bound there holds by treating a absent vertices as placeholders costing one each, inserting them last in rebuilding to b. Enlarge Q greedily with vertices meeting the same degree requirement, updating d. Avoidance stops us below m.

Inside Q we can choose any order from 3 to \(|Q|\), containing at most two prescribed vertices and supporting all the selected vertices when each prescribed vertex has a degree credit. The same holds with no prescription or credit. For two distinct prescribed vertices begin with those and a common neighbour. Their credits suffice even if the two are nonadjacent. For just one prescription (or none), start with a triangle through that vertex (or any vertex), by taking a neighbour and then a common neighbour. Here every pair has common neighbours by the minimum degree. From any t selected vertices with \(3\le t\le m/2\), at least \(t(m/2+3-t)>m-t\) edges leave them by concavity and the endpoint inequalities. Beyond this size every remaining vertex has at least two neighbours selected.

Take a largest A of at most d vertices outside Q supported relative to Q (each has two neighbours in \(Q\cup A\)). Set \(T=Q\cup A\), redefine \(a=b-|T|,\ L=B-e(T)-a\) and contract T instead. As before this gives a simple contraction of order \(q+a+1\) with \(u-1+j+L\) edges, using maximality of A or avoidance. Since each vertex outside Q has fewer than \(m/2+2\) neighbours there,
\[
 L\ge d(|Q|-m/2-2)=d(m/2-3-d).
\]
Indeed cross edges to A together with the a allowance cost at most \(d(m/2+2)\) and internal edges of A cost at most \(\binom d2\).

For a cycle with \(\ell\) exterior vertices we have \(\ell>a\) by maximality. If \(\ell\le d\), adjoin all its exterior vertices to T and remove \(\ell-a-1\) vertices from Q. Protect two witnesses per member of A where needed and the at most two cycle attachments, leaving ample choices since \(|Q|>3d+2\). The degree condition in Q survives, a contradiction. For \(\ell>d\) an exterior cycle of length through \(m-3\) can be completed from Q. On a root cycle, start from each attachment in A and follow one path within A until an edge to Q, a repeat, or contact with the other trace, counting the cycle incidence as the first edge. Use no immediate reversal. More explicitly, process the first trace until Q or a repeat, then skip the second if already covered. This is possible by support, takes at most d vertices in total and prescribes at most two vertices of Q including direct attachments. A closing edge to an earlier vertex supports the path even with a stem. The exterior vertices plus traces can now be completed from Q whenever \(\ell\le m-3-d\). Thus the girth off z is at least k, with no exterior m-cycle by avoidance, and root cycles have length at least \(m-1-d\).

### Paying for the deficit

If \(d=0\), root m-cycles have unequal labels by avoidance, and each charged pair must be missing inside T. Join components by bridges. The rank is at least \(j+L\), charge at most L. Apply A with \(U=3m^2,t=3\), which satisfies the bound already at 450 and thereafter (linear exponent against logarithmic growth).

For \(d\ge1\) the girth is \(>.83m\), so Moore gives \(\rho<.037\) using \(h=\lfloor.415m\rfloor\) and order at most \(2m^2\). Hence \(j\le1+.037n\) and \(n<1.09m^2\). Join components by bridges and prune all leaves. If z survives, from each incident edge continue without reversal for \(\lfloor(m-2-d)/2\rfloor\) steps including the first. All portions outside z are disjoint simple paths by girth. Thus its degree is at most \(2.7m\), at most \(2.25m\) if \(d=1\). Use zero if absent. Subdivide each incidence at z by \(\lceil(d+2)/2\rceil\) extra vertices. All root cycles now have length at least \(m+1\). Order stays below \(2m^2\).

Apply A without a root, \(U=2m^2,g=k,t=12\). Indeed \(((m-4)/2-1)/11-1>\log(2m^2)\) at 450 and thereafter. Delete down to rank j, saving at least 11L vertices. This covers the entire subdivision cost and \(a+1\), since for \(d=1\),
\(11(m/2-4)>4.5m+2\), and for \(d\ge2\),
\(11d(.34m-3)>2.7md+d+1\).
The result has girth at least k and no m-cycle. Attach by a bridge to the clique and pad by leaves. For y exterior vertices before padding, the edge count is \(B+(y-1+j)+1+(q-y)=B+q+j\), as required.

## C. Sampling options, including high degrees

**PROVED.** Under B's hypotheses suppose no full clique can match H. Put \(l=\log(2m^2)\). Every set below m spans fewer than \(.07m^2\) edges, and fewer than \(.04m^2\) for \(m\ge700\).

Begin with an upper bound \(Dm^2\) on edges minus order of any set below m. By B we may start with \(D=.26\). For positive c put \(h=2\lceil cl\rceil,\ T=3h/2,\ \rho=(2^{1/c}-1)/2\). Suppose \(h\ge48\) and
\[
 D+\rho+12/m<1/2.
\]
Then no core below m has T independently removable vertices (each vertex has two neighbours in the permanent remainder).

Indeed set aside these T options. Maximize the permanent core below m in the graph omitting them, keeping its original permanent vertices. Restoring all the options gives a core X still below m since they fill every intervening size. The exterior has girth \(>h\), else add a cycle to the permanent core, whose order is less than \(m-T\).

In the contraction of X, let Y be the exterior vertices covered by cycles through the root of length at most h, including double edges. Restore a random \(h/2\) of the options to the permanent part. Each vertex of Y keeps one fixed witnessing cycle with probability at least
\[
 (h/2)(h/2-1)/(T(T-1))>1/10
\]
for \(h\ge30\), the only case used. All such surviving cycles together cover fewer than m exterior vertices. Indeed adjoin their exterior parts successively to the restored core, retaining the h unused options. On reaching size \(m-h\) or greater for the first time we have at most m vertices and can fill exactly. Thus \(|Y|<10m\).

Adjoin all exterior vertices with two or more neighbours in X to X itself. This gives a set below m, by adding one at a time. The edges in X plus **all** cross edges from X to Y therefore number at most \(Dm^2+m+10m\). Discard these edges when contracting X. What remains is simple of girth \(>h\), since any short cycle through the root lost its attachments. Moore now gives
\[
 B-b+j\le Dm^2+11m+1+\rho n
 \le Dm^2+11m+1+\rho(m^2+2j).
\]
For precision the 11m term here can be replaced by 10m by retaining the order subtraction. Indeed the enlarged set has order at most \(|X|+|Y_{\rm multi}|\), the remaining cross edges cost at most \(|Y|-|Y_{\rm multi}|\), and contraction saves \(|X|-1\) vertices. Since \(B-b=(m-1)(m-4)/2\), use also \(n\le D_{\rm par}+b+2j\) with \(D_{\rm par}=k^2-2k+[m\text{ odd}]\), or the following slack in the probability estimate. For \(h\ge 48\) the inverse survival probability is at most 9.3. Thus \(9.3+2.5<12\), giving the contradiction in the applications below.

A subgraph of minimum degree at least 14 and order v below m allows at least \(.62v\) independent removals. Choose a permanent part randomly with probability .35 per vertex, then supply two permanent neighbours wherever deficient. Expected final size is at most
\(v(.35+(2\cdot.65+14\cdot.35).65^{13})<.38v\).
Peeling degree at most 13 inside any set below m now bounds its edges by
\[
 13m+(1.62T)^2/2.
\]
Use first \(c=2\), giving fewer than \(.116m^2\) edges. Then take \(D=.116,c=1.35\), giving fewer than \(.07m^2\), and fewer than \(.04m^2\) at 700 and above. These inequalities follow on inserting \(T\le3cl+3\) at the left endpoints since \((3cl+3)/m\) decreases. Both steps have \(h\ge48\). Here the sampling step matters because a single option might have very high global degree.

## D. Finding options by maximizing a surplus

**PROVED.** Write \(N=\max(m^2,n)\), \(L=\log\max(2m^2,n)\). For this section assume
\[
 m\ge55000,\qquad L\le\sqrt{m/50}.
\]
Take a counterexample H to the maximum of parity and the full-clique construction, with n least for fixed m and one edge more than this maximum. Minimum degree is at least two by leaf padding and the increments of P. There are no counterexamples at \(n\le b\). We have
\[
 n+.5N-3m\le e(H)\le n+.501N.
\]
The lower bound uses both constructions. For the upper use Moore on the full-clique contraction at \(h=\lfloor(k-1)/2\rfloor\), giving rank at most \(1+.0009(q+1)\), by \(L/h<.001\!3\) (or directly \(2^{L/h}<1.0018\)). In particular there are at most 11 heavy vertices of degree greater than \(.09N\), by summing degree minus two.

Every set of order below m spans at most \(.001N\) edges. For \(n\le2m^2\) use the first iteration of C. For larger n apply that same sampling argument with \(l=L,c=2\) and the trivial initial small-set bound \(\binom m2\le n/4\). The resulting edge upper bound \(n+n/4+11m+1+.208n\) contradicts parity. Thus again \(13m+(1.62(6L+3))^2/2<.001N\) bounds all small sets.

We claim that no light (nonheavy) vertex x is optional on a core of size at most \(100L+700\), meaning x lies outside it and has two neighbours in it. Suppose otherwise. Start with that permanent core S and set aside x. We will reserve independent units of size one or two each supported on S or its permanent enlargements. Write
\[
 h=2\lceil1.21L\rceil,\quad d=\lceil2.12L\rceil+5 .
\]
While fewer than h vertices are reserved, omit all reserved vertices and maximize over exterior subsets M
\[
 e(S\cup M)-e(S)-1.39|M|.
\]
The maximum is greater than \(.01N\). Indeed previously reserved vertices other than x will cost at most \(4N/m\) each in the graph retained when chosen (as detailed below), so taking all available vertices gives at least
\[
 .11N-3m-.09N-.001N-4hN/m>.01N.
\]
In particular \(|S\cup M|\ge m\). We may need \(|M|\ge m\) to find a cheap vertex. If smaller, partition \(S\cup M\) into at most five groups of order at most \(\lfloor(m-1)/2\rfloor\). Each union of two groups has fewer than m vertices, so total edges are at most \(.01N\), impossible. Here and below previous choices are justified inductively.

Work in \(S\cup M\), calling degrees there current degrees. Every subset of M has at least 1.39 times its order incident edges by maximality. In particular the minimum current degree on M is at least two.

* If M has degree-two vertices choose a maximal string of consecutive ones. It has size one or two by the incident inequality on three vertices. No pure cycle can occur. Removing the string leaves minimum degree at least two on the remaining exterior, since in the case of a pair returning to a common cubic vertex in M the triangle would have only four incident edges. We need to support just the two ends outside the string.
* Otherwise choose a vertex in M of minimum current degree as a singleton. This degree is at most \(2e(H)/m\le 4N/m\). Removal leaves minimum degree at least two on the remaining exterior, with at most three new vertices of degree two. Again we need to support only two neighbours.

In the string case current degrees alone do not bound costs in H. However no current vertex of M has edges to omitted unreserved vertices other than those outside \(S\cup M\), and these need separate accounting. The following convention resolves this issue for **both** cases. At every stage restrict the working graph permanently to \(S\cup M\) when M is chosen. The discarded vertices together with all their incident edges in the current graph cost at most 1.39 per vertex by comparison with taking the whole available exterior. Thus they cannot decrease the running global surplus over 1.39 per vertex. All future costs are measured in the retained graph. In particular the preceding surplus inequality still applies, with the same small-set deduction \(e(S)\le.001N\). The original graph bounds the sum of degrees in any retained graph. This convention also applies at final saturation.

To support either end outside S after the removal, explore from it separately along two distinct starting edges, stopping on contact with S, return to the start or a collision (no immediate reversal). In the second case of the list, branching is binary except at at most three vertices, so each start stops by depth d. In the first case a collision-free exploration with v vertices past the initial vertex, through some depth, has at least \(.39v-.61\) edges going on to the next level or a stop. Indeed in the graph after removing the string, incident edges of those v vertices number at least \(1.39v-.61\), by including the string in the original incident inequality and subtracting its two or three incident edges. Only v tree edges including the initial one have been used. The frontier is always at least one by minimum degree. Once \(v\ge3\), the quantity \(v-2\) grows by a factor at least 1.39 at each collision-free step. Since \(2.12\log(1.39)>1\), depth d suffices. Keep the two tree paths and the collision edge, or the single path to S. At most \(2d+1\) vertices suffice per start, supporting all but possibly the starting vertex, which has both starts in the union. Thus enlarge S permanently by at most \(8d+4\) vertices and reserve the chosen unit. Its supporting vertices are permanent, regardless of subsequent choices.

This process fits because
\[
 100L+700+h(8d+4)+h+1 < m .
\]
Indeed insert \(L\le\sqrt{m/50}\), \(h\le2.42L+2,\ d\le2.12L+6\) and check at 55000, after which the ratio decreases. The reserved units now fill all sizes through h since x is a singleton. Maximize S below m by taking a permanent superset core in the last working graph omitting the units. Then \(|S|<m-h\). Its contraction is simple of girth greater than h since any shorter increment could be added. Moore gives edge count at most \(1.39\) times the order there since \(2^{1/1.21}<1.78\). But the retained surplus after deducting \(e(S)\) still exceeds \(.01N\) by the same estimate (allow \(h+1\) in place of h), impossible. This proves the claim.

## E. No light option forces parity

**QUOTED** (REGIME.md §§4.3–4.4, supplied unrefereed proof). Relative to a protected set T, peel vertices of degree at most one and adjacent pairs of degree-two vertices, all outside T. If any exterior survives there is a supported exterior subset and an optional exterior vertex, each support being relative to T. Specifically after deleting the candidate one needs to support at most two neighbours, with outside minimum degree at least two and at most five consecutive outside degree-two vertices on any simple path. When peeling exhausts everything with empty T, a graph containing a cycle and beating P must have m odd and consist in reverse deletion order of a triangle and successive supported pairs, hence realizes m for \(n\ge m\). Also, for a fixed protected vertex t, a shortest nonreversing path from t with given first exterior vertex, through distinct exterior vertices until an edge back to T or to an earlier exterior vertex, adds exactly \(s+1\) edges when s exterior vertices are used, provided no exterior vertex has two neighbours in T. These are the finite observations there, without any asymptotic estimates.

**PROVED.** The relative witness in the first observation needs at most \(16L+110\) vertices including the option. Indeed the original degree-two vertices were independent and at most three new ones arose. Hence among r internal vertices along a collision-free path at most \(3+(r+1)/2\) have degree two. Each start stops within \(\lceil2L\rceil+10\) steps, using at most twice this plus one vertices as in D. The four starts suffice. Thus for every core T of size at most 2600 containing all heavy vertices, peeling exhausts the exterior by D. Consequently
\[
 e(T)-1.5|T|\ge e(H)-1.5n>-2 .
\]
With no heavy vertices we could take empty T, contrary to the quoted triangle conclusion. There is a cycle by minimum degree.

For any heavy t and any T containing it, at most \(n/a\) exterior neighbours fail to start one of the paths described above with at most \(2a\) exterior vertices. **QUOTED** from the failed-start argument of REGIME §4.4, using minimum degree two and disjoint a-vertex initial paths for failures. Apply with \(T=\{t\},a=12\). Two successes per heavy vertex exist since \(.09N-n/12>2\). Together they support t and all included vertices. Union gives a core \(T_0\) containing all heavy vertices, of size at most \(11(1+48)=539\). Any induced subgraph inside it of minimum degree three contains only heavy vertices, since any of its vertices would be optional on the others. By peeling degree at most two,
\(e(T_0)\le2|T_0|+55\).

Starting at \(T_0\) fix one heavy t and consider successes for \(a=40\). While any shortest success for its prescribed start has s at least three, adjoin its exterior. No exterior vertex can have two neighbours in the current T by D. Thus the surplus above 1.5 times order drops by \(s/2-1\ge s/6\). Total added order is less than \(6(539/2+55+2)=1959\), since even one next step of at most 80 keeps us below 2600 and hence subject to the surplus lower bound. At termination there are at least \(.09N-2600-n/40>.064N\) successful starts and all give pairs. Distinct pairs are disjoint, since a partial overlap makes the unshared vertex optional on T plus one pair. At most two starts give each pair. Some fixed set Z of one or two ends (one always t) thus receives at least \(.032N/2500\) pairs; in fact for distinct ends there is only one start per pair, so the sharper pigeonhole bound is \(.064N/2501\), counting the repeated-end class twice. This exceeds \(m/2+16L+110\).

Every set of at most \(16L+110\) vertices supported relative to Z, including the empty set, must give total order with Z of parity opposite to m. Otherwise fill with disjoint pairs avoiding the set; at least two pairs are used, supporting all ends. Hence \(|Z|=1+[m\text{ odd}]\). Relative peeling at Z must exhaust by the two consecutive supported sizes in the witness above. Therefore
\[
 e(H)\le \binom{|Z|}2+1.5(n-|Z|),
\]
giving at most P by integrality. This contradiction proves the maximum formula under D's size conditions.

## F. Early jumps for smaller m

**PROVED.** For \(m\ge450,\ 0\le q\le m^2/24\), the full clique suffices. In a counterexample beating it, C applies since parity is smaller. Peel down to b vertices while deleting degree at most 11. Success would give \(e(H)<.07m^2+11q<B+q\). Thus some subgraph of order \(v\ge m\) has minimum degree at least 12.

Take the least integer p with \(7^p>m+m^2/24\) and choose \(2p\) random vertices in that subgraph as options. With positive probability every vertex retains at least nine other neighbours, since listing twelve per vertex the failure probability is at most
\(v\binom{12}4(2p/v)^4<1\).
In the remaining graph two neighbours per option can be supported with at most \(4p(4p+1)\) vertices altogether. From each neighbour two starts force collisions by depth \(p+1\), since otherwise the last level has at least \(8^p>v\) vertices. Per start the two paths with their collision edge use at most \(2(p+1)-1\) vertices including their common first edge (return to the start is even shorter). Take unions. The size plus \(2p\) is at most m. For both numerical checks p starts at 5 with \(m\ge450\), then 6 with \(m\ge624\); for p at least 7 use \(m>4\cdot7^{(p-1)/2}\), growing faster than the quadratic costs.

Maximize the permanent core below m avoiding the options. The options ensure at least \(2p+1\) more vertices are needed to reach m. Contract as in D. In the simple contraction of order u all but the root still have degree at least nine, hence \(u\ge10\) and mean degree exceeds eight. Its girth is \(>2p\), contradicting Moore.

## G. Evaluating the answer and the switch

**QUOTED** from REGIME.md §§1–2,6 (row criterion and switch arithmetic) and Koch, KOCH.tex §§The square-root transition and Binary recurrence (rooted model and templates). For \(k\ge7\), attaining at least j in a full-clique construction is equivalent to the following finite test \(A_j(q)\) returning one. For each \(1\le v\le2j\), list \(v+j-1\) ordered pairs from \([v]^2\) as undirected multiedges, loops allowed. Require connectivity, positive degree at root 1 and degrees at least three elsewhere. Give edges lengths in \([1,k+3]\) and each root incidence a label in \([1,b]\). Require length sum at most \(q+j\). Test **simple circuits** including loops and parallel pairs, with the following allowed length sums.

| type | sums |
|---|---|
| misses root | \(k,k+1,\ge k+3\) |
| root labels equal | \(k+1,\ge k+3\) |
| root labels different | \(\ge k+2\) |

Return one iff some row passes. The sum of successes over positive ranks is the full-clique saving. Also **QUOTED** from those sections, the two parity constructions attain P (triangles with one common centre for even m, length-three paths sharing two adjacent ends for odd m, one extra leaf as needed). With the maximum formula and successive first clique positions spaced by at least four through a window containing all ranks tested and the comparison positions, the first parity victory and possible isolated tie are given by the arithmetic below. We use the supplied derivation, including its distinction between the two parity positions for each rank.

**PROVED explicit bounds.** For \(m\ge450\) put
\[
 R=\lceil5m\log m\rceil,\quad D=k^2-2k+[m\text{ odd}],\quad
 C(q)=\sum_{j=1}^R A_j(q),\quad
 J=\sum_{j=1}^R A_j(D+2j),\quad q_*=D+2J+1 .
\]
The whole window \(b\le n\le2m^2\) has full-clique rank less than R. Indeed Moore gives rank at most
\(1+m^2((2m^2)^{1/\lfloor(k-1)/2\rfloor}-1)<R\),
using \(2^x-1\le x\) on [0,1]. All comparison positions through \(D+2R+3\) fit. Part A with \(U=2m^2,t=5,g=k\) gives spacing at least four, already at 450 and thereafter. Thus throughout the window whenever the maximum formula has been established from b up to the point under consideration,
\[
 f(n,k)=\binom n2-\max(P,B+q+C(q)),\qquad
 Q_j=\begin{cases}
 \displaystyle\sum_{x=0}^{D+2j}(1-A_j(x)),&j\le J,\\
 D+2j,&j>J .
 \end{cases}
\]
Use the threshold formula for positions in the established range. Even for an initial range ending before comparison positions one only needs the row tests up to that range to detect a jump, by monotonicity. At \(n<b\) the answer is zero. At \(q\le q_*\) the answer is \(F-C(q)\). At \(q_*+1\) parity first wins strictly. Thereafter parity gives the answer, with a last possible clique tie at \(q_*+2\) iff \(A_{J+1}(q_*+2)=1\). Beyond \(2m^2\) in D's range the full clique stays strictly below parity by the rank bound there and A gives the same answer even allowing Koch's charges, since \(c\le B\). Explicitly \(n\ge m^2+11m\log m\) suffices for parity within the proved range. The formulas cover **every** j including 10 and higher. In particular they take finite products or sums on kernels of at most \(2R\) vertices; no efficient runtime at the switch is asserted.

**QUOTED context.** Koch v4 Theorem 11 gives the parity versus charged-root maximum for sufficiently large n with \(C\log n\le m\le n\); Theorem 4 gives parity there for \(n\ge m^2+C'm\log m\). His Theorem 14 and Lemma 15 give the binary algorithm and charged-root answer for \(m\ge65536,\ m\le n\le m^2/256\). We use the explicit-window route of REGIME.md, not an unspecified threshold in these theorems. For the first eight positions use THRESHOLDS.md; **QUOTED** from NINTH_opus.md Theorem 1, the ninth is \(4k-8\) with saving nine there for \(k\ge738\).

## H. Larger steps along paths

**PROVED.** D–E's conclusion holds also for \(17000\le m\le 55000\) when \(L\le30\). We need only the portion where this logarithmic restriction holds; the rest of this interval will be covered below. Use D with the following replacements. For now take \(17000\le m\le 22000\), so \(L\le30\) includes the entire quadratic window.

Take the light threshold \(.08N\), at most 12 heavy vertices. Replace \(1.39\) by \(1.34\), \(h=82,d=76\). The growth check for d uses \(2.37\log 1.34>1\) (at depth 3 we already have at least three vertices), and Moore uses \(1+2^{30/41}<2.68\). The contraction rank estimate in D uses \(L/\lfloor(k-1)/2\rfloor\) which here can exceed .0013. Use instead \(e(H)\le n+.502N\) from \(2^{30/8498}<1.003\). This still gives the heavy count and the bound \(1.004N\) on the sum of degree minus two. The small-set bound \(.001N\) still holds. Assume a light option on a core of size at most \(16L+1400\).

Let \(\lambda=.034N/h\). Always reserve a unit of t vertices only at degree sum at most \(\lambda t\) in the current graph, except for the original x. Reserve until the total r reaches h, never exceeding \(2h\). Thus the surplus is at least \((.16-.08-.068-.001)N-3m>.01N\) after the small-set deduction. As in D, restrict permanently to the maximizer together with S, using the surplus to justify \(|M|\ge m\). Until \(r\ge12\) follow D exactly (at most 11 steps). String deletion still works since \(3(1.34)>4\), and the degree cap holds since \(4N/m\le\lambda\). For string growth one can use \(v-2\) as before since \(.34\cdot2>.66\).

Thereafter when a contraction at S has a double edge or cycle using at most \(r+1\) exterior vertices, try its exterior as a unit. This includes cycles missing the root. If over the degree budget adjoin those vertices permanently to S instead. Such permanent enlargements cost at most
\[
 1.004N/(\lambda-2) < 1.01h/.034
\]
vertices in total, by summing original degrees minus two over disjoint charged sets. With a successful reservation, all integer increments through the new total are available, since each unit is supported relative to the permanent core and has size at most \(r+1\).

### Making a unit when no such cycle exists

The contraction now has girth \(g\ge r+2\). We make a path with t internal vertices, where
\[
 w=\min\{r-7,\lfloor(r+1)/2\rfloor\},\qquad w-2\le t\le w.
\]
Its ends must be branch vertices (degree at least three) or the root. All internal vertices are exterior and have degree at most \(\lambda\). Consecutive degree-two exterior runs have size at most two by the incident inequality.

If all exterior degrees are at most \(\lambda\), use a shortest cycle, which has length at most h. Indeed the surplus inequality applied after restricting gives \(e(S\cup M)-e(S)>1.34|M|+.01N\); use Moore. On this cycle begin at the root if present, otherwise at a branch (a pure degree-two component violates the incident inequality). Take the last branch at distance at most \(w+1\) along it. The complementary arc already gives the ends one neighbour each and will be included permanently, except for any vertex already present.

Otherwise take an exterior vertex y of degree \(>\lambda\). Support it first by a relative core of size at most \(4d+2\) using D's two explorations before any removal (the incident bound is stronger then). From y follow paths up to depth w. They form a tree by girth, with each starting edge extendible to that depth unless it meets the root. Exclude directions hitting the root, that support outside y, or any other vertex of degree \(>\lambda\). At most \(1+4d+2+1.004N/(\lambda-2)<\lambda\) directions are excluded. Continue one remaining direction one more step and stop at the last branch or root through step \(w+1\). The path is simple by girth. Only the interior must avoid the support and high vertices. We have supported y permanently and need two starts at the other end, unless it is the root.

We justify the two remaining starts in either case. Suppress all exterior degree-two vertices, keeping the root. Delete the path interior, meaning its internal branches and **all** suppressed edges incident to those branches, as well as the path itself. Work on the remaining kernel with lengths at most three. Each exterior branch loses at most one incidence. More precisely two lost incidences at surviving branches joined by a simple surviving kernel path of s steps give
\[
 r+2\le 3s+6+t-1 .
\]
Indeed each lost incidence leads along at most three original edges to a deleted internal branch on the chosen path. The joining portion of the chosen path has length at most \(t-1\). Together with the surviving path this gives one simple cycle: interiors of distinct suppressed edges are disjoint, the deleted portion avoids surviving branches, and a common deleted end uses a zero-length joining portion. A common surviving end takes \(s=0\) and the two lost edges are distinct. Here \(t\ge3\), so there is an internal branch unless the path were a single suppressed edge of length at least four. Thus the displayed inequality excludes two losses at one branch and places newly bivalent branches at distance at least
\[
 a=\lceil(r-t-3)/3\rceil\ge2
\]
in surviving kernel steps. The complementary arc in the first case remains, since it was the rest of a simple cycle.

Consequently any prescribed start stops within
\[
 D_a=3\big(30+\lfloor30/(a-1)\rfloor+4\big)
\]
original steps. Indeed in \(s=30+\lfloor30/(a-1)\rfloor+4\) kernel steps without a stop, at most \(1+\lfloor(s-2)/a\rfloor\) internal vertices can be bivalent. There are more than 30 binary branchings, impossible. Use the two starts promised above, one at each end off the complementary arc in the first case (skip the root), or two distinct starts at the far end in the second. They may meet; the union of their supports still works. Thus at most \(4d+4+4D_a\) permanent vertices suffice per path reservation, counting also the arc or the support of y. No supporting path uses a reserved internal vertex.

The successive lower bounds on r before these path steps are
\(12,15,21,30,43,63,93\), from \(r\mapsto r+w-2\). So at most six steps occur, with respective a at least \(2,2,3,4,6,10\). All reservations and supports together fit since
\[
 16\cdot30+1400+11(8d+4)+1.01h/.034+2h+
 \sum_{a\in(2,2,3,4,6,10)}(4d+4+4D_a)<16700 .
\]
This also justifies every intermediate size premise. Saturate at the end exactly as in D, impossible by Moore. It remains to check E with this smaller initial allowance.

## I. Supporting all the heavy vertices simultaneously

**PROVED.** In H we may run E's proof with the following improvement. Let Z be the set of all heavy vertices. If empty use the empty peeling case. For each \(t\in Z\), let \(a_t\) be the least positive integer a giving two successful starts relative to Z with at most \(2a\) exterior vertices per path. This exists by the failed-start bound. All but at most one exterior start at t admit simple paths of \(a_t-1\) exterior vertices failing to return or collide. For positive such lengths these paths can be chosen arbitrarily and are disjoint over **all** the heavy vertices. Indeed at a first intersection minimizing index sum, concatenate prefixes. For the larger parameter a this supplies a success through at most \(2(a-1)\) exterior vertices, including when both starts have the same heavy end. No immediate reversal is used. Hence
\[
 \sum_t (a_t-1)(.08N-13)\le n.
\]
The union of the two successes for each t together with Z is therefore a core \(T_0\) of size at most \(12+4(12+13)=112\). It spans at most \(2|T_0|+66\) edges by the same degree-three argument. The total additions in E are less than \(6(56+66+2)=744\), so even a trial step stays within 1000. This leaves room for the relative witness of size \(16L+110\) within H's allowance. At the end there are more than \(.054N\) successful starts for parameter 40. Some fixed end class has at least \(.054N/1001>m/2+16L+110\) distinct pairs. The same parity contradiction follows.

**PROVED, joining the ranges.** For \(18500\le m\le55000,\ L\le33\) use H–I replacing the numerical bounds \(30,76,82\) on L,d,h with \(33,83,90\) respectively, including 33 in the expression for \(D_a\). The same six steps suffice since \(93>90\). The size sum is below 18100, \(2^{33/45}<1.68\), and \(2^{33/9248}<1.003\). The same estimates for \(\lambda\), surplus, small-set edges and the 1001 end classes hold with the new left endpoint. This overlaps H's range, since \(2\cdot18500^2<2^{30}\). Thus the full switch is covered for \(m\ge17000\).

## J. An explicit linear logarithmic condition

**PROVED.** The maximum formula also holds whenever \(m\ge 2^{48}\log n,\ n\ge m\ge 55000\). Thus the large-n conclusion is not limited to the quadratic window or D's square of a logarithm. The constant here is intentionally conservative. We use Koch's walk argument and make its estimates explicit, replacing his asymptotic bound on the bad edges by a smaller-order induction.

Fix m and induct on n. Part D covers \(m\ge50(\log n)^2\), since \(50\log^2(2m^2)\le m\) for \(m\ge55000\). In the remaining case put \(l=\log n,\ R=\lceil64l\rceil,\ d=\lceil128\log R\rceil,\ g=\lceil10^5d\log R\rceil\). Then
\[
 l>2^{48}/50,\quad R>2^{48},\quad 2^{41}R<m< R^2,\quad
 g\le 1.3\cdot10^7\log^2 R,\quad 1000g^2 < m,\quad n>R^{300}.
\]
These follow by substitution at the lower endpoints and monotonicity of \(\log^4 R/R\). The full clique is below parity by Moore (\(k\ge m-2\), mean degree in contraction below 2.01). Its equality with the charged maximum follows from A with \(t=3,U=n+2B\). A counterexample has minimum degree two with independent degree-two vertices, since deleting a vertex of degree at most one or an adjacent degree-two pair costs at most one or three edges respectively, and parity is already the maximum at both preceding orders by induction and Moore.

**QUOTED** from Koch, KOCH.tex, Lemmas 9 and 10 and the finite selection observation preceding them.
* In an n-vertex graph of minimum degree two with independent degree-two vertices, if u vertices lie on cycles of order at most L and \(D\ge10\), at least \(u/(100(L+4))-n2^{10-D/6}\) vertices are optional at cost \(s=100(D+L)\). Among q such options one may select at least \(q/(2s+1)\) with bases avoiding all selected vertices.
* On a loopless multigraph of minimum degree at least three, give positive lengths to edges and real marks to vertices. Start a nonbacktracking walk on a uniform directed edge with uniform forward choices, of independent uniform length in steps from 1 through R. If Z is the sum of the two endpoint marks plus metric length minus one then \(\sum_j\Pr(Z=j)^2\le4/R\).

**PROVED.** If \(u\ge n/R^{100}\) vertices are on cycles of order at most \(2g\), take a list of those cycles until their union first reaches m. It uses at most \(m+2g\) vertices. Lemma 9 with \(D=\lceil3000\log R\rceil,L=2g\) gives at least \(n/R^{103}\) options before excluding that union; hence at least \(2g\) independent ones outside it since \(s\le300g\). Their bases and options together have size below m. Adjoin the cycles successively to the bases, filling the final gap with options. This is forbidden.

Otherwise suppress the independent degree-two vertices, retaining lengths one and two. The kernel is loopless with v vertices and \(b'\ge\max(1.5v,.6n)\) edges. Call edges on circuits of at most g steps bad. Their number is at most the number of original edges induced by the u short-cycle vertices. By induction this is at most \(m^2+2u\), using the trivial bound up to b and Moore for the clique term thereafter. This is the only place where the short-cycle edge estimate is needed. Thus the bad fraction \(\beta<R^{-98}\).

**QUOTED** from KOCH.tex, §Realising orders above a logarithm, Orders through \((\log N)^3\) and Contacts. For a maximal packing of vertex-disjoint clean (all edges nonbad) cycles of at most R steps with vertex union V, the following finite estimates are used. At most \(1.05v\) clean edges avoid V (Moore with \(\lfloor R/2\rfloor\)); when at least a quarter of all edges touch V, the stationary probability p of departing V off the designated cycle is at least \(1/24\). A uniform walk length from 1 to R has departure and reverse departure at opposite ends with probability at least \(((pR)^2-pR)/(2R^2)\), by counting departure–later arrival pairs. A specified endpoint after d clean steps costs at most \(2^{-d}\) when \(2d<g\), by uniqueness. For a designated cycle of length t, if a exits admit a clean first return within d steps, \(a\le t^2\); one such return per exit together with the cycle has order \(w\le t+da\), minimum degree two and degree surplus (sum of degree minus two) at least a.

**PROVED numerical application.** Here the quarter condition holds since \(1.05v\le.7b'\). The stationary vertex masses are at most \(2^{-d}+d\beta<R^{-90}\), so \(|V|\ge R^{90}/24\). The two-end probability exceeds \(1/1200\). Bad edges cost at most \(R\beta\). Repeats, or returns to the designated cycle at either end at distance at least d from that end, on clean walks cost at most \(4(R+1)^2 2^{-d}\) by exposing targets before the last d steps and using reversal; a repeat earlier than d is impossible. For early returns the union in the preceding estimate has \(w\le R^3\) and girth above g, so Moore gives
\(a\le w(2^{3\log R/\lfloor g/2\rfloor}-1)\le w/(100d)\),
hence \(a\le t/(99d)\). Summing and using \(2b'\ge3v\), both ends together cost at most \(2/(99d)\). Also discard lengths below \(2d\) at cost at most \(2d/R\). The remaining mass exceeds \(\eta=1/2000\). Each walk now gives two distinct disjoint designated cycles joined by a simple path with no internal contact to either cycle. Expansion along the separate subdivided edges gives a core of order Z for the marks equal to expanded designated cycle sizes on V and zero elsewhere.

Let A consist of the orders in \([1,6R]\) with remaining mass at least \(\eta/(12R)\) apiece. Together they carry at least \(\eta/2\); Lemma 10 and Cauchy–Schwarz give \(|A|\ge R/(64\cdot10^6)\). Each can avoid any \(R^5\) original vertices: block their kernel representatives (both ends of a suppressed edge if necessary) and every designated cycle touched by those representatives. At most \(2(R+1)R^5\) vertices are blocked, costing at most \(2(R+1)^2R^5R^{-90}<\eta/(12R)\).

**QUOTED** (Kneser's addition theorem, M. DeVos, *A short proof of Kneser's addition theorem for abelian groups*, arXiv:1303.3539, as in KOCH.tex, Filling). For finite nonempty sets X,Y in a finite abelian group and the stabilizer K of their sumset, \(|X+Y|\ge|X+K|+|Y+K|-|K|\).

**PROVED.** Modulo \(a=\min A\), the image B' contains zero and has size at least \(a/(768\cdot10^6)\) by division by \(\lceil6R/a\rceil\le12R/a\). The subgroup generated has index \(d_0\le768\cdot10^6\). By the quoted inequality each addition of B' increases size by at least \(|B'|/2\) until the subgroup is reached, since B' meets at least two cosets of the new stabilizer unless already full in the subgroup. Thus at most \(2\cdot10^9\) summands suffice. By Lemma 9 with \(L=2R,D=\lceil20l\rceil\), using V, there are at least \(10^9\) independent options at cost \(300R\). Take bases for \(d_0-1\) of them and use some of the options to leave a remainder divisible by \(d_0\). Correct it modulo a with at most \(2\cdot10^9\) members of A. The total cost so far is below \(2^{41}R<m\), including the chosen summands. Fill with copies of a, realizing all summands disjointly by the avoidance bound since \(m<R^2\). This proves the contradiction and completes the induction.

## K. A recurrence for support sizes

**PROVED with COMPUTED bounds.** We sharpen H–I by paying for what can coexist at each step. Each row gives a lower bound on m and an upper bound U on \(L=\log\max(2m^2,n)\). \(B_0\) controls the degree cutoff. The last column bounds total vertices used before final saturation, including reservations. **COMPUTED** by python3 -I work/padding.py with output work/padding.out, in integer arithmetic.

| m at least | U | \(B_0\) | h | D | \(d_y\) | \(f_1\) | total |
|---|---|---|---|---|---|---|---|
|11000|28|1580|76|72|31|7911|10943|
|11500|29|1660|80|74|32|8159|11296|
|12000|30|1750|82|77|32|8435|11683|

Here \(f_r\) denotes cost in this recurrence only.

**PROVED.** Use D–I with upper edge bound \(n+.502N\) (Moore with \(30/5498\), since \(2^{30/5498}<1.0039\)), light threshold \(.063N\), \(\rho=1.334\) replacing 1.39 and \(\lambda=N/B_0\). There are at most 15 heavy vertices. The edge bound on sets below m becomes \(.0016N\), by the same first iteration of C. Sets below \(2m\) have fewer than \(.003N\) edges by applying F's degree-11 peeling within the set down to b if necessary (its order is \(\le2m<b+m^2/24\)). Let \(p(z,Y)\) be the least integer p with \(z^p>Y\). Use
\[
 h=2p(2\rho-1,2^U),\quad D=p(\rho,2^U)+4,\quad d_y=p(\rho,2B_0)+3.
\]
At most \(2h-1\) vertices are reserved and \((2h-1)/B_0\le.096\). Thus even after the small-set deduction surplus is at least
\((.166-.063-.096-.0016)N-3m>.005N\).
Hence \(|M|\ge m\). The singleton cost \(4N/m\) is below \(\lambda\). All permanent additions charged to degrees over budget cost at most \(1.01B_0\) vertices by H, including any from the shortcut below. Depth D suffices by D's proof since \(2(\rho-1)>2-\rho\).

For E–I allow a starting core of size at most \(T=646+80+16U+110\). Simultaneous failed paths give \(|T_0|\le5\cdot15+4\cdot16=139\). Peel vertices of degree at most one and adjacent degree-two pairs within \(T_0\). In the remainder all degree-two vertices must be heavy since each could be removed singly. Each light vertex must have a degree-two neighbour for the same reason. If there are p degree-two vertices, at most \(2p\) light vertices remain. Peel further at degree at most two. Only heavy vertices can survive to minimum degree three and none of the p could survive. During the first peeling the surplus above 1.5 per vertex cannot decrease. During the second, if z survive, it can decrease by at most \((15+2p-z)/2\). Hence the initial surplus is at most
\[
 \max_{0\le p\le15,\ 0\le z\le15-p}\left\{(15+2p-z)/2+\binom z2-1.5z\right\}=82.5
\]
by convexity. Total additions in E are less than \(6(82.5+2)=507\), giving terminal size below 646 with room for one more trial and the relative witness. The end class bound is now \(.037N/647>m/2+16U+110\), enough for E.

### Cost recursion

Set \(f_r=0\) for \(r\ge h\) and proceed downwards. The option x contributes the initial \(r=1\). First allow the bound \(f_{r+1}\) if a short cycle or double edge as in H is available. An over-budget step adds permanently, charged separately, so repeat at the same r. This cannot repeat indefinitely. Otherwise the contraction has girth \(g\ge r+2\) and \(g\le h\) by Moore.

Let b' be the maximum suppressed length including edges incident to the root, so \(b'\in\{1,2,3\}\). For each possible b' take the **minimum** of the following available bounds. Then take the **maximum** over b' and the initial \(f_{r+1}\). This ensures the costs are nonincreasing with r, so lower bounds on increments are usable.

* Take a longest string, or D's minimum-degree singleton for \(b'=1\). Pay \(8d_0+4+f_{r+\max(1,b'-1)}\), with
\(d_0=\min(D,b'(U+2)+3)\).
For \(b'=1\) at most three new bivalent vertices appear. For \(b'=2\) there were no adjacent exterior bivalent vertices and at most two more arise. Thus among i internal vertices of a path at most \((i+1)/2+2\) are bivalent in the latter case. Counting branchings verifies the alternative depth, and for \(b'=3\) D suffices.
* For each \(b'\le w\le\min(\lfloor(r+1)/2\rfloor,r+2-3b')\), use H's path with \(w-b'+1\le t\le w\). Use
\[
 a=\left\lceil (r+3-w-2b')/b'\right\rceil,\qquad
 D_a=b'(U+\lfloor U/(a-1)\rfloor+4).
\]
The bound is
\[
 \max(h,4d_y+2)+4D_a+2+f_{r+w-b'+1}.
\]
Indeed H's spacing proof gives \(r+2\le b's+2b'+t-1\), so \(a\ge2\) works. If the removed portion is just one suppressed edge, a surviving path joining its ends gives the stronger cycle bound \(b's+t+1\); a loop this short is impossible. Stop at the last branch or root through step \(w+1\). To support a high y before this choice, use depth \(d_y\) instead of D. Two successes or an intersection of explorations from different starts suffice. In the latter case the two prefixes through the first intersection give a single simple cycle through y. Otherwise at least \(\lambda-1\) disjoint unsuccessful explorations would each have more than \(2B_0\) exterior vertices, since at every collision-free step the number reached beyond y grows by a factor at least \(\rho\) by the original incident inequality. This contradicts the order bound. Excluding directions at y works as before since \(1+4d_y+2+1.01B_0<\lambda\).
* For \(b'=2,\ r\ge3,\ r+2\le h\), one more bound is
\[
 f_{r+1}+\max_{r+2\le g\le h}
 \left[g+4\max\left(d_0,2(U+3)+\left\lceil2(U+3)/(g-3)\right\rceil\right)+2\right].
\]
Take a shortest cycle. If a bivalent exterior vertex is on the cycle or adjacent to it, reserve that vertex. On the cycle, its complementary arc needs just one start at each end. Off the cycle, retain the cycle and support the other neighbour by two starts. These use depth \(d_0\). Otherwise, if every exterior vertex of this cycle is over the degree cap, make its entire exterior part permanent at the separate over-budget charge. If not, reserve a vertex on it within budget. Its exterior neighbours all had degree at least three. Use the complementary arc and one start at each end, skipping the root. The new bivalent vertices on any simple path in this deletion are spaced at least \(g-2\) apart by closing through the removed vertex. Thus among i internal vertices there are at most \(1+i/(g-2)\) new ones and at most \((i+1)/2\) original ones. The second depth in the maximum gives more than U branchings before a collision-free last level. The starts avoid the reserved vertex, so the supports work independently.

The three rows add \(T+2h+\lceil1.01B_0\rceil+f_1\), strictly below m as required. This proves the maximum formula throughout the rows. They overlap for the quadratic window because \(2\cdot11500^2<2^{28}\), \(2\cdot12000^2<2^{29}\), and \(2\cdot17000^2<2^{30}\).

## L. Larger fractions of the quadratic window below the cutoff

**PROVED with COMPUTED bounds.** For \(m\ge450\) the full-clique formula is exact up to \(n\le Cm^2/1000\) with the following table, independently of the positions quoted in the question. This substantially extends F. The upper bounds on total cost were **COMPUTED** with python3 -I work/fractions.py and output work/fractions.out. Here P' is 1000 times a density parameter, unrelated to parity.

| m | C | P' | total at most |
|---|---|---|---|
|450–550|149|3500|444|
|551–699|166|3200|548|
|700–739|212|2800|699|
|740–850|217|2800|737|
|851–999|244|2600|847|
|1000–1249|260|2600|920|
|1250–1499|293|2500|1244|
|1500–1999|374|2000|1498|
|2000–2499|446|2000|1997|
|2500–3499|463|2000|2464|
|3500–4999|478|2000|3372|
|5000–10999|485|2000|4916|

**PROVED.** Suppose a graph beats the full clique. This implies B's hypotheses. Let a and b' be the endpoints of a row, \(c=C/1000,\rho=P'/1000,\ n_0=\lfloor c(b')^2\rfloor\), and set \(L=1+\lfloor\log n_0\rfloor,\ z=1+\lfloor\log(2a^2)\rfloor\). A small set (size below m) spans at most \(\delta m^2\) edges by C, where \(\delta\) rounds each of the following two summands upwards separately to multiples of \(10^{-6}\):
\[
 13/a+\tfrac12(1.62(4.05z+3)/a)^2.
\]
This uses \(T\le4.05\log(2m^2)+3\) in C and monotonicity of the ratios. Use
\[
 h=2p(2\rho-1,n_0),\quad
 B_0=\left\lceil(2h-1)/(.499-\lceil2500000/a\rceil/10^6-\delta-(\rho-1)c)\right\rceil,\quad
 \lambda=m^2/B_0 .
\]
All denominators are positive as checked by the program.

Use D's relative maximization and permanent restriction with coefficient \(\rho\), starting with the empty set S, no reservations and \(r=0\). When empty simply omit the root. Reserve units of size at most \(r+1\) until \(r\ge h\), with degree sum at most \(\lambda\) times size. The maximized surplus after subtracting \(e(S)\) is at least
\[
 (.5-2.5/m-\delta-(\rho-1)c-(2h-1)/B_0)m^2\ge .001m^2 .
\]
Use an inclusion-minimal maximizer so every nonempty exterior subset of the retained graph has **strictly more** than \(\rho\) times its order incident edges, by comparing with its deletion. Thus minimum exterior degree is at least three. After contraction a double attachment or a cycle of length through h exists by Moore, since the surplus even pays for the root. When finally \(r\ge h\), saturate as in D, giving the contradiction.

At an intermediate step take a shortest cycle, treating double attachments as length two. If its exterior part exceeds the degree budget make that part permanent, returning to the same r. The total vertex cost of such steps is at most \((c+2\delta)B_0\). Indeed any permanent core below m can be closed under adjoining vertices with two neighbours, stopping below m by avoidance. The degree sum in the original graph of this closure is at most \(2\delta m^2+n\), counting edges inside twice. This estimate also applies immediately after any charged step. For rigor in using the size bound inductively, if a charged step would cross m, apply the degree sum bound **before** that step and allow h extra vertices for the trial. The total calculation below allows \(2h\) for reservations; if \(r<h\) this covers both current reservations and that trial, so it cannot cross.

Otherwise if the exterior has size at most \(r+1\) on the cycle, reserve it directly. In the remaining case let g be cycle length and s its exterior size. Thus \(r+2\le s\le g\le h\) and \(g\ge3\).

* A singleton can be reserved for permanent cost at most \(8(L+5)\). Choose a minimum-current-degree exterior vertex, within budget by the cycle average. Its deletion leaves at most three newly bivalent vertices and exterior minimum degree two. Support two neighbours by four starts as in D. Depth \(L+5\) suffices.
* For \(1\le w\le\min(g-2,r+1)\) find an affordable consecutive segment with size between t and w. If \(s=g\), take \(t=w\) by averaging over cyclic rotations. Otherwise partition the linear exterior into \(\lceil s/w\rceil\) parts as equally as possible, so \(t=\lfloor s/\lceil s/w\rceil\rfloor\) works by averaging. Reserve the segment. Each remaining exterior vertex loses at most one incident edge since two contacts close a cycle of length at most \(w+1\). The complementary arc needs just one extra start from each end (none needed at the root). After deletion every remaining exterior set has more than \((\rho-1)\) times its order incident edges. Hence a collision-free start grows by at least this factor as in K. When \(\rho>2\), take \(d=1+p(\rho-1,n_0)\). Independently, newly bivalent vertices are spaced at least \(A=g-w-1\) along any surviving path, by joining their lost edges through the removed interval. For \(A\ge2\) use depth \(L+\lfloor L/(A-1)\rfloor+4\) by H, taking the better available depth. For depth D the permanent cost is at most \(g-t+4D-4\). Indeed in a breadth-first exploration the collision paths have depths at most \(D-1,D\) sharing the entire first edge, hence at most \(2D-2\) vertices besides the start. Direct contact with the protected part or return to the start uses even fewer. The code uses 100000 as an unavailable depth when \(\rho=2\); the singleton bound always beats this sentinel.

Thus from future cost zero for \(r\ge h\), take the best of singleton plus future at \(r+1\) and segment plus future at \(r+t\), then the worst over g,s and the direct reservation case (future at \(r+1\)). As in K, the latter makes the table monotone. The displayed totals add initial future cost, \(2h\), and \(\lceil(c+2\delta)B_0\rceil\). All are below the lower row endpoints. This completes the proof.

## M. Averaging with degree-two strings

**PROVED with COMPUTED bounds** (python3 -I work/arcs.py, output work/arcs.out). Replace the end of L's table as follows. C still means \(n\le Cm^2/1000\). The full row works up to \(n\le2^{28}-1\), which includes the whole quadratic window there. Here U is the bit length of the upper order bound, s the cost recurrence output, E the extra degree allowance in units of \(\lambda\).

| m | C | U | h | D | s | E | \(B_0\) | total |
|---|---|---|---|---|---|---|---|---|
|4500–4999|570|24|48|46|4098|12|511|4490|
|5000–5499|735|25|50|47|4234|12|869|4979|
|5500–5999|830|25|50|47|4234|12|1376|5484|
|6000–6499|855|26|52|49|4418|12|1680|5968|
|6500–6999|885|26|52|49|4418|12|2141|6428|
|7000–7499|905|26|52|49|4418|12|2617|6902|
|7500–7999|920|26|52|49|4418|12|3139|7423|
|8000–8999|925|27|54|51|4588|12|3470|7919|
|9000–9599|940|27|54|51|4588|12|4399|8846|
|9600–11500|full|28|76|72|6991|14|1390|9558|

**PROVED.** For the fractional rows use L with \(\rho=1.5\), replacing \(n_0\) in h by \(2^U-1\) and replacing \(2h-1\) in the numerator defining \(B_0\) by \(2h-1+E\). Take the same inclusion-minimal maximizers, hence there are no consecutive bivalent exterior vertices. We can start at \(r=0\) with arbitrary singletons available as in D (a string if there is one). Here and throughout M, if the shortest cycle exceeds its degree budget then add it permanently as in L. Otherwise there is a vertex under the cap, so a minimum-degree choice when needed meets the cap as well. Use \(D=p(\rho,2^U-1)+4\). The same growth proofs work.

For the full row use D's minimal counterexample and \(\rho=1.334,\ \lambda=N/1390,\ U=28\). We have \(e(H)\le n+.503N\) by Moore and total degree minus two at most \(1.006N\). If \(n>2m^2\), the first sampling iteration is as in D with \(l\le28\). Otherwise B–C apply. In both cases every small set spans at most \(.002N\) edges by \(13m+(1.62(6U+3))^2/2\). Set the light threshold at \(.04N\). Assuming a light option on a core of order at most 1011, start at \(r=1\). K's rules apply, with h and D evaluated at \(2^U-1\). The maximized surplus is at least
\[
 (.166-.04-.002-165/1390)N-3m>.004N,
\]
since \(2h-1+E=165\). We need only nonempty M here. The sum of sizes of permanent additions charged to degree is at most \(1.006N/(\lambda-2)<1.01\cdot1390\), as in H.

### Circular choice of a supported increment

In both applications use K's recurrence with the following changes, enumerating g from \(\max(3,r+2)\) to h when the shortest cycle cannot be reserved whole. Here b' again denotes longest suppressed length. The maximum over b' goes only to two for the fractional rows. The first method (longest string or minimum-degree singleton) uses cost \(8d_0-6\) for four starts and the two neighbours themselves by L's breadth-first count. Take \(d_0=\min(D,U+5)\) for \(b'=1\), \(\min(D,2U+5)\) for \(b'=2\), and D for \(b'=3\); K's internal-vertex counts suffice. The shortcut for \(b'=2,\ g\ge5\) uses the actual g, \(U\) for the logarithm and \(-4\) in place of \(+2\), again by L's count.

When \(b'=2,\ g\ge4\), another singleton bound is \(g+2+6d_0-6\). If a bivalent exterior vertex is on or next to the cycle, use K. If at distance two (along an exterior path starting at a cycle vertex), reserve it and keep the cycle. One neighbour has a step back to the cycle and needs only one more start; support the other by at most two starts. Otherwise remove an affordable exterior vertex of the cycle. Newly bivalent vertices are independent by girth at least four and have no originally bivalent neighbour by the distance-two test. Hence bivalent vertices are independent and the two starts off the complementary arc suffice within \(d_0\).

Replace the long path method by the following one. For
\[
 b'\le w\le\min(r+1,g-3b'-1),\quad t=w+1-b'\ge\max(2,r/4)
\]
use
\[
 a=\lceil(g-w-2b')/b'\rceil,\quad
 D_a=b'(U+\lfloor U/(a-1)\rfloor+4),\quad
 g-t+4D_a-4+f_{r+t}.
\]
To justify this, walk cyclically around the shortest cycle, cutting only at branch vertices or the root. Such a cut exists by the incident inequality. From a cut advance to the last possible next cut with at most w internal **exterior** vertices. The cut is strictly before a full turn since \(g>w+3b'\). The internal exterior count i lies between t and w since gaps between cuts have length at most b'. Iterate to a repeated cut. A complete period goes a positive integer number of times around the cycle. Each exterior vertex, including each exterior terminal cut, is counted once per turn when counting interiors plus the terminal cuts. The total degree sum over these counts is at most \(\lambda\) times their number by the cycle budget. Thus some arc has interior degree sum at most \(\lambda(i+1)\). Reserve its i exterior vertices together. If the root is internal this means two pieces, both supported upon retaining the ends and the permanent core.

Use the complementary arc and two starts as in H. For a crossing of the root, formally omit the whole interior in the suppressed graph for this search (one may omit the root and its other incidences too in that case). The part joining deleted branches on the chosen arc has length at most w rather than \(w-1\), since there can be one extra root. Hence two losses along s surviving kernel steps imply \(g\le b's+2b'+w\). The same single-cycle check as in H and K applies, stopping exploration at a retained root. In particular the root, if interior, occurs just once in the deleted joining portion and nowhere on the surviving path. This proves spacing a, at least two. The complementary arc contributes at most \(g-t\) vertices and the two starts at most \(4D_a-4\). This proves the claimed bound.

Each circular step increases r by at least \(\max(2,\lceil r/4\rceil)\). Thus E, the number of iterations of this lower bound from zero up to or past h, pays all the extra units of degree. Totals add \(s+2h\) to L's permanent charge for the fractional rows, or to \(1011+\lceil1.01\cdot1390\rceil\) for the full row. They are below m. This proves the fractional claims and excludes the light option for the full row.

### Short witnesses for a large protected set

The following refinements finish the full row. There are at most 25 heavy vertices. The simultaneous packing argument of I, with denominator \(.04N-26\), gives \(|T_0|\le5\cdot25+4\cdot26=229\). By K's two peelings its surplus over 1.5 per vertex is at most \(25(25-4)/2=262.5\).

Run E's enlargements with parameter 28 in place of 40. The protected core T may now exceed the allowance for light optionality. But any vertex added to it has a path to the fixed heavy vertex t of at most 56 edges along its own extension. With one credit from an outside edge, that prefix suffices to support it on \(T_0\) with at most 56 extra vertices. Without credit, take its whole extension, supporting any return to an older extension by one such prefix. This costs at most 112 vertices. The new path and older prefix have disjoint interiors since new paths were added outside the whole preceding T.

Consequently any light vertex outside T having two neighbours in T would be optional at cost at most \(229+224\). Also a relative peeling witness uses at most \(16U+110\) exterior vertices, and for each of the optional vertex's two required neighbours uses either one uncredited contact in T or at most two credited contacts (one for each exploring start). Supporting all of these costs in total at most
\[
 229+224+16\cdot28+110=1011.
\]
Thus both contradictions still hold. This justifies the edge charge and surplus estimates at every stage, so terminal order is below \(229+6(262.5+2)=1816\). For disjointness of the successful pairs, if two overlap, support the two ends in T without credits and add the first pair, again within 1011. Hence there are more than \(.004N\) successful starts and more than \(.002N\) disjoint pairs.

If one end class supplies at least \(m/2+16U+110\) pairs, E concludes. Otherwise discard classes with fewer than 30 pairs. At most \(30\cdot1816\) are lost, leaving more than \(3m\). Accumulate classes until at least m pairs are available, using at most \(\lceil m/30\rceil\) classes. There remains another class giving a **new** second end, since each class has fewer than m pairs and only the repeated-end class can fail to give a new end. Add that class if needed to make the union Z of ends have the parity of m. Now \((m-|Z|)/2\) pairs can be chosen with at least two from each included class. These pairs together with Z give an m-core. This finishes the proof.

## N. Shorter windows down to m=60 and the ninth jump

**PROVED with COMPUTED bounds.** For every \(60\le m\le850\), take the second column of work/short.out as an inclusive upper bound on n. Throughout this range the answer uses just the full clique, that is
\[
 f(n,k)=F-\sum_{j=1}^{n^2} A_j(q)\qquad(n\ge b).
\]
The trivial rank cap in this expression is for convenience at small m. Take the union with every other proved range. **COMPUTED** by python3 -I work/short.py with subsidiary work/smallcap.py, output work/short.out. Each row contains its own parameters. In particular rows \(75\le m\le850\) reach \(5m-17\). A few upper endpoints are \(358,447,830,2476,13625,37531\) at \(m=75,80,100,150,300,449\) respectively. This is a certificate of inclusion, without a claim that the ranges are maximal.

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
by taking integer powers. This precludes T independent removals. Minimum degree eight in a set below m now permits at least .48 times its order in independent removals, by C's random argument choosing the permanent set with probability \(1/2\), with expected final fraction at most \(1/2+5/256\). Put \(v=\lfloor(25T-1)/12\rfloor\). Peeling degree through seven gives for every set X below m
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

## O. A closed tenth threshold

**PROVED with COMPUTED finite certificates.** For every \(k\ge76\), write \(k=10a+r,\ 0\le r<10\). Then
\[
 \boxed{Q_{10}(k)=(42k+v_r)/10-9,\qquad
 (v_0,\ldots,v_9)=(0,18,16,24,12,20,8,16,14,12).}
\]
The parity construction is below this saving throughout the interval in question. The upper-bound orders are at most \((26k-28)/5\), covered by N (row check in tenth.py) and then F. Thus we may use the full clique. In fact the saving is exactly ten at this position. For the last assertion use **QUOTED** from NINTH_astra.md, Reduction, the longest-edge inequality \(\sigma_{j+1}\ge(3j/(3j-1))\sigma_j\) for real unit-girth costs and Koch's Lemma 16 above. With \(\sigma_{10}=21/5\) proved below, the gap \(21k/145\) exceeds \(1+2.4\).

### Unrooted metrics and their certificates

**QUOTED** from NINTH_astra.md, Reduction. A connected graph of rank ten and girth at least k reduces by pruning, contracting bridges, suppressing degree two and splitting higher degrees by trees of length zero to a connected cubic multigraph on 18 vertices with 27 nonnegative integral lengths. The total is at most the original edge count and all simple circuits have length at least k. This also works for real lengths. For rank at least ten we may first delete nonbridges to rank ten.

**PROVED.** At unit girth a loop, parallel pair, triangle or quadrilateral costs at least \(1/4\) beyond \(\sigma_9=4\), by deleting a longest edge of that circuit. For all other kernels use the following exact certificate.

**COMPUTED** by python3 -I work/survey.py (uses work/ten.py), output work/survey.out. There are 455 representatives produced. Precisely one has cost below \(17/4\), namely Z with cost \(21/5\). Its ordered edges E and the integral numerator V of a metric \(V/10\) are in the first two lines of work/tenth.py (also obtained in survey.out, up to common scaling).

**PROVED completeness and verification method.** Use a numbering in order of discovery, processing already discovered vertices in numerical order. At the current vertex insert its missing neighbours as a subset of available already seen higher vertices and a consecutive block of fresh vertices. Skip an assignment if an existing path of at most three edges to an old choice, or of at most two between two choices, creates a short cycle. The lex test tries alternate starts and every order of fresh neighbours, using **only completed rows** of the graph. A smaller prefix of sorted neighbour lists persists in every completion, because all rows used in it are already full. A lexicographically first discovery numbering therefore survives. Connectivity forbids running out of seen vertices early. This is the discovery-order approach of NINTH_astra.md's enumeration. The circuit walk starts at the least vertex, uses unused larger vertices and returns to its start with last edge index larger than first. This lists each simple circuit once and excludes a one-edge reversal. At return from solve, integer checks certify a nonnegative length vector and a positive circuit packing with the same sum, minimum circuit length at least D and edge loads at most D. Dividing both by D proves the cost by summing weighted length inequalities. The floating ratio used to choose a pivot has no role in the checks.

### Exhausting small integral errors

**PROVED.** A full-clique candidate of saving at least ten has a connected rooted representation of rank ten after edge deletions. Contract one edge incident to the root. Simplicity and rank survive by girth. A simple cycle through the merged point lifts to one simple cycle, traversing the lost edge exactly when its two incidences come from opposite sides. Such a lifted cycle had length at least \(k+1\). Thus we have a graph of girth at least k with \(q+9\) edges. Reduce it as above to total W. In testing a strictly earlier position,
\[
 0\le v=10W-42k\le v_r-10,\qquad W<17k/4 .
\]
Only Z is possible. In particular v is even, with \(v+42r=0\bmod10\).

**COMPUTED** by python3 -I work/tenth.py (uses work/ten.py and work/short.out), output work/tenth.out. Z has 771 simple circuits. The 36 circuits of length 10 in V give an incidence matrix A of column rank 27. If the lengths are \(aV+x\), their excesses over k on these circuits form
\[
 Y=Ax-r{\bf1}\ge0.
\]
For odd k through \(v=24\), the possible v allowing integral x under these 36 inequalities are \(12,16,18,20,22,24\). For even k through \(v=16\) they are \(0,4,6,8,10,12,14,16\). These tests relax all other circuits. The only possible strict improvements are v=4 for r=8 and v=6 for r=2. All three and eighteen respective solutions have \(\min x\ge-3\) and fail the necessary root test below.

**PROVED search verification.** The program uses integer rows H with \(HA=0\), checked directly, and 27 pivot circuits with a checked inverse multiplied by 20. By adding vertex potentials modulo two one can make all tree-edge parities zero, starting at a tree root and propagating. This preserves circuit parities. The ten remaining bits therefore list every possible parity pattern for Y after adding the parity of k. Start at these zero-one vectors and increase entries by two. For every packing w obtained in dualset, checks give \(w\ge0,\ A^tw=10{\bf1},\ \sum w_i=42\), hence \(w^tY=v\). Every coordinate is covered. Discard increments exceeding the limit for any packing. For any violated equation in HY some future increment must have the opposite sign in that row. Branch on the first such coordinate used, forbidding earlier possibilities for that branch, allowing repetitions. With all equations satisfied test the current vector and also branch on unrestricted eligible increments until the limit. Equality of all packing costs here follows since the nine equations have distinct nonpivot unit columns and hence characterize the image of A. The residue r is determined uniquely by parity and v. The inverse recovers the only possible x and every divisibility check is integral. The counts in tenth.out use br for no excess two, ed for a possible split on an edge, at for a surviving vertex test and no for failure. The tests at a vertex are necessary only.

**PROVED root test.** For either proposed improvement the full edge allowance \(q+9\) is used, since a further ten units of v are impossible. Thus no pruning or bridge contraction saved a positive edge. Since \(aV+x\) is strictly positive, there were no zero edges introduced either. The contracted graph is precisely a subdivision of Z. Every tight-list cycle with excess two must meet the merged point, since otherwise it would be a nonroot m-cycle. If this point is on the interior of a kernel edge, all these cycles use that edge. With a split into one incidence on each side, excesses zero and one on that edge would require respectively equal and different labels for the same pair at the restored root, impossible. With all incidences on the root side an excess zero there is impossible, and with none there an excess two is impossible. Thus the ed test is necessary. At a cubic point, a split with one incidence on the root side is covered by the same ed test on its edge, because all excess-two cycles must use that incidence. With two incidences on the root side no unshifted excess-zero cycle using both is allowed. With three, no excess-zero cycle there is allowed at all. Hence some incident edge must belong to every excess-zero cycle through the point, the at test. A root with no incidences besides the restored edge cannot repair an excess two. These checks rule out both proposed improvements.

**PROVED constructions using COMPUTED vectors** in tenth.out. Use \(aV+x\) with x printed on the line for r. The program checks positivity, total and all circuit bounds at \(a=7\); tight excesses are independent of a and all other excesses start at least three and increase. Except at r=8 no excess is two. The subdivision has \(W-9\) vertices. Join it by a bridge to the clique, obtaining \(B+W+1=B+q+10\) edges. At r=8 insert the root as a new bivalent subdivision vertex on edge number 6 (zero-based, ends 2 and 7). All excess-two cycles use that edge and excesses there on the tight list are exactly zero and two. Give both incidences the same label. Each affected simple cycle gains one, so the rooted tests hold. Here again the exterior order is \(W-9\), with \(W+1\) edges outside the clique's internal edges.

## P. Delayed use of reserved cycles

**PROVED with COMPUTED bounds.** The complete switch holds already at \(m\ge6745\). In fact for \(6745\le m\le8191\) the maximum formula holds through \(n=2^{27}-1\), and for \(8192\le m\le9600\) through \(n=2^{28}-1\). Use M's full-row proof with the following replacements.

| U | h | D | cap | E | \(B_0\) | support | total |
|---|---|---|---|---|---|---|---|
|27|74|69|110|14|1034|4578|6744|
|28|76|72|112|14|1050|4756|6940|

**COMPUTED** by python3 -I work/pending.py (uses the integer arithmetic functions in work/arcs.py), output work/pending.out, rows with cap \(=h+36\). The other rows explore the effect of the cap.

**PROVED.** The upper bound \(e(H)\le n+.503N\) holds since \(2^{28/3370}<1.006\), with room for the additive one. Use the small-set bound \(.003N\) by M's first iteration at 6745. Use \(\lambda=N/B_0\) and \((\mathrm{cap}+E)/B_0\le.120\). The lower bound on surplus becomes
\[
 (.166-.04-.003-.120)N-3m>.002N,
\]
enough to pay for the root. The bound \(1.006N/(\lambda-2)<1.01B_0\) still applies. All short-witness estimates in M work unchanged since \(.04N-1816-N/28>.004N\) and \(.002N-30\cdot1816>3m\). Hence one can still use the initial allowance 1011.

The new recurrence permits reserving too large a cycle now and activating it when smaller units fill its gap. At any stage let r denote the total active size (hence attainable additions 0 through r), p the total waiting, t the current target for r, with \(p+t\le h\). All reservations are disjoint, supported on permanent vertices or within their own unit and omitted from further searches. In a call \(f(r,t,p)\), the waiting units are left alone throughout the call. When \(r\ge t\) the additional cost is zero. Start with \(f(1,h,0)\). The cost counts only the support outside reservations, excluding additions charged to excessive degrees.

For \(r<t\), room is \(\mathrm{cap}-r-p\ge2\). If the shortest cycle has exterior size at most both room and \(r+1\), use the direct bound \(f(r+1,t,p)\). Always include this in the maximum, so costs are nonincreasing in r. Double edges are thereby covered. Over-budget cycles at any stage are added permanently as in M, repeating at the same state. For each remaining possible g from \(\max(3,1+\min(r+1,\mathrm{room}))\) through h and each b', take the best among M's support methods with **upper** size fitting room and use their **lower** size for the active increment. These methods use only the actual g, not a lower bound on g in terms of r. In particular M's shortcut for \(g\ge5\) uses the spacing \(g-2\) and no assumption on r.

Also allow the following alternative if \(g>r+1,\ 2g-1+p\le h\). With s exterior vertices on that cycle reserve it entire, leaving it waiting. Pay at most
\[
 \max_{\max(g-1,r+2)\le s\le g}
 \big\{f(r,s-1,p+s)+ f(2s-1,t,p)\big\}.
\]
Here \(s=r+1\) would already be direct, and \(s\le\mathrm{room}\). The first call is valid since \(2s-1+p\le h\). It finishes with at least \(s-1\) active, so the waiting cycle now activates, giving at least \(2s-1\) active. Any overshoot is safe by monotonicity. The calls terminate since either p increases or r increases with p fixed. This explains every branch of the calculation. The cap always bounds the active plus waiting vertices. The active count never falls even on nested calls, so M's E bounds all extra degree charges. Finally add the cap, 1011 and \(\lceil1.01B_0\rceil\) to the support cost, giving the stated totals. At saturation no cycles are waiting. This proves the claim.

## Q. Contacts before deletion, and a smaller charge bound

**PROVED with COMPUTED bounds.** Lower the full cutoff to \(m=4796\). Here are two more full rows with \(n\le2^U-1\). The rows were **COMPUTED** with python3 -I work/contact.py (integer power utilities in work/arcs.py), output work/contact.out. Use the lines with allowance 56.

| m | U | D | h | cap | \(B_0\) | support | total |
|---|---|---|---|---|---|---|---|
|4796–5700|26|67|72|108|1727|3336|4795|
|5701–6745|27|69|74|111|1758|3457|4946|

**PROVED.** Use P with the changes here. The initial light threshold is \(.063N\), the small-set bound \(.005N\) by M's first iteration, the upper edge bound \(n+.5039N\) by Moore with \(U/\lfloor(k-1)/2\rfloor\) on each row. In particular there are at most 15 heavy vertices. Use \(\rho=1.334,\ \lambda=N/B_0,\ B_0=\lceil(\mathrm{cap}+56)/.095\rceil\). Retained surplus is at least
\[
 (.166-.063-.095)N-3m>.007N
\]
before the small-set deduction, hence more than \(.002N\) afterwards. Indeed the graph is restricted successively as in D, so these deductions take account even of incidences lost when the reserved vertices are set aside. In particular the permanent set and the current exterior maximizer together have at least m vertices.

For the initial allowance use
\[
 T=139+160+16U+40 .
\]
To see this, apply K's two peelings and estimate on \(T_0\) with 15 heavy vertices and M's credited contacts with path parameter 20. A relative witness costs at most \(16U+40\) including the option. In E's peeling, if a bivalent vertex is removed there are at most two new bivalent vertices alongside the original independent ones. If a vertex of minimum degree at least three is removed there are at most three and no old ones. Each start therefore stops within \(2U+5\) steps (among \(2U+4\) internal positions at most \(U+4\) are bivalent, and \(2^U>n\)). Four starts, two neighbours and the option fit by L's breadth-first estimate. Each of the four contacts needs at most 40 extra vertices with credit, or use two uncredited contacts at cost 80 each. Hence this T suffices even when the protected set grows. Terminal order is below 646 by K. There are at least \(.063N-646-n/20>.012N\) successful starts. M's class argument applies since \(.006N-30\cdot646>3m\).

### Supplementary choices in the recurrence

**PROVED.** Keep the cycle budget, first support methods and circular method of M and P. The cap is now \(3h/2\). For delayed use require \(2g-1\le t\) at each call. Thus for any subcall with waiting cycles we have \(t\le h/2,\ p+t\le h\). Every increment up to \(r+1\) fits then, since \(p+2r+1<p+2t\le3h/2\). In the outer call room is cap minus r. Track the remaining extra allowance z, initially 56, in place of p. This allows a total degree cost of \(\lambda\) per reserved vertex plus \(56\lambda\), apart from the first option x. For each actual waiting size s take the minimum over splitting z into two nonnegative integer allowances for the two calls of P. Retain its maximum over s and monotonicity by including the direct \(f(r+1,t,z)\). A circular increment by M costs one extra allowance and may now be taken with any guaranteed size at least two. All singleton and string methods and whole cycles cost no extra.

Here is a different use of a circular arc. Let b' be the longest suppressed length and take w the minimum of \(r+1,\mathrm{cap}-r,g-3\), requiring \(w\ge b'+2\). By M's walk between cuts take an arc with i interior exterior vertices, \(w+1-b'\le i\le w\), at cost at most \(\lambda(i+1)\) on those vertices. There is always another cut on this advance, and it cannot be a full turn since at most one vertex (the root) is skipped and \(w\le g-3\).

**Before removing anything**, from each end except a root take a start off the cycle, stopping also at any encounter with the cycle. This works within
\[
 c=\min(D-3,b'(U+1))
\]
steps. Without any deletion the incident inequality on the reached vertices beyond the starting end gives growth by a factor at least \(\rho\) with no additive loss. Alternatively a collision-free exploration over \(U+1\) whole suppressed edges gives at least \(2^U\) vertices. We may always stop at the permanent core. These are ordinary breadth-first explorations, with the suppressed bound following since all those kernel steps fit in the given original depth. Each costs at most \(2c-2\) additional vertices, and one ending at a cycle contact costs at most \(c-1\).

Suppose j of the two searches end at interior exterior vertices of the chosen arc. Retain their contact points, splitting the i vertices into at most \(j+1\) intervals (duplicate contacts do no harm). A longest interval has at least \(\lfloor i/(j+1)\rfloor\) exterior vertices. Reserve just that interval. If there is an internal root, skip it as in M. Keep the entire remaining cycle portion and both supports. Each new exposed end is supported by an off-cycle edge, or is the root. An end created by a contact uses the last edge of its search, necessarily off-cycle. Any vertex of the arc needed by the supports was retained since searches stopped on first contact. The reserved portion works as a unit, with both pieces using the permanent root when split there. In particular no claim is needed that two different returning paths concatenate to a simple cycle.

Thus for each \(j=0,1,2\) allow
\[
 u=\lfloor(w+1-b')/(j+1)\rfloor,\qquad
 y=w+1-\lfloor w/(j+1)\rfloor,\qquad
 g-u+(4-j)(c-1)+f(r+u,t,z-y).
\]
The maximum over j is one more choice in the minimum if all the allowances fit. The charge y follows from monotonicity of \(i+1-\lfloor i/(j+1)\rfloor\). These are precisely the new choices in contact.py.

### Counting all expensive additions together

**PROVED.** Their total order is at most \(.345B_0\). Write S for the permanent core so far, Y for all reserved vertices including x and the waiting units. Let H' be the retained graph just after the first maximization omitting x. It has minimum degree at least two outside the initial permanent set, and contains every later working graph, even when the latter has discarded vertices.

First suppose \(r\ge5\), with \(|S|+|Y|<m\). In the original H take a largest core \(U_1\) below m containing \(S\cup(Y\setminus\{x\})\) and avoiding x. The gap to m is at least two by x. Likewise take a largest core \(U_2\) below m containing S and avoiding Y. Its gap is at least \(r+1\). In either case **no** relative supported addition up to the gap is possible, by maximality or avoidance.

Count H' edges out of S to vertices outside both cores. From each such edge continue without reversal in H' to three exterior vertices. A return to \(U_2\) or an exterior repeat would give an addition of size at most three to \(U_2\). Reaching \(Y\setminus\{x\}\) by step three gives an addition to \(U_1\) of size at most two, by the path prefix up to first entry into \(U_1\) after leaving it. H' omits x. Hence all three vertices are available. These three-vertex paths are disjoint over the initial edges. A first meeting minimizing the sum of indices would give two internally disjoint prefixes meeting once, thus a supported addition of size at most five to \(U_2\). With the same initial vertex in S this is a single simple return, since the starting edges differ. With different initial vertices even a shared first exterior vertex works. Thus there are at most \(n/3\) counted edges. All remaining degrees on S, including the double count of internal edges, are covered by \(e(U_1)+e(U_2)\). This gives an upper bound \(n/3+.010N<.345N\) on the degree sum in H'. Every charged vertex was charged as part of a disjoint set of average degree above \(\lambda\) in a subgraph of H', proving the bound.

To avoid any circular size assumption, consider a first charged addition that would violate \(.345B_0\). The current reservations plus support cost to date and the starting core fit within the table total less the full charge provision. In addition, at this **intermediate** stage \(r+p<h\), and we may need room for a trial of size h. The unused support bound at any such stage is at least h. Indeed \(f(r,t,z)\) includes the case \(g=h,\ b'=1\), too large for delayed use or the direct bound. Even the cheapest method there has support bound at least h. For contacts take \(j=0,\ c=U+1,\ w\le h-3\), and for the ordinary circular method \(D_a\ge U+4\). The singleton bound also exceeds h. The recurrence gives this unused allowance also inside a nested call by addition of the two budgets. So the trial fits. If \(r\ge5\), applying the degree argument just after this trial contradicts the first violation.

If \(r<5\), after that trial force r up to at least five just by D's strings or minimum-degree singletons, with no further charges. Do not activate waiting cycles during this check. The aggregate support cost including all preceding noncharged steps is then at most \(4\cdot550\). Indeed before five, each such step increases r by at least one and costs at most 550 per **unit increase**. This follows directly from \(D\le69\) for the first method, \(d_0\le59\) and the displayed spacing bound in K for the two shortcuts, \(4D_a+g\le4\cdot3(27+27+4)+74\) with increase at least two for circular deletion, and \(4D+g\) for contacts. Direct and waiting steps require no support. The emergency check costs altogether at most
\[
 771+4\cdot550+\lceil.345\cdot1758\rceil+74+111<3800.
\]
The extra reservations remain within cap since \(p<h\) and \(r\le6\).

For clarity, in these emergency steps a minimum exterior degree fits \(\lambda\). The retained graph has order at least m by surplus, hence at least \(m-3800>.20m\) exterior vertices. With at least \(1.5m\) exterior vertices the average degree there is at most \(3.008N/(1.5m)<\lambda\). Otherwise the whole graph has order at most \(2.5m\), hence at most \(.033N\) edges by sampling \(m-1\) vertices uniformly and using the small-set bound (each edge is sampled with probability at least \(1/6.6\)). Again the degree bound follows. This verifies the emergency choices inductively with the same surplus. The three-vertex path count now applies and contradicts the supposed violation.

Thus the total is bounded by \(T+\mathrm{cap}+\lceil.345B_0\rceil\) plus the support column, strictly below m. The saturation and parity arguments prove both full rows, which overlap P for the quadratic window.

## R. Intermediate orders with delayed use

**PROVED with COMPUTED bounds.** For the following additional rows use \(n\le Cm^2/1000\). The certificate was **COMPUTED** by python3 -I work/intermediate.py (uses work/contact.py, work/arcs.py), output work/intermediate.out. Its columns give endpoints, C, U, total, support, h, z, cap and \(B_0\).

|m|C|m|C|
|---|---|---|---|
|2250–2499|475|2500–2749|615|
|2750–2999|725|3000–3249|785|
|3250–3499|805|3500–3749|835|
|3750–3999|860|4000–4249|875|
|4250–4499|885|4500–4795|895|

Use M's fractional proof with \(\rho=1.5,\ r=0\) initially and Q's support recurrence allowing \(b'\le2\). Use \(\mathrm{cap}+z\) in place of \(2h-1+E\) in M's degree allowance. The permanent charge is still bounded by \((C/1000+2\delta)B_0\) as in L. For the last trial at a charged step use the unspent support bound as in Q, valid also here since \(c=U+1\) for \(b'=1\). Thus the total is support plus cap plus the rounded-up permanent charge. Each row fits at its lower endpoint.

## S. Explicit comparison and lists for higher jumps

### Approximation by ordinary girth

**QUOTED** from Koch, Theorem 11 and its proof, Expansion and Stretching. For \(E_g(w)\) the maximum of \(e-w+1\) at girth at least g, \(E_{m+1}\le R_m\le E_{m-2}\) pointwise. In a connected pruned graph of rank \(r\ge2\) suppressing bivalent vertices gives at most \(3r-3\) paths and increasing each length l to \(\lceil (m+1)l/(m-2)\rceil\) achieves girth at least \(m+1\). Use a single loop for rank one.

**PROVED explicit error.** For \(m\ge4627,\ 1\le w\le2m^2\),
\[
 0\le R_m(w)-E_{m+1}(w)\le120\log^2 m .
\]
Take a connected optimizer for \(E_{m-2}(w)\), using bridges, and prune leaves. Rank zero requires no change. By the Moore estimate in G its rank is less than R. Thus the extra vertices in stretching are at most
\[
 3R+3(2m^2+R)/(m-2)<16m\log m.
\]
Use A without a root on the stretched graph of order below \(3m^2\), with \(t-1=\lfloor m/(6\log m)\rfloor\). The exponent is at least \(3(1-4/m)\log m-1>\log(3m^2)\). Hence \(\lceil16m\log m/\lfloor m/(6\log m)\rfloor\rceil<120\log^2 m\) rank losses suffice, padding to w when done. If rank runs out, use a tree.

### Lower count for J

**PROVED.** For \(m\ge4627\), put \(a=\lfloor m\log m/10\rfloor,\ d=\lfloor(\log m)/2\rfloor\). On \(2a\) vertices greedily add edges preserving degree at most four and girth at least d until maximal. All vertices below degree four lie in one ball of radius \(d-2\) about any such vertex, else one more edge is possible. This covers at most \(1+4\sum_{i=0}^{d-3}3^i<2\cdot3^{d-2}\le(2/9)m^{.793}<a/2\). Thus at least \(3a\) edges are present. Keep exactly \(3a\) and subdivide each to length \(\lceil(m+1)/d\rceil\). The resulting order is at most
\(2a+3a(m+1)/d<.8m^2\)
using \(d\ge(5/12)\log m\) for \(\log m\ge12\). Join components by bridges and attach to the clique by one more bridge. The rank is at least a, and \(.8m^2<D\). Thus \(a\le J<R\). In particular the clique wins or ties through \(n=m^2+.06m\log m\) for \(m\ge2^{40}\), by substitution into \(b+q_*\). This makes the order of the number of jumps and the eventual positive shift explicit.

### A second finite formula for each j

**QUOTED** from Koch, proof of Theorem 13, rounding and Residues. With \(\sigma_j\) the minimum real length at unit girth and rank j, the minimum weight W on rank-j positive integral zero-charge rooted templates at girth k satisfies \(W\le k\sigma_j+6j\) by scaling and rounding. For such a minimum his residue argument gives the following list. Put
\[
 d=3j+2,\qquad H=(4d)^d,\qquad A=(3d+6j+2)H^2.
\]
For each template, label partition and choice of one allowed alternative per circuit in G, and \(1\le g_0\le A\), keep the minimum positive integral weight \(W_0\) satisfying that pattern with k replaced by \(g_0\), skipping infeasible cases. Keep the point \((g_0,W_0)\). For each \(1\le p\le H\) admitting nonnegative integral lengths of total \(p\sigma_j\) on that template, all circuit lengths at least p and equal to p on circuits frozen at \(g_0\) or \(g_0+1\), add the progression with that base point and step \((p,p\sigma_j)\). The minimum ordinate at k is W. This is the finite cone calculation in that proof, after reduction to a zero-charge template minimum. The same determinant bound allows computing \(\sigma_j\) by the minimum of total length divided by p with nonnegative integral lengths, circuit lengths at least p and \(1\le p\le H\), over those kernels without label constraints.

**PROVED application beyond Koch's stated range.** At any \(1\le j\le J\) use only partitions with at most b classes, with b fixed at the target k even when generating bases. Then \(Q_j=W-j\). Indeed G already reduces the question to zero charge and rank exactly j by edge deletion, even if a higher rank were available. No separation hypothesis on the real costs of consecutive ranks is needed. The rounding upper bound uses a single label and no short circuits, so the same weight bound holds with this restriction. The quoted list calculation operates separately on each fixed pattern and partition at the optimum; the increments never change labels. For bases one may cap individual lengths at \(g_0+3\), since this preserves the pattern. For increments one may cap at p by the metric lower bound. Thus this is an alternative exact formula with fully bounded tests. At fixed j the label restriction disappears once \(b\ge 2(3j-1)\), since there are at most \(3j-1\) edges. The resulting list is then independent of k. In particular it gives the eleventh and all subsequent fixed-rank jumps without evaluating any of their predecessors.

## T. Four vertices per outgoing edge

**PROVED with the same COMPUTED recurrence as Q.** The first full row of Q extends down to \(m=4650\), hence \(k=4648\). Use \(U=26,\ D=67,\ h=72,\ \mathrm{cap}=108,\ B_0=1727\). The upper bound on \(e(H)\) in Q remains valid since \(2^{26/2323}<1.00779\), and the small-set fraction is below .005. For the former inequality one may check \(2^{26}100000^{2323}<100779^{2323}\) by integer powers. The bound on the number of heavy vertices is still 15. All the other initial numeric tests of Q hold at 4650, including \(.006N-30\cdot646>3m\). Use the same initial allowance 755. **COMPUTED cross-check** by python3 -I work/audit.py, output work/audit.out, including numerical substitutions from earlier sections.

**PROVED.** Replace the charge allowance of Q by \(.260B_0\). Use \(r\ge7\) and the same two maximal cores. Work in H' as defined there. Every nonempty subset of its initial exterior has more than \(1.334\) incident edges per vertex, by inclusion-minimal maximization. This applies also to vertices outside \(U_1\) in H', since the initial permanent set is inside S.

For each counted edge from S with other end v outside both cores, grow a connected set of **four** vertices from v in \(H'-U_1\), using tree edges. This cannot reach \(U_2\) in four vertices, since then the prefix from S up to the first entry into \(U_2\) gives a nonempty supported addition of size at most three, avoiding Y. Indeed \(Y\setminus\{x\}\subset U_1\) and x is absent. A cycle in the grown set gives a supported addition of size at most four to \(U_2\), taking a shortest stem from v to that cycle and the edge from S. Consequently if growth fails there is a tree component of order at most three in \(H'-U_1\). It is supported relative to \(U_1\) by minimum degree in H', ruling out orders one and two. At order three the two leaves of the path have exactly one edge each to \(U_1\) by minimum degree and maximality. The middle has none since otherwise it and one leaf give a supported pair. Thus the three vertices have only four incident edges in H', contradicting \(3\cdot1.334>4\).

Four-vertex trees for distinct starting edges are disjoint. At an intersection take the two tree prefixes from their respective exterior starts to a meeting minimizing total depth. They share only the meeting vertex. Together with the starting edges this gives a supported addition to \(U_2\) on at most seven exterior vertices. When both start at the same vertex of S, their different first edges and the prefix choice make the resulting cycle simple. This is the required contradiction. Thus the degree sum bound of Q improves to \(n/4+2\cdot.005N\le.260N\).

In the first-violation check of Q, if \(r<7\) force at least seven active by the same string or singleton steps. At most six noncharged support steps occur including the forced ones. More precisely the cost per unit of increase before the last forced step is at most 530, since \(8D-6=530\), the singleton shortcuts cost less, and circular deletion increases by at least two. The last forced step itself costs at most 530 even for a pair. Thus the trial and check cost at most
\[
 755+6\cdot530+\lceil.260\cdot1727\rceil+72+108=4565 .
\]
Before any forced step use five in place of six. This leaves more than \(.1m\) exterior vertices, sufficient for the minimum-degree estimate of Q since \(.066N/(.1m)<N/1727\) and \(3.008N/(1.5m)<N/1727\). Pending plus active order stays below cap. All other steps, including the unused support provision for a late trial, are identical to Q. The final total bound becomes
\[
 755+3336+108+\lceil.260\cdot1727\rceil=4649 .
\]
This completes the asserted cutoff.

## U. Final endpoint refinements

**PROVED with COMPUTED bounds.** The full theorem holds from \(m=4627\). In T use the same support recurrence (first row of Q with extra allowance 56), now with \(B_0=1683\), light threshold \(.0631N\) and small-set bound \(.0044N\). **COMPUTED** endpoint checks in work/audit.py and work/audit.out. Indeed \(2^{26/2312}<1.0079\) gives \(e(H)\le n+.504N\), so \(16(.0631N-2)>1.008N\) still bounds the heavy count by 15. The small-set fraction from M is at most \(13/4627+(1.62\cdot159)^2/(2\cdot4627^2)<.0044\). Surplus after the deduction exceeds
\[
 (.166-.0631-164/1683-3/4627-.0044)N>.0003N.
\]
This pays for the contracted root and still guarantees order at least m before contraction by the bound on small sets. The denominator in I is now \(.0631N-16\), giving \(\sum(a_t-1)<16\), thus at most 15. Hence \(T_0\) has order at most 135. For Q's relative witness the four starts at depth \(2U+5\) use at most \(4(2(2U+5)-2)\) vertices besides the two neighbours, by the breadth-first count. Including the option gives \(16U+35\). Thus the initial allowance is \(135+160+416+35=746\). The bound on outgoing edges in T gives coefficient \(.25+2\cdot.0044=.2588\). All trials still fit using the same upper estimates as in T, since \(4627-(4565-530)>.1\cdot4627\), and the forced minimum degree test is weaker with smaller \(B_0\). Q's pair selection still has \(.006N-30\cdot646>3m\). Therefore the final bound is
\[
 746+3336+108+\lceil.2588\cdot1683\rceil=4626.
\]
This gives the asserted cutoff \(k_0=4625\).

**PROVED with COMPUTED bounds** for the smaller orders. Extend the second column of N by taking its maximum with the following row endpoints.
\[
\begin{array}{c|rrrrrrr}
 m&71&72&73&74&75&76&77\\ \hline
 n&338&356&363&368&374&378&384
\end{array}
\]
**COMPUTED** by python3 -I work/capfive.py, using work/short.py and work/smallcap.py, output work/capfive.out. The certificate lines marked passes have the same columns as N following m. All use \(h=6\). Reserve at most five vertices altogether and stop at \(r=5\). In the charge-recurrence numerators replace n by \(n-b\), since a closed core of size u has at most \(n-u\) edges leaving, and \(e\le A-7(b-u)\) absorbs the difference. Use \(\lambda=W/5\). In all three increment methods replace the maximum increment \(r+1\) by \(\min(r+1,5-r)\), using the actual g for the segment bounds. These require only that the exterior count exceed this new maximum when whole reservation is unavailable. The first trial charge is covered as in N. Even equality of total cost with m is sufficient, since a permanent set with all its reservations at size m is already forbidden.

This proves the ninth formula of N from \(k=69\) and the tenth formula of O from \(k=70\). Indeed for \(m=71\) the first endpoint equals \(5m-17\); subsequent endpoints are exactly \(b+Q_{10}\) from the claimed formula and include the ninth. All of O's metric and restoration checks apply unchanged at \(a\ge7,\ k\ge70\), including \(2.4<k/20\) and \(21k/145>3.4\).
