"""Quiet paths: does use-based reinforcement starve backups? Physarum solver toy.
Tero et al. 2007 update D += dt*(|Q|^mu - D) on an n x n grid, unit lengths.
"""
import numpy as np, sys, json

N = 7
def grid(n):
    idx = lambda r, c: r * n + c
    E = []
    for r in range(n):
        for c in range(n):
            if c + 1 < n: E.append((idx(r, c), idx(r, c + 1)))
            if r + 1 < n: E.append((idx(r, c), idx(r + 1, c)))
    return n * n, np.array(E)

V, E = grid(N)
A, B, C, D_ = 0, N - 1, N * N - 1, N * (N - 1)  # corners: A top-left, B top-right, C bottom-right, D bottom-left
CORNERS = [A, B, C, D_]
I, J = E[:, 0], E[:, 1]
DT = 0.2
LEN = 1.0 + 0.3 * np.random.default_rng(12345).random(len(E))  # fixed random lengths break the grid's shortest-path degeneracy

def solve(Dc, s, t):
    G = Dc / LEN
    L = np.zeros((V, V))
    np.add.at(L, (I, I), G); np.add.at(L, (J, J), G)
    np.add.at(L, (I, J), -G); np.add.at(L, (J, I), -G)
    b = np.zeros(V); b[s] = 1.0; b[t] = -1.0
    keep = [k for k in range(V) if k != t]
    p = np.zeros(V)
    p[keep] = np.linalg.solve(L[np.ix_(keep, keep)], b[keep])
    Q = G * (p[I] - p[J])
    return Q, p[s] - p[t]

DP = 20.0  # pressure drive: fixed potential difference between source and sink
DRIVE = 'current'
def step(Dc, s, t, mu, dmin):
    Q, R = solve(Dc, s, t)
    if DRIVE == 'current':          # Tero 2007: fixed throughput I0 = 1, f = |Q|^mu
        f = np.abs(Q) ** mu
    else:                           # fixed pressure DP, saturating f = |Q|^mu / (1 + |Q|^mu)
        q = np.abs(Q) * DP / R
        f = q ** mu / (1 + q ** mu)
    Dc = Dc + DT * (f - Dc)
    return np.maximum(Dc, dmin), R

def cycle_rank(Dc, thr=1e-3):
    m = Dc > thr
    parent = list(range(V))
    def f(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    used = set(); ne = 0
    for (i, j), k in zip(E, m):
        if k:
            ne += 1; used.add(i); used.add(j)
            a, b = f(i), f(j)
            if a != b: parent[a] = b
    comps = len({f(x) for x in used})
    return ne - len(used) + comps

def init(seed):
    global LEN
    LEN = 1.0 + 0.3 * np.random.default_rng(1000 + seed).random(len(E))  # each seed its own length landscape
    rng = np.random.default_rng(seed)
    return 1.0 + 0.01 * rng.random(len(E)), rng

def fresh_R(mu, dmin, seed, steps=4000):
    Dc, _ = init(seed)
    for _ in range(steps):
        Dc, R = step(Dc, B, D_, mu, dmin)
    _, R = solve(Dc, B, D_)
    return R, float((Dc * LEN).sum())

def run(mu, dmin, T1, explore, seed, maxT2=4000):
    Dc, rng = init(seed)
    cost1 = []
    for k in range(T1):
        if explore and k % explore == explore - 1:
            s, t = rng.choice(CORNERS, 2, replace=False)
        else:
            s, t = A, C
        Dc, _ = step(Dc, s, t, mu, dmin)
        cost1.append(float((Dc * LEN).sum()))
    cr = cycle_rank(Dc)
    quiet_min = float(Dc.min())
    Rf, cf = fresh_R(mu, dmin, seed)
    _, R0 = solve(Dc, B, D_)
    adapt = None
    for k in range(maxT2):
        _, R = solve(Dc, B, D_)
        if R <= 1.1 * Rf:
            adapt = k; break
        Dc, _ = step(Dc, B, D_, mu, dmin)
    return dict(mu=mu, dmin=dmin, T1=T1, explore=explore, seed=seed, adapt=adapt,
                cost1=float(np.mean(cost1[-50:])), cycle_rank=cr, quiet_min=quiet_min,
                R_switch=float(R0), R_fresh=float(Rf), cost_fresh=float(cf))

if __name__ == '__main__':
    mu = float(sys.argv[1]); globals()["DRIVE"] = sys.argv[2]; globals()["DP"] = float(sys.argv[3]); seed = int(sys.argv[4])
    out = []
    for T1 in (25, 50, 100, 200, 400, 800, 1600):
        for dmin, ex in ((1e-12, 0), (1e-9, 0), (1e-6, 0), (1e-3, 0), (1e-2, 0), (1e-12, 20)):
            r = run(mu, dmin, T1, ex, seed)
            r['drive'] = DRIVE; r['DP'] = DP
            out.append(r)
            print(json.dumps(r), flush=True)
    json.dump(out, open(f'/home/sprite/maya-studio/quiet_paths/res_{DRIVE}_mu{mu}_s{seed}.json', 'w'))
