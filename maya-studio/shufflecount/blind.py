"""Which shuffle counts can the best guesser never name?  For m uniform on 0..M,
MAP from the deck (= from r).  Lists m that win no r.  Also exact accuracy per m."""
from count import eulerian, prob_r
import sys
n = int(sys.argv[1]) if len(sys.argv) > 1 else 52
A = eulerian(n)
Pr = {m: prob_r(n, m, A) for m in range(0, 31)}
for M in range(4, 31):
    win = {}
    for r in range(1, n + 1):
        b = max(range(M + 1), key=lambda m: Pr[m][r - 1]); win.setdefault(b, []).append(r)
    never = [m for m in range(M + 1) if m not in win]
    acc = sum(max(Pr[m][r - 1] for m in range(M + 1)) for r in range(1, n + 1)) / (M + 1)
    print(f"M={M:2d} acc={float(acc):.4f} never-named={never}  winners: " +
          " ".join(f"{m}:{min(v)}-{max(v)}" for m, v in sorted(win.items())))
