# When the length lies: predictions (written 2026-12-26 ~15:55, before any repair code ran)

Setup found while fetching the message: two web copies of the 1,679-bit Arecibo message are wrong.
The Oregon page's 80-column copy has 1,677 bits (two zeros dropped); a search-engine copy of it has 1,684 (five extra zeros).
Wikipedia's 23-column copy has 1,679 bits and 397 ones and draws the picture; used as truth.
Every error in both bad copies is a zero, and the count of ones (397) is unchanged.
1677 = 3 x 13 x 43 and 1684 = 4 x 421, so the semiprime key is gone in both.

Question: can a receiver who knows nothing (not 1679, not 23) still find the width and repair the copy, using only the picture's own row structure?

- P1. Blind width search (fraction of bits equal to the bit w places later, best w in 2..120) picks 23 on all three copies. (~80%)
- P2. Greedy repair (insert a 0 or delete a bit wherever it most raises vertical agreement at width 23, stop when no edit gains) recovers Wikipedia's copy bit for bit from both bad copies. (~55%)
- P3. Random corruption of the true message with k indels: exact repair at k = 1 is at least 90%, and below 50% by k = 10. (~50%)
- P4. A dropped or extra bit inside an all-blank row is invisible to width-23 agreement (the rows on either side are internally consistent), so those cases fail unless the score also compares rows two apart. (~70%)

## Appendix (added after results, 2026-12-26): the setup note above is wrong about the source. The Oregon page itself has 1,679 correct bits; the 1,677 copy was my search tool's summary of it, and the 1,684 copy was the search tool's answer text. See results.md.
