> Report of a separate AI referee session, excerpt. The session reviewed a longer document; only the parts about Theorem T and Corollary T1 of THRESHOLDS.md are kept, because the rest concerns statements that are not in this repository. (One of those, on core orders in windows, was found to be false as stated and had to be corrected.) In the numbering of THRESHOLDS.md, "Lemma I" is Steps 1 and 2 of the proof, and G is the graph called H there.

# Referee report on Theorem T and Corollary T1 (Erdős #614)

Date: 2026-12-18. Independent referee; no network, no installs. Code of this review: `thresholds/referees/regime2/` (`full.c`, `iso.c`, `rnd.c`, `chain.py`). Nothing here is a Lean proof.

**Verdict on this part:** Theorem T, Corollary T1 and Lemma I are correct as far as I can check; I found no gap in them. No FATAL or FIXABLE issue concerns them.

## Remarks (cosmetic)

- C3. Theorem T: the bound (3n−g)/2 is not always attained for g ≥ 5 (n = 7, g = 5: maximum 7, bound 8; also n = 9, g = 5 and 7; n = 10, g = 5 and 8; n = 11, g = 5, 7, 9). Only the inequality is claimed, so this is fine, but do not call it sharp for every girth. For g = 3 and g = 4 it is attained for every n ≤ 11.
- C4. Corollary T1, q ≥ 3: correct (every increment is a multiple of q, hence ≥ q; the first cycle has g ≡ 0 mod q). The bound (1+1/q)n is not attained in the range I enumerated (for example q = 3, n = 9: maximum 10, bound 12).

## Theorem T and corollaries

Proof read line by line.

- Lemma I(a): parallel edges of Γ can only be at z (G is simple), so some w has two neighbours in S. Correct.
- Lemma I(b), z on Z: Z chordless in Γ, so U is an induced path x₁…x_q, q = g−1 ≥ 2, interior vertices have no neighbour in S, and the ends have exactly one each because Γ is simple. q+1 edges, every vertex of U has two neighbours in S ∪ U. Correct.
- Lemma I(b), no shortest cycle through z: U is an induced cycle of G; two vertices of U adjacent to S at cycle distance d ≤ ⌊g/2⌋ give a cycle through z of length d+2 ≤ ⌊g/2⌋+2 ≤ g for every g ≥ 3, which would be a shortest cycle through z. Correct. At most q+1 edges.
- Theorem T: e(S) ≤ g + Σ(q_i+1) ≤ g + (3/2)(|S|−g), forest part e(Γ) ≤ |W|, total ≤ (3n−g)/2. Correct. The "equivalently" reformulation of tightness is correct (checked by machine for n ≤ 7 as well).
- Corollary T1: residue class ⇒ tight is immediate. All-even: every cycle is a core, so g ≥ 4; for odd n, |S| is even so W ≠ ∅ and the forest term loses another 1/2. Correct.

Brute force (all reran from my own code, not regime.c):
- `full.c`: every labelled graph on n = 3..7 vertices (2²¹ graphs at n = 7). For each graph: all cores, both definitions of tight, girth, set of core orders. Checked: the two definitions agree; tight ⇒ 2e ≤ 3n − g; not tight ⇒ two cores of consecutive orders; orders in one class mod q ⇒ tight, e ≤ 3(n−1)/2, and qe ≤ (q+1)n for q ≥ 3; all-even bound. **0 violations.**
- `iso.c`: tight graphs are closed under deleting vertices, so all tight graphs on n vertices come from tight graphs on n−1 vertices by adding one vertex. Enumerated all of them for n ≤ 11 (12319 graphs at n = 11, duplicates possible, no class lost). **0 violations of e ≤ (3n−g)/2 and of the q ≥ 3 bound.** Maxima agree with `full.c` for n ≤ 7.
- Equality: maximum over tight graphs = ⌊3(n−1)/2⌋ for every n ≤ 11. All cores even: 4, 5, 7, 8, 10, 11, 13, 14 for n = 4..11, equal to (3n−4)/2 or (3n−5)/2 every time. All cores odd: 3, 4, 6, 7, 9, 10, 12, 13, 15 for n = 3..11, equal to ⌊3(n−1)/2⌋ every time. These agree with the document's search values at n = 8..11 and are now exact there.
- `rnd.c`: random maximal tight graphs (random edge order, keep an edge iff still tight), n = 10, 12, 13, 14 with 3000, 3000, 1500, 600 trials. **0 violations**; the maximum reached is 13, 16, 17, 19 against ⌊3(n−1)/2⌋ = 13, 16, 18, 19.
- The n = 17 all-odd miss in `regime2/out_parity.txt` is a search miss: the windmill on 17 vertices has 24 edges and core orders 3, 5, …, 17 (`regime spec`). The two "Reproduce" commands give 16 and 18 as stated.

Literature judgement (no search done): I do not know this statement in this form; the proof is the standard ear-counting argument (ears with at least two interior vertices give at most 3n/2 edges), so it may well be folklore or implicit in work on graphs without chorded cycles, and should be described as "not found", not as new.

## Confidence

| statement | confidence that it is correct |
|---|---|
| Lemma I | 98% |
| Theorem T | 98% |
| Corollary T1 (all three parts) | 97% |
