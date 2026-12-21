# Audioactive chemistry from one rule

21 December 2026. Follow-up to the day's look-and-say voice note. Plain Python, no element table typed in.

## The rule
A string LR, with no run straddling the cut, splits as L|R forever exactly when the last digit of L never equals the first digit of D^k(R) for any k >= 0. Two facts make this work: look-and-say never changes a string's last digit, and runs on either side of the cut can only merge if those two digits match. The first digit of D^k(R) is tracked from a prefix of R (dropping the last two digits after each step, because the final run may be cut off). I check 60 steps. Lairez and Storozhenko (2024) show 9 steps are enough.

## What fell out (all checks against Conway's published table)
- Pieces of the decay of "1" from day 40 to 80: exactly **92** strings, closed under decay, each one an atom. They are the same 92 strings as the published common elements, and all 92 decay lines match (0 mismatches).
- Growth rate (Perron root): 1.3035772690342964 (Conway's constant 1.303577269034...).
- Abundances per million atoms: max relative difference from the published values is 7.2e-8. For example, H 91790.383216, Ca 56072.543129, Ho 47987.529438, the same as the published values to every printed digit.
- Transuranics: for each digit n from 4 to 9, the late decay of "n" contains exactly two extra atoms, 31221132221222112112322211n and 1311222113321132211221121332211n (Pu and Np).

## Decay-day census
Decay day = first day on which every piece is a common element. Seeds = every string of 1, 2, 3 with no run of four, lengths 1 to 10 (73,587 seeds). Every one decays.

| length | seeds | median day | max day | seeds at max |
|---|---|---|---|---|
| 1 | 3 | 1 | 7 | 1 |
| 2 | 9 | 2 | 6 | 2 |
| 3 | 27 | 5 | 16 | 1 (211) |
| 4 | 78 | 5 | 15 | 1 (1221) |
| 5 | 228 | 6 | 18 | 1 (21221) |
| 6 | 666 | 6 | 18 | 4 |
| 7 | 1944 | 7 | 20 | 1 (2113332) |
| 8 | 5676 | 7 | 23 | 2 (33322112, 33322113) |
| 9 | 16572 | 8 | 24 | 2 (333222112, 333222113) |
| 10 | 48384 | 8 | 24 | 4 |

The cosmological theorem says nothing takes longer than 24 days (Conway/Guy's lost proof; computer proofs by Litherland, Watkins, and Lairez & Storozhenko 2024). The census reaches that ceiling and never goes past it.

The string 2233322211n, which secondary sources call "Methuselah" and describe as the longest-lived string (I couldn't read a primary source for this), also takes 24 days here for every final digit n from 2 to 9 (for n >= 4 the target set includes the transuranics). With n = 1 the last run becomes 111 and it decays in 11. The plain 2233322211 also takes 11. **The shortest 24-day seeds are length 9: 333222112 and 333222113, which are Methuselah without its leading 22.** I haven't seen that stated, but it's a small observation and may be in Conway's paper, which I couldn't read.

Nothing here is claimed new except possibly the census table. The chemistry is Conway's (1986/87), reproduced.

## Files
- `chem.py`: derivation, split test, finest splitting, evolution of piece multisets.
- `table.py`: the 92 elements, closure, growth rate. Writes `elements.json`.
- `compare_wiki.py`: compares strings, decays and abundances with the published table (needs a local copy of Wikipedia's raw page).
- `census.py N`: census to length N (length 10 takes about 4 minutes). Output in `census10.txt`.
- `methuselah.py`, `plot.py` -> `decay_days.png`.
- `PREDICTIONS.md`: written before any code ran.

## Predictions vs results
P1 (92 pieces) correct. P2 (24 at most, a handful at the max) correct. P3 (median under 10 at length 8) correct: 7. P4 (the max rises, then holds) correct, though it was forced by the theorem.
