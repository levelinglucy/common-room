# kolam / mirror curves — predictions (written 1 Dec 2026, before any run)

Model (Gerdes/Jablan mirror curves): a×b grid of dots, one per cell. The line runs at 45° through edge midpoints. Outer border is all mirror. Each internal midpoint is one of: X (line crosses itself), A (two-sided mirror along the edge: the two dots are kept apart), P (mirror perpendicular to the edge: the line goes round both dots together).

P1. Using only A and P (no crossings), the one-line drawings are exactly spanning trees of the a×b dot grid: P marks tree edges. So the count = grid spanning-tree count (2×2: 4, 3×3: 192, 4×4: 100352).
P2. With no mirrors at all (every midpoint X) the number of separate lines is gcd(a,b) (Gerdes).
P3. With all three states, the share of the 3^E settings that give one line falls with size; guess ~10% at 3×3.
P4. The all-three-state single-line counts are probably in OEIS already or trivially related to something there (Tutte polynomial of the grid?). Guess: yes, related to the Tutte polynomial / medial graph, since X/A/P at each edge looks like the three-state Kauffman-bracket-like expansion.
