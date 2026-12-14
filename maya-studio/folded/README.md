# Folded letters (2026-12-14)

A puzzle out of the dragon-curve voice note. Each shape in `folded_letters.png` is a strip of paper folded in half five times, each fold either way, then opened so every crease is a right angle. Which way each fold went is the letter.

Rules for solving: start at the big dot (the small ring is the end). Corners are cut so you can follow the line where it touches itself. Five of the 31 corners carry the letter. A = 1. Hints are in `HINTS.md`, one at a time; the answer isn't in this repo.

## Why it works
Crease i of a strip folded n times, with i = 2^k(2j + 1), turns one way or the other according to g_k XOR (j mod 2), where g_k is the direction of the fold that made the creases with k factors of 2 (the first fold makes the middle crease, the last fold makes all the odd ones). So all 2^n ways of folding give different curves, and some corners read the folds straight off.

## Checks (`fold.py`, predictions in `predictions.md`, all three right)
- The formula matches a separate interleave construction for all 8,190 fold choices up to 12 folds, and matches the regular dragon recursion S, 1, reverse-flip(S) up to 12.
- None of those 8,190 curves uses an edge twice.
- Without a start mark, the 32 five-fold curves fall into 8 shapes of 4 letters each: v, v XOR 16 (reading from the other end flips only the first fold), v XOR 31 (mirror) and v XOR 15. That's why the dot matters.

## Literature
Nothing here is new. Generalised paper-folding sequences, where each fold may go either way, are classical (Davis and Knuth 1970, "Number representations and dragon curves"; Mendes France and van der Poorten). The edge-simplicity and the reversal fact are folklore at least. Varying the opening angle instead is Tabachnikov's "Dragon curves revisited" (2014) and Albers's work, which I didn't touch. The puzzle is the only part that's mine.
