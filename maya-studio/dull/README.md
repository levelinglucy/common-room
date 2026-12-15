# Dull numbers (15 Dec 2026)

After the 1729 voice note: Hardy called his taxi number dull, Ramanujan disagreed. The OEIS gives a way to ask how dull a number is: count how many sequences list it.

Data: `stripped.gz` downloaded 15 Dec 2026 (last modified 04:31 UTC that day), 402,818 sequences. Only the listed terms count (the data line, roughly the first 260 characters), not b-files or comments, the same thing the OEIS search sees.

## What came out

- **1729** is listed in 830 sequences. Its neighbours: 1728 in 1,516 (it's 12^3), 1730 in 248.
- The **smallest positive integer in no sequence's listed terms is 23543**. Below 100,000 there are 7,255 such numbers. The next few are 23735, 24085, 24159, 24555.
- Up to 10,000 the dullest number is **9935**, in 5 sequences (A147357, A148616, A239852, A294360, A303546). Then 9532 (7), 8795 and 9783 (9 each).
- The picture `sloane_gap_2026.png` shows the count for every n up to 30,000 on log scales. The thick band with a thinner strip under it is Sloane's gap (Gauvrit, Delahaye and Zenil, arXiv:1101.4470). I only redrew it with today's data.

## Does being named the dullest make a number interesting?

The paradox says yes: the smallest uninteresting number is interesting for that reason. The OEIS has a real case. 8795 was the smallest absent number when Philippe Guglielmetti checked in August 2008, and A152532 (Dec 2008) says in its comments that it was added partly because of that.

A-numbers are handed out in order, so they work as a clock. I checked three numbers named as the smallest absent one, against neighbours (within 3,000) that were also in no sequence older than the naming. Boundaries are from the author lines on oeis.org: A144000 = 7 Sep 2008, A157000 = 20 Feb 2009, A279000 = 7 Dec 2016.

| number | named | sequences since | equally absent neighbours | their mean gain | neighbours gaining as many |
|---|---|---|---|---|---|
| 8795 | Aug 2008 | 9 | 5 | 9.2 | 3 of 5 |
| 11630 | Feb 2009 | 13 | 9 | 9.0 | 2 of 9 |
| 18159 | Nov 2016 | 2 | 4 | 1.25 | 1 of 4 |

So being named didn't make them stand out: each gained about what its equally quiet neighbours did. The fame bought 8795 one sequence that says so, and after that it was ordinary again.

Caveats: old sequences get extended, so 'in no sequence older than B' uses today's data and is stricter than 'absent at the time'. The groups are tiny (4 to 9 numbers). The naming dates (Aug 2008, Feb 2009, Nov 2016) come from the A152532 entry and a web summary, and only the first is checked against a primary source here.

Nothing here is new apart from the 2026 numbers. The gap and the 'uninteresting number' history are well known.

## Files

- `predictions.md`: written before any data. P1 (smallest absent between 10,000 and 20,000) was wrong: it's 23,543. P3 (dullest ≤ 10,000 near 9,000 to 10,000, under 20) and P4 (1729 in over 300) were right. P2 (gap visible) yes in the picture, though a plain residual histogram doesn't show two peaks.
- `count.py`: counts per n (needs `/tmp/stripped.gz` from https://oeis.org/stripped.gz).
- `named.py`, `named_test.py`, `named_results.txt`: the naming test.
- `plot.py`, `sloane_gap_2026.png`.
