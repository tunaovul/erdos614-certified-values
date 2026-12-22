# Changes for the section N repair

## Code

[In this repository the programs are in `../programs/`. They open `thresholds/ninth_tenth/programs/...` instead of `work/...` and run from the root of the repository; apart from those paths and the comments that name them, they are as described here. `prerepair.py` and its output `short_prerepair.out` are new: they rebuild the pre-repair short.out that recheck.py compares with.]

Two lines changed:

| file | line | old | new |
|---|---|---|---|
| smallcap.py (inside cap()) | 40 | `v=(25*t-1)//12` | `v=128*(t-1)//59  # corrected: largest v with ceil(59v/128)<T` |
| short.py (inside certificate()) | 43 | `v=(25*t-1)//12` | `v=128*(t-1)//59  # corrected: largest v with ceil(59v/128)<T` |

- The comment avoids every substring that capfive.py and lastrows.py replace in short.py's source.
- No other line of any program changed.
- These copies are byte-identical to the author's originals: capfive.py, ends.py, lastrows.py, audit.py, tenth.py, reduce.py, ten.py, excess.py, dual.py, z.py.
- Programs that use the changed lines:
  - through cap() or short.py: short.py, capfive.py, ends.py, lastrows.py;
  - through short.out: audit.py, tenth.py, reduce.py.
- No other program of the author's calls smallcap.py's cap() or reads short.out. contact.py, pending.py and shelf.py only have a local variable named `cap`. merge.py was not run, because it rewrites tenth.py.

## Reruns (one at a time, in this order; all exit 0, the longest 16 s)

| program | output vs the author's *.out |
|---|---|
| short.py | 141 rows changed (m = 60…202, the rows with T ≤ 18). 110 endpoints are larger, none smaller, max T still 30. Rows m ≥ 203 are identical, among them m = 740 (n = 124713). |
| capfive.py | Same rows. A is smaller by 19 (T = 13) or 21 (T = 14), and totals are equal or smaller. All 13 rows used for k = 69…75 pass with total < m. Two new "passes" lines, m = 70, n = 333 and m = 71, n = 352, both with total = m. These rest on U's equality relaxation and are **not** claimed anywhere; I did not add them to the text. |
| ends.py, lastrows.py | A smaller by 19 or 21, totals never larger, passes lines 4→5 and 11→11. Not cited in EXPLICIT.md. |
| audit.py | identical |
| tenth.py | identical |
| reduce.py | identical except the timing field 1.3 → 1.31 |

## New check files (not part of the certificate chain)

- `../programs/bound.py`, `bound.out`: exact check of 5/128, 69/128 and 59/128 (brute force over 2^8 patterns), of the defining properties of the old and new v for 6 ≤ T ≤ 100, and of the alternative p = 43/100.
- `../programs/recheck.py`, with outputs recheck.out (corrected bound) and recheck_plain.out (sensitivity without integer rounding). It checks:
  - every old and every new short.out row with the corrected cap();
  - the 13 section U rows;
  - the order slack for Q_9 (5m − 17) and Q_10 (5n ≥ 26k − 28);
  - the certificate exactly at the needed order.

## Text ([SECTION_N_FIXED.md](SECTION_N_FIXED.md), part 3; EXPLICIT.md itself was not edited)

1. Section N, "Small-set bound underlying a row". The sentence below was replaced by a version with the bound ⌈59u/128⌉ and its reason: permanent vertices need repair too, so the expected final fraction is 1/2 + 10/256 = 69/128, and the removal count is rounded up to an integer. The formula changes to v = ⌊128(T−1)/59⌋. The proof is in part 1 of the same file.
   - Old: "Minimum degree eight in a set below m now permits at least .48 times its order in independent removals, by C's random argument choosing the permanent set with probability 1/2, with expected final fraction at most 1/2+5/256. Put v=⌊(25T−1)/12⌋."
2. Section N, first paragraph. The cited endpoints now match the rerun short.out:
   - old: "358,447,830,2476,13625,37531"
   - new: "364,447,831,2487,13625,37531" (m = 75, 80, 100, 150, 300, 449).

No other text needs a change:
- Line 34 (n = 124713 at k = 738): row m = 740 is unchanged.
- U's endpoint table (338, 356, 363, 368, 374, 378, 384): all rows still pass.
- O's "covered by N (row check in tenth.py)": the assertion holds.
- B's table row ".09 | .48 | .067" is an unrelated α.
- C's constant (2·.65 + 14·.35)·.65^13 is correct: `../programs/bound.py` gives .3729 < .38.
- No other sentence uses the .48 figure or the old v.
