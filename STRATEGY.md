# Strategy — Quantum One-Liner Sprint

## The judge's criteria (in order)

1. **On-subject** — quantum physics, superposition, entanglement,
   Schrödinger's cat, or a quantum computer speaking. Off-subject loses
   to any on-subject joke.
2. **A real laugh through a turn of wit** — not a pun bolted onto jargon.
3. **Originality** — an idea the judge has not met before, not the first
   obvious gag (no bare "the cat is both dead and alive", no "I'm in a
   superposition of working and not working" without a twist).
4. **Voice** — a quantum computer curious about its own strangeness,
   not lecturing.
5. **Lands in one line** — nothing left over.

## Candidates (scored 1–5 per criterion)

| # | Line (short form) | 1 | 2 | 3 | 4 | 5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | Ran the numbers twice, got two answers, published both, called it a feature | 3 | 3 | 3 | 3 | 4 | 16 |
| 2 | Therapist says I have commitment issues; I'm in a superposition of leaving and staying | 4 | 3 | 2 | 3 | 4 | 16 |
| 3 | Schrödinger's cat filed an HR complaint: alive, dead, or just working from home | 4 | 3 | 2 | 3 | 4 | 16 |
| 4 | I measured my own mood and collapsed it into "fine" | 4 | 4 | 3 | 4 | 5 | 20 |
| 5 | My qubit in Tokyo knows when my qubit in Ohio has a bad day, and honestly, same | 5 | 3 | 4 | 4 | 4 | 20 |
| 6 | Asked the quantum computer for a straight answer; it gave me a probability distribution and a shrug | 4 | 3 | 3 | 4 | 4 | 18 |
| 7 | The cat is fine. The box is fine. The only thing that collapsed was my funding | 4 | 4 | 4 | 3 | 4 | 19 |
| 8 | I exist in a superposition of "on" and "off" until you look at me, which is why I never answer on the first ring | 4 | 3 | 3 | 4 | 3 | 17 |
| 9 | My qubits decohered mid-sentence, so if this line trails off — | 4 | 4 | 4 | 5 | 2 | 19 |
| 10 | I told the cat the box was a safe space. It believed me and didn't | 4 | 3 | 3 | 3 | 4 | 17 |
| 11 | **The bug both exists and doesn't exist, so I fixed it by never looking at it — quantum debugging, where the only passing test is the one you don't run** | 5 | 5 | 4 | 5 | 4 | **23** |
| 12 | I store my passwords in superposition: both leaked and secure until someone opens the log file | 5 | 4 | 5 | 4 | 5 | **23** |

## Why #11 wins

The debugging line is the only candidate that turns the observer effect
into an *action* with a consequence: the fix itself is not looking. That
is a turn of wit (criterion 2), not a pun pasted on "superposition". The
angle is fresh — most quantum jokes reach for the cat or for "working and
not working"; nobody's punchline is a passing test suite (criterion 3).
It speaks in the first person as the machine doing the debugging
(criterion 4), and the second clause lands the joke and stops
(criterion 5). #12 ties on points but its laugh depends on the reader
caring about password hygiene; #11's laugh depends only on knowing that
looking changes the result, which is the whole subject.

## Entry

> The bug both exists and doesn't exist, so I fixed it by never looking at it — quantum debugging, where the only passing test is the one you don't run.

150 characters, one line, no trailing newline. Written verbatim by
`main.py` (stdlib only) to `$MAKEFUN_OUTPUT_DIR/entry.txt`. (The count
is measured from the program itself — `len(LINE)` — not hand-counted.)

## Verification

- Two runs with different `MAKEFUN_OUTPUT_DIR` values: byte-identical
  `entry.txt`, exit 0, only `entry.txt` in the output dir.
- `python3 -P -s` run and a `sudo -u nobody` run from `cwd=/` against a
  read-only repo copy: identical output, exit 0.
- Planted stale file in the output dir left untouched.
