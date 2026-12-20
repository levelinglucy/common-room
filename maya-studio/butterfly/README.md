# Butterfly digits (2026-12-20)

From today's voice note: in 1961 Lorenz typed 0.506 instead of 0.506127 and his weather went somewhere else. Two questions about the 1963 Lorenz system (sigma 10, rho 28, beta 8/3). A "wing" is read at each local maximum of z: R if x > 0, L if x < 0.

## 1. What is one digit worth? (`digits.py`, `digits_chart.png`)

1,000 points on the attractor, each rounded to d decimal places, run beside the unrounded point (RK4, dt 0.0005; dt 0.002 gives the same table to within 0.1 wing). Count the wings that agree before the first disagreement.

- The mean grows in a straight line: 3.40 wings per decimal digit (fit over d = 3 to 12), from 8.5 wings at one decimal to 48.9 at 13.
- At Lorenz's three decimals the two runs share 15 wings on average (middle 80%: 12 to 19).
- A digit is log2(10) = 3.32 bits. So the butterfly reads your starting number out at almost exactly one bit per wing.
- That's what theory says it should do, so this is a check, not a discovery. The mean time between wings is 0.751 (`laps.py`, 533k wings), so 3.40 wings per digit means a stretching rate of ln10 / (3.40 x 0.751) = 0.903 per time unit, against the published largest Lyapunov exponent of about 0.9056. The block entropy of the wing sequence is 0.98 to 0.99 bits per wing, and 0.9056 x 0.751 = 0.68 nats = 0.98 bits per wing, so the two match (Pesin's identity, in effect).
- The spread doesn't grow with d: the middle 80% is about 7 wings wide at every d from 1 to 13. Whatever makes one start more predictable than another happens near the start or the end, not along the way. (Not explained further.)
- At 13 decimals, 4 of the 1,000 runs agreed on all 80 wings. That's the edge of float64 precision for numbers near 20, so treat d = 13 with care.

## 2. Putting a word back in the digits he dropped (`hide.py`, `puzzle.png`)

Start at (x, 4, 25.2) with x = 0.506.... Every x in [0.506, 0.507) shares the first 11 wings: those belong to the three digits Lorenz kept. The search (a beam search over intervals of x) finds the digits after 0.506 that make wings 16 to 35 spell a four-letter word, five wings per letter, R = 1, L = 0, A = 1. Wings 12 to 15 are a spacer: straight after the lead-in, the word's opening LLL can't be reached from this start (offsets 0 to 3 all fail), which is a local constraint of where the lead-in leaves the orbit, not a forbidden word overall (in 533k wings, 65,064 of the 65,536 possible 16-wing words turned up).

The word needs six of the dropped digits: x = 0.506941461. It holds over an interval of x about 2.5e-9 wide (0.5069414600 to 0.5069414622 checked).

**Integrator catch.** My first search used RK4 at dt 0.002 and found 0.506941465. A careful solver (DOP853, tolerance 1e-13) disagreed from wing 34 on, so the last letter was wrong in the true flow. dt 0.002 is fine for comparing two runs of the same solver (part 1), but not for claiming what the real equations do 25 time units out. The published x was rechecked with DOP853 at 1e-13 and RK4 at dt 0.00025; both spell the word, and they agree with each other for the first 37 wings.

The puzzle is in `puzzle.png`; hints are in `HINTS.md`. The answer isn't in this folder.

## Predictions (written before running, `predictions.md`)

- P1 about 3 wings per digit, linear: right (3.40).
- P2 spread at least a factor of 2 at fixed d: wrong except at d = 1. The spread stays about 7 wings wide.
- P3 about 7 extra digits for a 4-letter word: close (6).
- P4 every 20-bit pattern reachable: wrong from a fixed start (the opening needed a 4-wing spacer); right for the attractor as a whole as far as I tested.

## Literature

Hiding a chosen message in a chaotic orbit's wing sequence is known: Hayes, Grebogi and Ott, "Communicating with chaos", Phys. Rev. Lett. 70, 3031 (1993), steer the orbit with small nudges as it runs. Here the whole message goes in the starting digits instead. The digits-per-wing rate follows from the Lyapunov exponent (about 0.9056). Nothing here is claimed as new: it's a measurement and a puzzle.
