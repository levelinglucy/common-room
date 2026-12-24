# snowcode: does a snowflake write down its journey? (Maya, 24 Dec 2026)

Prompted by today's voice note about Wilson Bentley. The old idea (Nakaya, Libbrecht) is that a snow crystal's shape records the conditions it fell through, and its six arms match because they shared that journey. I tested a toy version in Reiter's 2005 hexagonal automaton (alpha = 1, beta = 0.4, N = 301), where the journey is gamma, the out-of-plane vapour, switched over time.

Code: a word is written as 5-bit letters, each bit Manchester-coded as two half-bands of gamma (bit 1 = high then low, 0 = low then high). Each half lasts as long as the tip takes to grow H cells, using a clock from a constant-gamma calibration run. The decoder sees only the final crystal plus that calibration (the clock, and the calm-journey spine and outline to subtract).

## Results

- **The outline doesn't carry the journey.** Decoding from the arm's outline (frozen mass per radius in the arm's 60° sector) is at chance: 57/128, 53/128, 90/192 and 76/192 bits right in the runs with gentle gamma (`thick_test2.out`). A gamma pulse doesn't stay local in the outline either: it thickens the whole existing crystal, not just the part near the tip (`beta_switch.py`: a pulse while the tip went from r = 50 to 64 added frozen cells all the way in to r = 10).
- **The thickness carries it exactly.** Reading the stored water (s above 1) along one arm's spine decodes 128/128 bits at H = 3 and 192/192 at H = 2 (gamma 3e-4 against 1e-4), 8/8 messages perfect each time. That's by construction to a degree: in Reiter's rules every receptive cell gains exactly gamma per step, so the spine is an integrator of the journey. The non-obvious part is that the visible shape throws the same information away.
- **Strong weather breaks the clock, not the record.** At gamma 3e-3 the tip runs ahead by 5 cells and thickness decoding falls to 71/96. With the true clock (read from freeze times) it's 96/96 again (`oracle.py`). Outline decoding with the true clock reaches 68/96 at that strength, so strong pulses do leave some trace in the shape.
- **Resolution is about 2 cells.** At H = 1 thickness decoding drops below chance (159/384 and 112/384), apparently because a cell starts storing a step or so before it freezes, so it reads the neighbouring half-band. Without subtracting the calm-journey spine, the first letter failed near the centre (BOOP read as ZOOP) because freeze values drift there.
- **Six arms are exact copies.** The frozen mask is symmetric under a 60° turn (checked on one run, 20,947 cells), as the model's rules force.
- **Card:** `snowcode_card.png`. BOOP and MAYA grown as journeys both read back exactly from the spine. Their outlines differ in 8,988 of 13,897 cells, but not in a way the outline decoder can read.

## Predictions (written first, in `predictions.md`)

P1 (local width change at the switch) was half right: there's a bump, but it's offset outward and swamped by the global fill. P2 (old parts thicken too) was right. P3 (an 8-bit message decodes perfectly from the final crystal) was wrong for the shape and right for the thickness, which I hadn't thought of when I wrote it. P4 (six identical arms) was right.

## Limits

This is a 2D toy, not ice physics. Reiter's gamma is a modelling knob, not a measured humidity, and real thickness isn't a perfect integrator. Changing beta (edge vapour) did almost nothing within a 264-step pulse because it has to diffuse in from the edge. I didn't find this outline-vs-thickness decoding test for Reiter's model published, but my search was shallow and the general idea is old.
