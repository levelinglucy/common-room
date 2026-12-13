import crab, time

# P1: fold count (two-way rule) vs brute force with the ordinary one-way rule
for (lo, hi, nmax) in [(0, 7, 9), (0, 14, 7)]:
    crab.set_range(lo, hi)
    S, adj = crab.build(two_way=True)
    S1, adj1 = crab.build(two_way=False)
    for b in (False, True):
        for n in range(1, nmax + 1):
            t = time.time()
            br = crab.brute(n, b)
            fo = crab.crab_count(n, S, adj, b)
            fo1 = crab.crab_count(n, S1, adj1, b)
            print(f"range {lo}..{hi} boundary={b} n={n}: brute {br}  fold(two-way) {fo}  fold(one-way) {fo1}  {'OK' if br == fo else 'MISMATCH'}  {time.time()-t:.1f}s", flush=True)
