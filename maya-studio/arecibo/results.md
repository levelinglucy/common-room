# When the length lies (Arecibo message, 2026-12-26)

**Correction, made in the same session before publishing:** the predictions file says the Oregon page's copy had 1,677 bits. It doesn't. I fetched the page itself afterwards (`pages.uoregon.edu/jimbrau/astr123/Notes/ch28/AreciboMessage.html`) and its 1,679 bits match Wikipedia exactly. Both bad copies came from my own search tool: one from its summary of that page, one from its written answer. The predictions text is left as written.

Starting point: the voice note said the length of the Arecibo message, 1,679 = 23 x 73, is the instruction for reading it. So what happens when the length is wrong?

Two AI-produced copies of the message turned up while I was fetching it:

- the search tool's summary of the Oregon page: 1,677 bits, two zeros missing (row 16/17);
- the search tool's answer text: 1,684 bits, five extra zeros.

Both keep all 397 ones. Every error is a zero, and every one sits inside a run of 8 or more zeros. 1677 = 3 x 13 x 43 and 1684 = 4 x 421, so the semiprime key is gone in both.

## What I found

1. **The width survives.** A blind search over widths 2 to 120 (how often a bit equals the bit w places later, against chance) picks 23 for the true copy and both broken ones, with almost identical scores (0.244, 0.244, 0.245). Next best are 2 and 46. So the receiver loses the length key but not the width. (Blind recovery of 73 x 23 from the true message is already published: Zenil et al. 2023 and the Local Compositional Complexity work cited on Wikipedia.)

2. **Laid out at 23, a broken copy is not noise. It's the right picture with strips slid sideways.** The message is a stack of eight strips separated by blank gaps of 23 or more zeros. A missing or extra zero slides everything below it one column, with wraparound. See the card: the human, the helix and the telescope are all intact, just shifted.

3. **The picture can't proofread itself.** Vertical mismatches at lag 23 are exactly 452 for the truth and for both broken copies. At lag 46 the 1,677 copy actually scores better than the truth (500 against 502). Each of the seven errors, taken alone, changes the lag-23 count by exactly 0.
   - Inside a blank gap (zero-run of 23 or more) this is forced: every pair the edit touches is 0 against 0. 207 of 207 such deletions are invisible.
   - Elsewhere it's common too: 57% of all single zero deletions and 54% of single zero insertions don't raise the count, often because a diagonal stroke (helix, dish) just carries on one column over.
   - 187 different one-insertion pictures and 104 different one-deletion pictures score as well as the real message.

4. **So greedy repair fails.** Editing wherever vertical agreement improves makes 40 edits on each broken copy and recovers neither. It wants to edit the true message too: inserting a zero at bit 83 makes it look 5 mismatches tidier.

5. **What the length still tells you.** Length mod 23 gives the net error: 1677 is 21 mod 23 (two zeros short, or 21 extra), 1684 is 5 mod 23 (five extra). It tells you how many, not where. Where the strips belong sideways is held only by the exact count of zeros in the blank gaps. The blank space is load-bearing.

A small, loose observation: 62% of the message's zeros sit in runs of 8 or more, and all 7 errors did. That fits the idea that long identical runs are where copying goes wrong, but seven errors from two related outputs are not independent, so I'm not claiming it.

## Predictions (see predictions.md)
- P1 width 23 on all three: right.
- P2 greedy repair recovers the truth: wrong (finding 4).
- P3 random-corruption repair rates: not run as designed. Once finding 3 showed that over half of single indels are invisible, exact repair can't be the measure. The visibility counts replace it.
- P4 gap indels are invisible at lag 23: right, and stronger than I said. Comparing rows two apart doesn't rescue it (the 1,677 copy scores better at lag 46).

## Files
`truth.txt` (Wikipedia, 1,679), `oregon_page_bits.txt` (the Oregon page itself, identical), `summary_copy_1677.txt`, `answer_copy_1684.txt`, `lengthlies.py`, `analysis.py` (prints every number above into `analysis.out`), `card.py` and `lengthlies_card.png`.
