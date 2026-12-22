# Erdős Problem #614: $f(2k+1,k)$ for every $k$, and exact small values

[Erdős Problem #614](https://www.erdosproblems.com/614) asks for $f(n,k)$, the least number of edges of a
graph on $n$ vertices in which every set of $k+2$ vertices induces a subgraph of maximum degree at least $k$.

**Theorem.** For every $k \ge 2$:
- $f(n,k) = \frac{(n-k-1)(n+k-2)}{2}$ for $k+2 \le n \le 2k$, and
- $f(2k+1,k) = \frac{3k^2-k}{2} - 1$.

The proof is an induction on $k$, written out by hand in [PROOF_ALL_K.md](PROOF_ALL_K.md). Its base cases
($k \le 7$) are exact values computed by the two solvers in this repository. As far as we know, the value at
$n = 2k+1$ was known before only for $k \le 13$ by computer (Shmalo's tables for $k \le 6$, our own
computation below for $7 \le k \le 13$) and for large $k$ in unrefereed preprints (Caleshu for $k \ge 660$;
Koch, Henriksson and Yu for larger $k$), so the range $14 \le k \le 659$ appears to be new. The band
$n \le 2k$ was already claimed for all $k$ by Caleshu with a different argument (unrefereed); ours is an
independent proof of it.

**Status:** the induction step is a hand proof. Two separate AI referee sessions that did not write it went
through it line by line, wrote their own tests, and found no gap. The base cases are computer-checked by two
independently written solvers. It has not been peer reviewed, no human expert has checked it, and it is not
formalized in Lean, so please read it as a claim. If you find a problem I'd really like to hear about it (open
an issue).

In short: take complements, so a counterexample is a graph with many edges and no $k+2$ vertices inducing
minimum degree $\ge 2$. It splits into a piece $S$ on $k+1$ vertices of minimum degree $\ge 2$ and the rest $U$.
Using the theorem for smaller $k$, a side with $N$ vertices and more than $N^2/4$ edges contains such sets of
every size from 3 up to at least about $N/2$ (Mantel, the $C_4$ bound, and averaging over the boundary case).
Then the other side has none in a whole window of sizes, which forces it to be a cycle or a small dense piece
with one path attached, and the edges no longer add up to more than the bound.

## Beyond $n = 2k+1$: the first ten thresholds

For fixed $k$, write $q = n-k-1$ and compare $f(n,k)$ with the baseline $F(n,k) = \frac{(n-k-1)(n+k-2)}{2}$. The
saving $F - f$ starts at 0 and goes up in steps as $q$ grows. The theorem above is about the first step, at $q = k$.
[THRESHOLDS.md](THRESHOLDS.md) collects what we have on the first ten. Let $Q_j(k)$ be the first $q$ with saving at
least $j$, and let $[P]$ be 1 if $P$ holds and 0 otherwise.

| $j$ | $Q_j(k)$ | for |
|---|---|---|
| 1 | $k$ | every $k \ge 2$ |
| 2 | $\lceil 3k/2 \rceil - 1$ | every $k \ge 4$ |
| 3 | $2k-2$ | every $k \ge 6$ |
| 4 | $\lceil 9k/4 \rceil - 3 + [k \equiv 3 \pmod 4]$ | every $k \ge 7$ |
| 5 | $\lceil 8k/3 \rceil - 4 + [k \bmod 6 \in \lbrace 1,3 \rbrace]$ | every $k \ge 7$ |
| 6 | $3k-5$ | every $k \ge 8$ except $k = 10, 14$ |
| 7 | $\lceil 10k/3 \rceil - 6 + [k \text{ odd}]$ | every $k \ge 9$ except $k = 10, 14$ |
| 8 | $21a + (0,6,8,12,15,20)_r - 7 + [r \in \lbrace 2,4 \rbrace]$, where $k = 6a+r$ | $k = 8$ and every $k \ge 15$ |
| 9 | $`4k-8`$ | every $`k \ge 69`$ |
| 10 | $`42a + (0,6,10,15,18,23,26,31,35,39)_r - 9`$, where $`k = 10a+r`$ | every $`k \ge 70`$ |

At each exception the threshold is one higher than the formula, except $Q_8(10)$, which is two higher. Below those
ranges the formulas fail too, and all eight positions are now known for every $2 \le k \le 14$ as well; the table is
in THRESHOLDS.md, together with the reason every failure happens (at those $k$ the best metric graph has no integer
realisation without a cycle of length exactly $k+2$). Below $`k = 69`$ the ninth and tenth positions are known only
at $`k = 2, 3, 4`$, where the tables give $`Q_9 = 9, 9, 13`$ and $`Q_{10} = 10, 10, 15`$. The saving is exactly 9 at
$`Q_9`$ and exactly 10 at $`Q_{10}`$ in the ranges of the table.

**Status:** a claim, not a checked theorem. No human expert has checked any of it and none of it is formalized in
Lean. The second, third, fifth, sixth and eighth thresholds were proved by GPT-6.3 Astra (OpenAI), the fourth by
Astra and a second time by Claude, and the seventh by Claude for large $k$ and by Astra at small $k$; Claude also
determined the fifth to seventh at every small $k$ a second time, with its own programs, and the two sides agree
everywhere. All of this starts from the theorem and the tables of this repository; the ninth and tenth thresholds
do not need them. The ninth was derived twice, by Claude Opus 5.5 for $`k \ge 738`$ and by Astra for
$`k \ge 3200`$; Astra then brought it down to $`k \ge 69`$ and found the tenth. Each of those three reports was
refereed by a model of the other family (Astra for Claude's, Claude Opus 5.5 and Claude Fable 5.2 for Astra's), with
confidence estimates from 65% to 99% depending on the range. None of the errors they found changes a result; the one
inside a certificate, a wrong constant in Astra's extension, was repaired and every certificate rerun. Seventeen
separate AI sessions refereed the material up to the eighth threshold and four more the ninth and tenth; their
reports are included, and THRESHOLDS.md says for each statement how it was checked and what it depends on. One
report, which carries eight of the eighth-threshold values and a general theorem about fixed rank, was checked
later, and only by a session of the author's own model family. THRESHOLDS.md marks it.

**Compared with others:** Henriksson claims the first six formulas for $k \ge 2^{16}$, and Koch determines every
fixed threshold for large $k$ (from $k+2 \ge 65536$ on) in terms of certain graph constants, both in unrefereed
preprints; Caleshu claims the second one for $k \ge 660$. Ours reach down to small $k$, and as far as we could find
that part is new. The
constants behind the formulas, $1, \frac32, 2, \frac94, \frac83, 3, \frac{10}3, \frac72$, are not new: they are a theorem of
Kennard, Wiemeler and Wilking ([arXiv:2212.08152](https://arxiv.org/abs/2212.08152), JEMS 2025), found in a different
context, and so is $`\sigma_9 = 4`$ behind the ninth formula; with it, Koch's theorem gives that formula's main term
for $`k+2 \ge 65536`$. The tenth constant, $`\sigma_{10} = 21/5`$, is beyond their paper, and two short searches did
not find it anywhere else. Details are in [THRESHOLDS.md, Section 5](THRESHOLDS.md#5-comparison-with-the-preprints).

## Exact values for small $k$

The first part of this repository computes and certifies $f(n,k)$ for small $k$ by computer. It gives the
Theorem for $2 \le k \le 13$ directly (so $f(2k+1,k) = 4, 11, 21, 34, 50, 69, 91, 116, 144, 175, 209, 246$ for
$k = 2, \dots, 13$), which is now the base of the induction ($k \le 7$) and a check of its first six steps.

There are also single values beyond $n = 2k+1$ for $k = 4, \dots, 8$ (as far as we could find, the bold ones
are not public anywhere else):

| k | n | f(n,k) |
|---|---|---|
| 4 | 6–20 | 4 9 15 21 28 37 46 56 67 80 93 107 121 **138 155** |
| 5 | 7–20 | 5 11 18 26 34 44 54 66 **78 91 105 120 135 153** |
| 6 | 8–20 | 6 13 21 30 40 50 **62 74 88 102 118 134 152** |
| 7 | 9–19 | 7 15 24 34 45 57 **69 83 98 113 130** |
| 8 | 10–18 | 8 17 27 38 50 63 77 **91 107** |

The full table (including $k = 2, 3$, which match the OEIS, and $k = 9, \dots, 13$) is in
[WRITEUP.md](WRITEUP.md#2-results).

**Status of the computer part:** the values for $k \le 8$ (and $k = 9$ up to $n = 17$) come from two
independently written exhaustive solvers that agree everywhere. The rest of $k = 9, \dots, 13$ comes from an
induction whose computer steps were double-checked: every graph list is generated by two different programs,
and the last pairing step has one implementation, tested against a separate reimplementation. Every upper bound
is an explicit graph that two separate brute-force checkers verify. A separate AI session reviewed all the
proofs and code and found no error. Nothing here is formally verified (no Lean), and no human expert has checked
it yet.

## How the computer part works

Take complements: $f(n,k) = \binom n2 - \mathrm{ex}^{\ast}(n,k+2)$, where $\mathrm{ex}^{\ast}(n,m)$ is the most edges a
graph on $n$ vertices can have if no $m$ of its vertices induce minimum degree $\ge 2$ (Tang and Ma).

- Up to $n = 20$ (for $k \le 8$, and $k = 9$ up to $n = 17$), two exact solvers (`exact/`, `check2/`)
  enumerate every extremal candidate, one vertex at a time, with pruning rules that are proved not to lose
  anything. They were written independently and agree on every value.
- For $k = 9, \dots, 13$ up to $n = 2k+1$, an induction on $k$ (`uniform3/`) splits a hypothetical
  counterexample into two pieces and checks every way the pieces could fit together. At $n = 2k+1$ the best
  possible fit is always exactly one edge short.

All lemmas, with proofs, and exactly what is and isn't verified, are in [WRITEUP.md](WRITEUP.md).

## Reproduce

You need a C compiler (`cc`), Python 3.10 or newer (standard library only) and bash. Times below are from an
Apple-silicon laptop. Peak memory is under 1 GB.

### The proof for all $k$: base cases and tests (about 5 minutes in total)

The base cases are $\mathrm{ex}^{\ast}(n,m)$ for $4 \le m \le 9$ and $m \le n \le 2m-3$ (at most 15 vertices).
`allk/base_cases.py` reads both solvers' logs and checks them against the formulas; the two loops recompute
every one of them from scratch (about 2 seconds per solver; they rewrite those logs, which come out equal except
for timing numbers):

```
python3 allk/base_cases.py --consistency       # last base line: BASE CASES: all equal the formulas in both solvers
cd exact && cc -O2 -o exact exact.c && for m in 4 5 6 7 8 9; do python3 chain.py $m $((2*m-3)); done; cd ..
cd check2 && cc -O2 -o gen gen.c && for m in 4 5 6 7 8 9; do python3 chain2.py $m $((2*m-3)); done; cd ..
python3 allk/base_cases.py
```

The tests of the lemmas and of the arithmetic (Section 11 of PROOF_ALL_K.md). They are seeded, so the output
should match `allk/author_tests_output.txt` exactly:

```
python3 allk/numerics.py 10 700                # 3 s: all side conditions hold for every m in [10, 700]
python3 allk/test_lemmas.py A 1                # 20 s
python3 allk/test_lemmas.py B 1                # 3 s
python3 allk/test_lemmas.py C 1                # 5 s (seed 2 gives the second Lemma C line)
python3 allk/test_twoblob.py 7 300 1           # likewise "8 300 1", "9 150 1", "10 60 1", "11 15 1"; 2-30 s each
```

The two referee passes wrote their own tests (`allk/referee1/`, `allk/referee2/`); expected outputs are in the
`results.txt` file of each folder and in `referee2/sa_out.txt`. Run them from `scratch/`, which is gitignored:

```
mkdir -p scratch && cd scratch
python3 ../allk/referee1/lemC.py               # 2 s
python3 ../allk/referee1/sa_ex.py              # 10 s
python3 ../allk/referee2/lemB.py               # 10 s
python3 ../allk/referee2/num.py 10 2000 400    # 1 min
cc -O2 -o exA ../allk/referee2/exA.c && ./exA 8 17        # seconds; likewise 7 13 ... 7 16, 8 18, 8 22
cc -O2 -o lemC ../allk/referee2/lemC.c && ./lemC 10 2     # 40 s; "./lemC 10 1" 30 s; "./lemC 11 2" is much longer
cc -O2 -o sa ../allk/referee2/sa.c -lm && bash ../allk/referee2/runsa.sh > sa_out.txt && python3 ../allk/referee2/ana.py
```

The last line runs the annealing for $7 \le N \le 14$ (about 1 minute) and prints `exceed count 0`;
`runsa2.sh` does the six larger pairs listed at the end of `referee2/results.txt`.

### The computer part: quick check (about 2 seconds)

```
cd exact
cc -O2 -o exact exact.c
python3 chain.py 9 15
python3 verify.py certs/H_n15_m9_e36.txt
```

This computes $f(n,7)$ for $n = 9, \dots, 15$ from scratch (no input values) and checks the extremal graph by
brute force. Expected output:

```
m=9 k=7 n=9: ex*=29  f(9,7)=7  [0.1s]
m=9 k=7 n=10: ex*=30  f(10,7)=15  [0.0s]
m=9 k=7 n=11: ex*=31  f(11,7)=24  [0.0s]
m=9 k=7 n=12: ex*=32  f(12,7)=34  [0.0s]
m=9 k=7 n=13: ex*=33  f(13,7)=45  [0.0s]
m=9 k=7 n=14: ex*=34  f(14,7)=57  [0.1s]
m=9 k=7 n=15: ex*=36  f(15,7)=69  [0.6s]
certs/H_n15_m9_e36.txt: n=15 k=7 e(H)=36 e(G)=69 -> OK: f(15,7) <= 69
```

`chain.py` rewrites `logs/m9_n*.log` and `certs/H_n*_m9_*.txt`; the new files equal the shipped ones except for
timing numbers. The same with the second solver:

```
cd check2
cc -O2 -o gen gen.c
python3 chain2.py 9 15                          # last line: m=9 n=15 ex*=36 (0.9s)
python3 verify2.py ../exact/certs/H_n15_m9_e36.txt
```

### The full tables ($k \le 9$, $n \le 20$)

Here `m = k + 2`. Each chain starts from nothing and uses only values it proved itself.

```
cd exact
cc -O2 -o exact exact.c && cc -O2 -DKW=8 -o exact8 exact.c && cc -O2 -o brute brute.c
python3 chain.py 6 20        # k = 4; likewise 4 20, 7 20, 8 20, 9 19, 10 18, 11 17
EXACT=exact8 python3 chain.py 5 23     # k = 3 up to n = 23 needs the wide build
python3 table.py             # prints every row from logs/
python3 verify.py certs/*.txt          # all 105 extremal graphs, about 7 s
mkdir -p ../scratch && bash crosscheck.sh ../scratch 7 5 7 6 8 5 8 6   # solver vs labelled brute force
bash relaxed.sh              # the four headline values with every cutoff loosened by one: all NONE
```

Each chain takes under 5 minutes; the slowest single runs take about 4 minutes ($k = 4$, $n = 20$ and
$k = 7$, $n = 19$). For the second solver:

```
cd check2
cc -O2 -o gen gen.c && cc -O2 -o brute2 brute2.c
bash lanes.sh                # all chains, 3 in parallel, about 10 minutes; writes logs/ext/
python3 compare.py           # every value agrees with solver 1
python3 verify2.py ../exact/certs/*.txt         # about 2 s
bash targets.sh              # the four headline values, with a canonical-form self-check
bash crosscheck2.sh ../scratch 8,6 8,8
```

### The two-blob steps ($k = 9, \dots, 13$)

Run these in bash (zsh does not split `$ALL`). The graph lists go to `scratch/`, which is gitignored.

```
mkdir -p scratch && cd scratch
cc -O2 -o gen ../uniform2/gen.c && cc -O2 -o gen2 ../check2/gen.c && cc -O2 -o blob3 ../uniform3/blob3.c
ALL="11 12 0 0 1 3 6 10 15 21 28 36 45"
DUMP=all9.txt  DUMPFROM=2  STOPAT=9  ./gen $ALL    # all graphs on 2..9 vertices: 288 265 lines, under 1 s
DUMP=all10.txt DUMPFROM=10 STOPAT=10 ./gen $ALL    # all 12 005 168 graphs on 10 vertices: 240 MB, about 15 s
cd ..
python3 uniform3/run_m.py 11 scratch               # k = 9,  about 35 s
python3 uniform3/run_m.py 12 scratch               # k = 10, about 20 s
python3 uniform3/run_m.py 13 scratch               # k = 11, about 2.5 min
SKIPX=1 python3 uniform3/run_m.py 14 scratch       # k = 12, about 30 s
SKIPX=1 python3 uniform3/run_m.py 15 scratch       # k = 13, about 6 min
```

Each run prints one RESULT line per case and should end with

```
RESULT BDRY(11): ... max total e(S)+e(U)+|T| over compatible pairs = 55 ; target 56 ; pairs reaching target: 0 => PROVED
RESULT BDRY(12): ... = 66 ; target 67 ...      RESULT BDRY(13): ... = 78 ; target 79 ...
RESULT BDRY(14): ... = 91 ; target 92 ...      RESULT BDRY(15): ... = 105 ; target 106 ...
```

Compare with `uniform3/logs/run_m<m>.log` (for $m = 11$ we reran it and the output is identical line for line).
If a graph list is missing, empty or incomplete, `run_m.py` stops with `ERROR` and exit code 1; it never reports
PROVED in that case (`uniform3/logs/guard_negative_tests.txt`).

Notes:
- The steps must run in order: each one appends its bounds to `uniform3/proved.txt`, and later steps read them.
  The shipped file already contains all of them; to start from zero, delete it first.
- Without `SKIPX=1`, every generated list is built a second time by the independent generator (`check2/gen.c`)
  and compared. For $m = 14, 15$ that is slow, so it was run separately, from `scratch/` (the two 14-vertex runs
  take about 40 minutes each):

  ```
  ./gen2 12 14 0 0 1 3 6 8 8 8 8 8 8 8 1               > x3b_gen2_all12_cap8.log
  ./gen2 13 15 0 0 1 3 6 10 10 10 10 10 10 10 10 1     > x3b_gen2_all13_cap10.log
  ./gen2 14 16 0 0 1 3 6 10 11 11 11 11 11 11 11 11 1  > x3b_gen2_all14_cap11.log
  ./gen2 11 4 0 0 1 3 4 6 7 9 11 13 16 1               > x3b_gen2_f411_cap18.log
  ./gen2 12 4 0 0 1 3 4 6 7 9 11 13 16 18 1            > x3b_gen2_f412_cap20.log
  ./gen2 13 4 0 0 1 3 4 6 7 9 11 13 16 18 21 1         > x3b_gen2_f413_cap22.log
  ./gen2 14 4 0 0 1 3 4 6 7 9 11 13 16 18 21 24 1      > x3b_gen2_f414_cap24.log
  ```

  `python3 uniform3/xgen3b.py scratch` then compares them with the first generator's lists; it reads these
  logs from `uniform3/logs/`, so copy fresh ones there to check them. Expected last line: `ALL MATCH`.
- Lower-bound graphs for $k = 10, \dots, 13$: `python3 uniform3/mkcerts.py <m> <dir>` writes them, and
  `python3 exact/verify.py uniform3/certs/*.txt` checks them (the $m = 15$ ones take about 9 minutes).

### The computer part: review tests

`review3/` holds the tests written by the independent review: random graphs that stress the key lemma
(`t10.py`), the pipeline's tables against a definition-level reimplementation (`tblob.py`), a local search that
tries to beat the $\mathrm{ex}^{\ast}$ values used (`anneal.c`, `adrv.sh`), and end-to-end checks that pruning never
loses the true maximum (`run_m_t.py`, `m11.sh`). Run them from a scratch directory that contains a `blob3` build;
their outputs are the `*.txt` files next to them.

### The thresholds (about 40 minutes in total)

The commands, with times and expected last lines, are in
[THRESHOLDS.md, Section 7](THRESHOLDS.md#7-how-to-reproduce). They cover everything up to and including the seventh
threshold, and the certificates behind the ninth and tenth thresholds below $`m = 850`$; the programs behind
REPORT5, REPORT8 and the two ninth-threshold reports are not in this repository, as Section 7 explains. A quick
taste, from the root of the repository:

```
python3 -B thresholds/kernels3.py              # 1 s, ends with "Kernel checks passed."
python3 -B thresholds/verify3.py               # 40 s, ends with "All bounds passed."
python3 -B thresholds/q7/ep2/verify7b.py 30 657     # 30 s, unresolved only for m = 30..38
python3 -I thresholds/ninth_tenth/programs/tenth.py # 3 s, the tenth threshold: excess search and the ten constructions
```

## What's here

| Folder | What it is |
|---|---|
| `PROOF_ALL_K.md` | The proof for all $k \ge 2$: every lemma with its proof, the base cases and which logs certify them, the tests, status, prior work |
| `allk/` | Base-case check, tests of the proof's lemmas and arithmetic, and the tests written by the two referee passes |
| `THRESHOLDS.md` | The first ten thresholds of $f(n,k)$: statements, status, comparison with the preprints, commands |
| `thresholds/` | Proofs, programs, logs and referee reports for THRESHOLDS.md (it has its own README) |
| `WRITEUP.md` | The computer certification for $k \le 13$: method with all proofs, what is and isn't verified, prior work |
| `exact/` | Solver 1 (`exact.c`), its chain driver, brute-force cross-checks, logs of every run, 105 extremal graphs |
| `check2/` | Solver 2, written independently (`gen.c`, canonical augmentation), its logs and verifier |
| `uniform2/` | Graph lister (`gen.c` = `exact.c` plus dump switches) and the first two-blob check for $k = 9$ |
| `uniform3/` | The two-blob driver for $k = 9, \dots, 13$ (`run_m.py`, `dich.py`, `blob3.c`), logs, lower-bound graphs |
| `review3/` | The independent review's tests and their outputs |

Folder names are the names of our work stages, and code comments sometimes cite internal notes by those names
(`exact_1`, `exact_check2`, `uniform_1`–`uniform_3`, `novelty_review_3`). Everything needed is in WRITEUP.md and PROOF_ALL_K.md;
WRITEUP.md's lemma numbers map as follows: uniform Lemma 0 → Lemma 4, Lemma 1 → Lemma 3, Lemma 2 → Lemma 5,
Lemma 9/9′ → Lemma 6, Lemma 10 → Lemma 7.

## Credits

The problem is Erdős's, from the Faudree–Rousseau–Schelp list (1997). The complement reformulation is due to
Tang and Ma. The baseline construction and the near-diagonal cases are Erdős–Reid–Schelp–Staton (1996) and
Pikhurko–Thomason (2002). Caleshu claims the whole range $n \le 2k$ for all $k$ (paper proof, unreviewed) and
has a Lean proof for $n \le (3k+2)/2$. For large $k$, Caleshu ($k \ge 660$), Koch ($k \ge 1022$), Yi Yu
($k \ge 296099$) and Henriksson ($k \ge 2^{16}$) give the value at $2k+1$ in unrefereed preprints; all agree
with ours. Earlier small tables: OEIS A006855/A400809 ($k = 2$), A400627/A400628 ($k = 3$), and Shmalo
($k = 4, 5, 6$). The graph giving the upper bound at $n = 2k+1$ appears in Caleshu's, Yu's and Koch's
work. Full references and links:
[PROOF_ALL_K.md, Section 13](PROOF_ALL_K.md#13-prior-work-and-credits) and
[WRITEUP.md, Section 6](WRITEUP.md#6-prior-work-and-credits).

AI use: the proof, the code, the computations, the referee passes and most of the text were done with
Anthropic's Claude models. The proofs of the second, third, fifth, sixth and eighth thresholds, the fourth as
well, the seventh at small $k$, the ninth for $`k \ge 3200`$ and its extension to $`k \ge 69`$, the tenth, and their
programs are by GPT-6.3 Astra (OpenAI). The ninth for $`k \ge 738`$ is by Claude Opus 5.5; Claude Opus 5.5 and
Claude Fable 5.2 refereed Astra's reports on the ninth and tenth, and Astra refereed Claude's.

## License

Apache-2.0, see [LICENSE](LICENSE).
