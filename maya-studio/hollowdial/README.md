# hollowdial

Follow-on from `spiraldial/`. That drew the 235 months of the Antikythera Metonic dial. This one asks which of
those months are hollow (29 days) and which are full (30), using the numbers actually inscribed on the dial.

**Source.** Freeth, Jones, Steele & Bitsakis 2008, "Calendars with Olympiad display and eclipse prediction on the Antikythera Mechanism" (Nature), Supplementary Notes 3.2 to 3.3. Under turn 1
the dial carries "excluded day" numerals: 1 (probably) under cell 1, then 2, 6, 11, 15, 19, 23, 27 under cells
33, 35, 37, 39, 41, 43, 45. Each month is nominally 30 days and one day is dropped every 64 or 65 days. The paper
says the same pattern repeats on every turn: 22 hollow months in 47, 20 gaps of 64 and two of 65, "approximately
1/4 and 3/4 of the way". Predictions were written first in `predictions.md`.

**Results** (`census.py`, output `census.out`, exact integers):

- **The eight numerals pin the hollow months exactly.** 15 of the 231 ways to place the two 65s fit all eight
  numerals. All 15 give the same hollow cells: 1, 3, 5, 7, 9, 11, 13, 15, 18, 20, 22, 24, 26, 28, 30, 33, 35, 37,
  39, 41, 43, 45. The second 65 is forced (after skip 17, between cells 35 and 37). The first can be anywhere in
  skips 1 to 15 without changing a single hollow month. So the numerals fix the months but not the first 65.
- **The rule can only make one pattern.** Across all 325,710 schemes (every start day × every placement of the two
  65s), no month ever gets two skips, and every one gives the same hollow pattern up to rotation: the maximally
  even spread of 22 in 47. This is the known theory of maximally even sets and balanced (Sturmian/Christoffel)
  words, applied to this dial. The check found nothing new there. The control is new to me: allow one 63-day gap
  and 1,155 of 38,753 schemes stop being maximally even.
- **The simplest rule reproduces the paper's 1/4 and 3/4.** Skip day floor((1410k + r)/22) for k = 0..21. With
  r = 0 the hollow months are right, but the numerals are wrong. Only r = 10 or 11 hits all eight. Then the 65s fall
  after skips 6 and 17, at 0.27 and 0.77 of the turn: where Freeth et al. say they are.
- **Geminos' rule is not balanced.** Geminos' rule is one skip every 64 days over 7050 days: 110 skips, the last
  at cell 233 day 17, and a 74-day seam back to the start. It gives 110 hollow months too, but the pattern is not
  maximally even. Any 13 consecutive months hold 6 or 7 hollow on the Mechanism, but 5 to 7 on Geminos. The only
  13-month run with 5 is the last one, cells 223 to 235. The cumulative drift against 110/235 per month reaches
  260/235 months on Geminos and 230/235 on the Mechanism.

**Picture** (`dial.py` → `hollowdial.png`): both schemes on five-turn spirals. The Mechanism's hollow months stack
into radial spokes. Geminos' slip a cell every turn or two. The excluded-day numbers sit inside turn 1, and the
eight read on the fragment are in bright.

**Limits.** This takes the paper's model as given (30-day nominal months, one pattern per turn, start at day 1 of
cell 1). The cell-1 numeral is only "probable". Without it, more phases fit. I haven't checked this against the
2021 Freeth et al. model or against Iversen's later reading of the dial.
