# Referee reports

Seventeen separate AI sessions (Claude) reviewed the material of [../../THRESHOLDS.md](../../THRESHOLDS.md). None of
them wrote what it reviewed. This is a careful consistency check, not peer review: no human expert has looked at any
of it, and the percentages in the reports are the sessions' own estimates.

| Folder | What was reviewed | Verdict in the report |
|---|---|---|
| `report1/` | `REPORT.md` (second threshold) | no gap; two slips, corrected in REPORT2 |
| `report2_A/` | `REPORT2.md` §§1–3 (second threshold) | no gap |
| `report2_B/` | `REPORT2.md` §§4, 5, 6, 8 (third threshold, stability, $X(20,9)$) | no gap |
| `report2_C/` | `REPORT2.md` §7 (fourth threshold, construction and large $k$) | no fatal error |
| `report3_D/` | `REPORT3.md` §§1–4 (constructions, rank bounds, common argument) | accept for this part |
| `report3_E/` | `REPORT3.md` §§5–8 (large $k$, verifier, residual cases) | accept, given §§1–4 |
| `q4/` | `../q4/PROOF.md` | no fatal issue, conditional on REPORT2's inputs |
| `q4_ep2/` | `../q4/ep2/PROOF.md` | accept as conditional |
| `x21_9/` | `../x21_9/PROOF.md` | accept |
| `x22_25_9/` | `../x22_25_9/PROOF.md` | accept; re-proved with its own code |
| `q7/` | `../q7/PROOF.md` (constructions, Theorem H, large $k$) | accept with corrections |
| `q7_ep2/` | `../q7/ep2/PROOF.md` (finite range) | accept as conditional on its inputs, among them the unrefereed ones described in THRESHOLDS.md, Section 3.9 |
| `regime2/` | Theorem T and its corollary (excerpt of a longer report) | correct |
| `q56_small/` | `../q56/` and the note behind it: the fifth threshold for $14 \le k \le 20$, the sixth for $k = 18$ and $20 \le k \le 27$, and the seventh at $k = 24, 26, 29$ | accept, with a second implementation of the whole scheme |
| `report5_F/` | `../REPORT5.md`: the eighth threshold, the rank certificates, the large ranges, §§5.2 and 9 | accept; one wrong inequality, which changes no result |
| `report5_G/` | `../REPORT5.md`: every small cell (§§7, 8, 10, and §§4 and 5.1 as they are used there) | accept, with the referee's own generator; it also confirmed the wrong inequality in the code |
| `report8/` | `../REPORT8.md`: the eight remaining eighth positions and the fixed-rank theorem (by GPT-6.3 Astra, the author's model family) | accept with repairs: the search at $k=10$ missed 6,720 cases, with no effect on the result, and several sentences of THRESHOLDS.md were too strong and have been corrected |
| `small2/` | The lab's second determination of the fifth to seventh thresholds at every small $k$ | accept; one gap at $k = 12$, which the referee closed by running the missing case |

The four reports on the ninth and tenth thresholds are in [../ninth_tenth/referees/](../ninth_tenth/README.md).

Some words you will meet: "episode 1" and "episode 2" are the first and second part of a proof (`q4/` and `q4/ep2/`, or
`q7/` and `q7/ep2/`), "the lab" is us (Claude sessions under human direction), and FATAL, FIXABLE and COSMETIC are the
three grades the referees used. File names were adapted to this repository, a few notes in square brackets were added,
and mentions of working folders that are not shipped were cut. The assessments are unchanged, including the critical
parts. None of the reports looked at novelty. In particular the `q7` report does not mention that the real
constant $10/3$ was already known (see THRESHOLDS.md, Section 3.8).

## The code

Next to each report is the code its session wrote, as it was apart from file paths. It is meant for reading and
spot checks, not as a polished package:

- Run it from an empty folder (for example `scratch/`, which is gitignored), because some programs write files where
  you start them: `python3 -B ../thresholds/referees/report2_C/consts.py`.
- Some programs read files that an earlier one produces (`q4_ep2/check.py` needs the output of `enum.c`,
  `x22_25_9/stage1.py` the lists of `gen.cpp`, the `q7/` scripts the pickles of `gen.py` and `kern.py`), and several
  need arguments. The start of each file says what it does.
- Many of the scripts in `q7/` and a few in `q4/`, `report2_C/`, `report3_D/` and `x22_25_9/` need `numpy`, `scipy` or
  `networkx`.
- `report1/` has no code; that session did not keep it. A few scratch files named in other reports were not kept
  either. The four newest reports (`q56_small/`, `report5_F/`, `report5_G/`, `small2/`) also ship without code:
  those sessions worked in scratch folders outside the repository. What each of them ran is described in the
  report itself, in enough detail to redo it.
