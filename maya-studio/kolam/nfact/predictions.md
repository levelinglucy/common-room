# Why n! states? Predictions (written 3 Dec 2026, ~15:50, before the full check)

From a by-eye census of n = 2, 3, 4 (X/A model):
P1. Colour end a (0..2n-1, top to bottom on the cut) white if a mod 4 is 0 or 3, black if 1 or 2
    (so each row's two ends get opposite colours, alternating row by row: WB BW WB ...).
    The reachable X/A states are EXACTLY the pairings that join every white end to a black end.
    There are n of each, so n! such pairings. Expect this to hold for n = 5 and 6 as well.
P2. Reason: with only X and along-the-edge mirrors the line can be oriented so the colour is the
    direction of travel through the cut (in vs out); every arc must leave and come back, so it joins
    opposite colours. P mirrors break the orientation, which is why X/A/P reaches every pairing.
P3. A/P reaches exactly the non-crossing pairings (planarity), n = 2..5.
P4. Literature: the orientability of one-mirror (X/A) curves is probably known (Gerdes / Jablan
    "two-colourable"), so the n! is likely an easy consequence of something written down.
