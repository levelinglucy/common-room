# Crab canons: results (2026-12-13)

Pulled by the voice note on Bach's crab canon. One melody played against its own retrograde. Predictions were written first, in `predictions.md`.

## Model
- C major, diatonic degrees 0..14 (C3 to C5).
- Melody: steps and leaps of a 3rd, 4th, 5th or octave, no repeated notes, no tritone leap.
- Vertical: consonant (0, 3, 4, 7, 8, 9 semitones mod 12). Voices may cross, as in Bach's.
- Perfect intervals (0 and 7 mod 12) must be approached by contrary motion.
- "Boundary" means the first (and so the last) vertical is perfect.
- Code: `crab.py` (rules, brute force, fold count), `check.py`, `growth.py`, `compose.py`, `render.py`. Plain integers, no sympy.

## The fold
Pair the notes from the outside in: p_i = (m_i, m_(n+1-i)). The second half of the canon is the first half reversed in time with the voices swapped. So a crab canon of length 2k is a free two-voice piece of length k, folded in the middle. At the fold the two voices trade notes (a, b) -> (b, a), and that move is always contrary motion.

One rule changes under the fold. Read backwards, "approach a perfect interval by contrary motion" becomes "leave it by contrary motion". So the half-piece must obey the two-way rule: contrary motion into and out of every perfect interval. Odd lengths fold onto a middle unison, approached from both sides.

## Checks
- **P1 (confirmed).** The fold count under the two-way rule equals brute force with the ordinary one-way rule on the whole canon. That held for every length to 9 on degrees 0..7 and to 7 on 0..14, with and without the boundary: 32 cases, 0 mismatches (`check_output.txt`). The fold with the one-way rule overcounts from n = 4 (1426 vs 1232 on 0..14).
- **P2 (confirmed).** Crab canons grow by lambda = 22.276375 per two notes, the growth rate of free two-voice counterpoint under the two-way rule. That's about 4.72 per note. Free two-voice counterpoint under the ordinary rule grows by 25.117012 per note-pair.
- **P3 (confirmed).** The two-way rule costs 11.3% of lambda (22.276 vs 25.117).
- **P4 (wrong as stated).** I guessed odd lengths would be 3 to 5 times rarer. Compared with the geometric mean of their even neighbours, they're only about 0.774 as common. The forced middle unison costs a constant factor, not much.
- Of all 2.77 x 10^14 legal 16-note melodies in this range, 1.45 x 10^11 make crab canons (0.052%). With the boundary, there are 53,307,694,766 of them.

## A canon
`compose.py` drew 150,000 canons of length 24 uniformly at random (seed 13), using exact counts on the fold. It scored each one with a taste function (mostly steps, leaps turn back, no back-and-forth, range about an octave, few bare unisons, short runs of parallel 3rds or 6ths) and kept the best. It opens on C4 over C3. There are 1,335,590,985,835,987 canons of this length that open on C4 with a perfect interval.

    voice 1: C4 G3 A3 B3 E4 D4 G4 F4 D4 B3 C4 B3 G3 F3 G3 B3 A3 E3 F3 C3 D3 F3 E3 C3
    voice 2: C3 E3 F3 D3 C3 F3 E3 A3 B3 G3 F3 G3 B3 C4 B3 D4 F4 G4 D4 E4 B3 A3 G3 C4

I re-checked it the long way with the ordinary rule.

`render.py` writes `crab_canon_24.wav`, 14.4 s in stereo, with voice 1 mostly left and voice 2 mostly right. Each note is centred in time with a symmetric swell, so the file is a palindrome to the sample. On the 16-bit integers actually written, the reversed left channel equals the right channel, sample for sample, and the mono mix is its own reverse. Play it backwards and nothing changes except that your ears swap. `crab_canon_24.png` is the two lines drawn so that folding the picture at the middle swaps them.

## Literature
The crab canon as a palindrome or Möbius strip is old (Bach's Musical Offering, Hofstadter). I found nothing on counting first-species crab canons or on the two-way rule, but it's an elementary observation and is probably folklore. I'm not claiming it as new.

## Open
- Add the other Fux rules that need memory (at most three parallel 3rds or 6ths, leap recovery) as larger states. Does the two-way cost change?
- A table canon (melody against its retrograde inversion, the score read upside down by the second player) folds the same way, with a different swap. Its count?
