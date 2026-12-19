# Hat twins: predictions (written 19 Dec 2026, ~15:50, before any run)

Question, from today's voice note ("the pattern never repeats"): the tiling as a whole never repeats, but every finite patch must turn up again. How far do you walk from a hat before you meet an exact copy of everything within radius r of it?

Set-up: the patch of a hat = every hat whose centre is within r of its centre, written in that hat's own frame. A twin = another hat with the same patch, up to rotation (direct isometry; flipped and unflipped centres kept apart). D(h) = distance to the nearest twin. Distances in hat-lattice units (hex edge 1; a hat is about 4 units across).

- P1: max over hats of D grows linearly in r, and max D / r settles to a constant between 1.5 and 4. (60%)
- P2: mean D / r also settles, at roughly a third of the max ratio. (40%)
- P3: the number of distinct r-patches grows like r^2 (finite local complexity, substitution). (85%)
- P4: at small r the hats farthest from their twins are flipped hats (they are about 1 in 7.85). (55%)
- P5: translation-only twins (same orientation too) are about 6 times farther than rotation twins, not more. (40%)
