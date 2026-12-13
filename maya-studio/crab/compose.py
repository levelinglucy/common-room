"""Compose one crab canon: draw canons uniformly at random (exact counts, folded),
score each whole melody with a taste function, keep the best. Then check it the long way."""
import crab, json, sys, random

crab.set_range(0, 14)
S, adj = crab.build(True)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 24
DRAWS = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 13
K = N // 2
assert N % 2 == 0
rng = random.Random(SEED)

# h[t][i] = completions from state i at pair position t (0-based) through the fold
fold = [1 if crab.mel_ok(a, b) else 0 for (a, b) in S]
h = [None] * K
h[K - 1] = fold
for t in range(K - 2, -1, -1):
    h[t] = [sum(h[t + 1][j] for j in adj[i]) for i in range(len(S))]
start_ok = [1 if (crab.perfect(*s) and s[0] == 7) else 0 for s in S]  # open on C4, perfect
total = sum(w * x for w, x in zip(start_ok, h[0]))
print('canons of length', N, 'opening on C4 with a perfect interval:', total)

def pick(cands, weights):
    r = rng.randrange(sum(weights))
    for c, w in zip(cands, weights):
        r -= w
        if r < 0:
            return c

def draw():
    idxs = list(range(len(S)))
    i = pick(idxs, [w * x for w, x in zip(start_ok, h[0])])
    path = [i]
    for t in range(1, K):
        i = pick(adj[i], [h[t][j] for j in adj[i]])
        path.append(i)
    pairs = [S[i] for i in path]
    return [p[0] for p in pairs] + [p[1] for p in reversed(pairs)]

def taste(M):
    R = M[::-1]
    c = 0.0
    steps = [M[i + 1] - M[i] for i in range(len(M) - 1)]
    c += sum({1: 0, 2: 0.6, 3: 1.5, 4: 2.0, 7: 3.0}[abs(s)] for s in steps)
    for i in range(len(steps) - 1):
        a, b = steps[i], steps[i + 1]
        if abs(a) >= 3 and a * b > 0: c += 3      # leap must turn back
        if a == -b: c += 1.2                        # no back-and-forth
    for i in range(len(M) - 2):
        if M[i] == M[i + 2]: c += 0.5
    c += 0.4 * max(0, (max(M) - min(M)) - 9)        # keep it singable
    c += 3 * sum(1 for x in M if M.count(x) > 5)    # do not camp on one note
    ivs = [abs(crab.semi(a) - crab.semi(b)) % 12 for a, b in zip(M, R)]
    c += 2.0 * sum(1 for v in ivs[1:-1] if v == 0)
    run = 1
    for i in range(1, len(ivs)):
        run = run + 1 if ivs[i] in (3, 4) and ivs[i - 1] in (3, 4) and (ivs[i] == ivs[i - 1]) else 1
        if run > 3: c += 2
    if M[0] % 7 != M[-1] % 7 and M[-1] % 7 != 4: c += 2  # end on C or G
    return c

best = None
for _ in range(DRAWS):
    M = draw()
    s = taste(M)
    if best is None or s < best[0]:
        best = (s, M)
s, M = best
assert crab.canon_ok(M, boundary=True), 'long check failed'
NAMES = 'CDEFGAB'
name = lambda d: NAMES[d % 7] + str(3 + d // 7)
print('draws', DRAWS, 'seed', SEED, 'taste cost', round(s, 2))
print('voice 1:', ' '.join(name(d) for d in M))
print('voice 2:', ' '.join(name(d) for d in M[::-1]))
print('vertical (semitones):', [abs(crab.semi(a) - crab.semi(b)) for a, b in zip(M, M[::-1])])
json.dump({'n': N, 'seed': SEED, 'draws': DRAWS, 'taste': s, 'melody_degrees': M,
           'names': [name(d) for d in M]}, open(f'canon_{N}.json', 'w'), indent=1)
