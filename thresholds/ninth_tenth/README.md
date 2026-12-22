# Material for the ninth and tenth thresholds

The statements, their status and what they rely on are in [../../THRESHOLDS.md](../../THRESHOLDS.md), Sections 3.11
and 3.12. In short: $`Q_9(k)=4k-8`$ for every $`k\ge 69`$, and $`Q_{10}(k)=(42k+v_r)/10-9`$ for every $`k\ge 70`$,
with $`r=k\bmod 10`$ and $`v=(0,18,16,24,12,20,8,16,14,12)`$; the saving at these positions is exactly 9 and 10.
Everything here was produced by AI systems (Claude and GPT-6.3 Astra) under human direction. No human expert has
checked it, it has not been peer reviewed, and none of it is in Lean.

| Where | What |
|---|---|
| `NINTH_opus.md` | Claude Opus 5.5: the ninth threshold for every $`k\ge 738`$, the construction for every $`k\ge 40`$, the least order of a graph of girth $`\ge k`$ and rank 9, and the classification of the optimal rank-9 metric graphs. Its programs are **not** shipped here |
| `NINTH_astra.md` | GPT-6.3 Astra: the ninth threshold for every $`k\ge 3200`$, found independently, and the saving exactly 8 at $`Q_8`$ for $`17\le k\le 23`$. Its programs are **not** shipped here |
| `EXPLICIT.md` | GPT-6.3 Astra: the ninth threshold for every $`k\ge 69`$ (Sections N, U) and the tenth for every $`k\ge 70`$ (Sections O, U). It also contains a description of the whole clique regime for $`k\ge 4625`$ and finite search formulas for $`Q_{11},Q_{12},\dots`$, which both referees marked GAP and which THRESHOLDS.md does not claim. Its Section N has an error, corrected in `repair/` |
| `repair/SECTION_N_FIXED.md` | The corrected small-set bound with its proof, the recheck of every certificate, and the corrected text of Section N |
| `repair/CHANGES.md` | Exactly what changed in the programs (two lines) and what each rerun gave |
| `programs/` | The programs of EXPLICIT for Sections N, U and O, after the repair, with their outputs |
| `referees/` | The four referee reports, listed below |

## Who checked what

Each report was refereed by a model of the other family than its author. The percentages are the referees' own
estimates.

| Report | Author | Referee (file) | Verdict |
|---|---|---|---|
| NINTH_opus | Claude Opus 5.5 | GPT-6.3 Astra (`referees/ninth_opus_by_astra.md`) | $`Q_9=4k-8`$ for $`k\ge 738`$: CORRECT, 99%. The classification: CORRECT WITH REPAIRS (17 singleton $`K_{4,4}`$ faces, not 18; the threshold does not use it) |
| NINTH_astra | GPT-6.3 Astra | Claude Opus 5.5 (`referees/ninth_astra_by_opus.md`) | $`Q_9=4k-8`$ for $`k\ge 3200`$: CORRECT, 93%. Saving 8 at $`Q_8`$ for $`17\le k\le 23`$: CORRECT WITH REPAIRS, 82% (one pruning test in `free.py`; the referee's rerun with the fix gives identical counts) |
| EXPLICIT | GPT-6.3 Astra | Claude Opus 5.5 (`referees/explicit_by_opus.md`) | $`Q_9`$ for $`k\ge 69`$ and $`Q_{10}`$ for $`k\ge 70`$: CORRECT WITH REPAIRS, 80% each. Regime for $`k\ge 4625`$ and the later thresholds: GAP |
| EXPLICIT | GPT-6.3 Astra | Claude Fable 5.2 (`referees/explicit_by_fable.md`) | $`Q_9`$: CORRECT WITH REPAIRS (95% for $`k\ge 448`$, 85% for $`78\le k<448`$, 70% for $`69\le k\le 75`$). $`Q_{10}`$: CORRECT WITH REPAIRS (93% for $`k\ge 448`$, 85% for $`83\le k<448`$, 65% for $`70\le k\le 75`$). Regime and later thresholds: GAP |

The repair that both referees of EXPLICIT asked for is applied in `programs/` (see `repair/`). It is the one the
Opus referee proposed; the Fable referee's alternative is checked in `programs/bound.py` but not used. The repair,
`recheck.py`, `bound.py` and `prerepair.py` came after the two reports, so no referee has read them.

## Running the programs

Run them from the root of the repository, one at a time, with Python 3.10 or newer (standard library only) and
assertions on. Each prints to standard output; the shipped output is the `.out` file of the same name. To compare,
write to `scratch/`, which is gitignored:

```sh
mkdir -p scratch
P=thresholds/ninth_tenth/programs
python3 -I $P/short.py > scratch/short.out          # 16 s  Section N: one certificate row for each m = 60..850
python3 -I $P/capfive.py > scratch/capfive.out      # 1 s   Section U: rows for m = 67..77, "passes" for m = 70..77
python3 -I $P/ends.py > scratch/ends.out            # 2 s   a variant of U, not cited in EXPLICIT
python3 -I $P/lastrows.py > scratch/lastrows.out    # 1 s   another variant, not cited
python3 -I $P/audit.py > scratch/audit.out          # 1 s   arithmetic of several sections, "short checks passed"
python3 -I $P/tenth.py > scratch/tenth.out          # 3 s   Section O: excess search on Z and the ten constructions
python3 -I $P/reduce.py > scratch/reduce.out        # 3 s   the same search through excess.py, same counts
python3 -I $P/bound.py > scratch/bound.out          # 1 s   the repaired constant 5/128 = 10/256, by brute force
python3 -I $P/prerepair.py > scratch/short_prerepair.out      # 16 s  short.out as it was before the repair
python3 -I $P/recheck.py fixed > scratch/recheck.out          # 2 s   every certificate with the repaired bound
python3 -I $P/recheck.py plain > scratch/recheck_plain.out    # 2 s   sensitivity: the bound without rounding
for f in short capfive ends lastrows audit tenth reduce bound short_prerepair recheck recheck_plain; do
  cmp -s scratch/$f.out $P/$f.out && echo "$f same" || echo "$f differs"; done
```

All of them should print `same`, except `tenth` and `reduce`, whose second and eighth lines end with a running
time. The programs that read files (`audit.py`, `tenth.py`, `reduce.py`, `recheck.py`) read the shipped
`programs/short.out` and `programs/short_prerepair.out`, not the new ones.

- `smallcap.py` (the small-set cap and the dense-core test), `ten.py` (circuit lists and an exact packing LP),
  `z.py`, `dual.py` and `excess.py` are libraries that the programs above load. Run on its own, `excess.py` is an
  older, slower version of the search in `reduce.py`; it stops with `TimeoutError` after about 35 seconds, by
  design, and is not part of any certificate.
- `recheck.py` reruns every row of the old and the new `short.out` with the repaired bound, the Section U rows for
  $`k=69,\dots,75`$, and the order slack for both thresholds. Its `plain` mode drops the integer rounding of the
  repaired bound, to show where the rounding is needed (only at $`k=69`$).
- `prerepair.py` is new: the original pre-repair output was not kept with this material, so it rebuilds it by
  putting the two repaired lines back. The result reproduces every figure that the repair notes quote for the old
  file (141 changed rows, all with $`m\le 202`$; the old endpoints 358, 447, 830, 2476, 13625, 37531), and
  `recheck.py` prints exactly the stored `recheck.out` and `recheck_plain.out` from it.

## What is not here

- The programs of NINTH_opus (`gen.c`, `lpc.c`, `face.c`, `prim.c`, `exact23.py`, `face.py`, `verify9.py`,
  `verify_small.py`, `k44check.py`, `scan5.py`, `scan4.py`, `tailcheck.py`, ...) and of NINTH_astra (`graphs.py`,
  `pack.py`, `catalog.py`, `check.py`, `free.py`, `witness.py`, `controls.py`). So the ninth threshold for
  $`k\ge 738`$ and for $`k\ge 3200`$, and the saving at $`Q_8`$ for $`17\le k\le 23`$, cannot be re-run from this
  repository.
- The programs of EXPLICIT for its other sections: `survey.py` (the 455 cubic kernels of rank 10 and girth at least
  5, and the value $`\sigma_{10}=21/5`$), `padding.py`, `fractions.py`, `arcs.py`, `pending.py`, `contact.py` and
  `intermediate.py`. Of these only `survey.py` is needed for the tenth threshold; both referees ran it and checked
  its result with their own code.
- The referees' own programs. Each report says what its session ran.
- `REGIME.md`, an earlier unrefereed note that EXPLICIT quotes in a few places (the referees could not see it
  either, and the Fable referee re-derived the parts that the ninth and tenth thresholds use), and `KOCH.tex`, the
  LaTeX source of Koch's *Subgraphs of minimum degree two and Erdős problem 614*, version 4
  ([Zenodo 25134963](https://zenodo.org/records/25134963), CC BY 4.0, unrefereed).

## Reading the files

- The three reports are as their authors wrote them. Their line numbers are unchanged, because the referee reports
  cite them. They were written in other folders: `work/short.py` in EXPLICIT is `programs/short.py` here, and the
  `work/` files of NINTH_opus and NINTH_astra are not shipped. "PROMPT.md", "THRESHOLDS.md" and "REPORT8" are the
  task file and the versions of [../../THRESHOLDS.md](../../THRESHOLDS.md) and [../REPORT8.md](../REPORT8.md) the
  authors were given.
- Known corrections to the reports, all from the referees: EXPLICIT Section N, the small-set constant (repaired, see
  `repair/`); NINTH_opus Theorem 4, 17 singleton $`K_{4,4}`$ faces instead of 18; NINTH_opus Section 3, the
  "minor point" about REPORT8 is wrong, REPORT8's bound was right; NINTH_astra line 208 and `free.py`, the case-3
  test should read $`2(b-z-c)>lP`$. None of them changes a result.
- In EXPLICIT, $`b=m-1`$ and "jumps" are the thresholds. "PROVED", "COMPUTED" and "QUOTED" are the labels its
  author used; QUOTED steps come from Koch's version 4, from REGIME.md, or from the two ninth-threshold reports.
- The kernel called "kernel 21" in NINTH_opus and "graph 9" in NINTH_astra is the same graph (we checked the
  isomorphism afterwards); the two reports found it separately.
- The referee reports were adapted as in [../referees/](../referees/README.md): file names were changed to the
  names used here, a note in square brackets was added at the top of each, and mentions of working folders and
  machine paths were cut. The assessments are unchanged.

Compared with what the referees ran, the programs differ only in the paths they open
(`thresholds/ninth_tenth/programs/...` instead of `work/...`), in the comments naming them, and in the two repaired
lines. Every changed program was rerun from the root of the repository and gives the same output as before
(apart from timing fields), and `excess.py`, `dual.py` and `z.py`, which have no stored output, give the same
output as the originals.
