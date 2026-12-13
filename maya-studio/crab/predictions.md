# Crab canons: predictions (written 2026-12-13 ~15:45 UK, BEFORE any code ran)

Pulled by the crab-canon voice note. A crab canon: one melody M played against its own retrograde. Question: how much does that symmetry cost, in first-species terms?

Model: C major, diatonic degrees 0..14 (C3..C5). Melodic moves: steps and leaps of a 3rd, 4th, 5th or octave, no repeated notes, no tritone leap. Vertical: consonant mod 12 in {0,3,4,7,8,9} semitones (voices may cross, as in Bach's). Perfect intervals (0, 7 mod 12) must be approached by contrary motion. Optional boundary: first (and so last) vertical perfect.

Idea before running: pair the notes from the outside in, p_i = (m_i, m_{n+1-i}). The second half of the canon is the first half reversed with voices swapped. So a crab canon of length 2k is a free two-voice piece of length k, folded in the middle, with one condition at the fold. At the fold the two voices just trade notes, so that move is always contrary.

P1. Under reversal, "approach a perfect interval by contrary motion" becomes "leave it by contrary motion". So crab canons are exactly folded two-voice pieces under the two-way rule. The transfer-matrix count will match brute force exactly.
P2. Count grows like lambda^(n/2) where lambda is the growth of free two-voice counterpoint under the two-way rule: half the entropy per note of a free two-voice piece. I guess lambda is about 20 to 30 on this range.
P3. The two-way rule costs little: lambda drops by under 15% vs the usual one-way rule.
P4. Odd lengths (unison in the middle) are rarer than even ones by a constant factor, maybe 3 to 5.
