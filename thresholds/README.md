# Material for THRESHOLDS.md

The statement, the status of every claim and the commands are in [../THRESHOLDS.md](../THRESHOLDS.md). This folder
holds the proofs, the programs that check their finite parts, and the referee reports. Everything here was produced
by AI systems (Claude and GPT-6.3 Astra) under human direction. No human expert has checked it and none of it is
in Lean.

| Where | What |
|---|---|
| `REPORT.md`, `REPORT2.md`, `REPORT3.md` | The proofs by GPT-6.3 Astra (OpenAI), as written: second threshold; second to fourth; fourth to sixth |
| `verify.py`, `check.py` | Programs of REPORT.md |
| `verify2.py`, `audit2.py` | Programs of REPORT2.md |
| `verify3.py`, `kernels3.py` | Programs of REPORT3.md |
| `materials/exact_1.md` | The 105 exact values the programs read (computed by the solver in `../exact/`) |
| `q4/`, `q4/ep2/` | Second, independent proof of the fourth threshold for $k \ge 8$: `PROOF.md` and programs |
| `x21_9/` | The case $k = 7$ of the fourth threshold: $X(21,9) = 44$ |
| `x22_25_9/` | $k = 7$, fifth and sixth thresholds: $X(22,9), \dots, X(25,9)$ |
| `q7/`, `q7/ep2/` | Seventh threshold: kernels, constructions, shrink lemma, finite range |
| `q56/` | A program that `q7/ep2/s7.py` imports. Its own results on the fifth and sixth thresholds are unrefereed and not claimed |
| `regime2/` | Search program behind the examples for the parity theorem (Theorem T, proved in THRESHOLDS.md) |
| `referees/` | The thirteen AI referee reports and the code those sessions wrote |

## Reading the three reports

- They number their formulas with `\tag`, and some formulas contain `\{ \}` or a `<` without spaces. GitHub does not
  render all of that, so they are best read in a Markdown viewer with full LaTeX support (or as plain text). We left
  them as Astra wrote them.
- They were written in a different folder: `work/verify2.py` there is `thresholds/verify2.py` here, and so on. The
  programs find their files themselves, so you can start them from anywhere. Names such as `PROMPT.md`,
  `materials/Erdos614_uniform.md` (now [../PROOF_ALL_K.md](../PROOF_ALL_K.md)), `materials/plateau2_1.md`,
  `materials2/` and `materials3/` are the prompt and background files Astra was given: our earlier attempts and
  referee reports. The referee reports are in `referees/`.
- `REPORT.md` is the first version and is kept for the record. Its referee found two small slips, which REPORT2
  corrects. The start of REPORT3 lists the corrections to REPORT2. For the second threshold please read REPORT2.

Compared with what the referees saw, only paths, comments and the name of the C compiler were changed in the
programs, with two exceptions. `x22_25_9/cell.py` now stops if its helper program crashes, as the referee asked. And
`q7/ep2/s7_inputs.py` is new: we wrote it for this release to find out which small cells of the seventh threshold
depend on unrefereed input, so no referee has seen it (it only removes inputs from `s7.py`).
