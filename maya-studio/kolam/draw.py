"""Draw single-loop mirror-curve kolams. Maya studio, 1 Dec 2026.
Starts with no mirrors (gcd(a,b) lines) and adds mirrors in random order, keeping
only those that never cut a line (the Kolam Maker / Gerdes greedy idea), until one line is left."""
import random, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

NE, NW, SE, SW = 0, 1, 2, 3
ENDS = {NE: ('N', 'E'), NW: ('N', 'W'), SE: ('S', 'E'), SW: ('S', 'W')}

def edges_of(a, b):
    E = []
    for i in range(a):
        for j in range(b):
            if j + 1 < b: E.append(('v', i, j))
            if i + 1 < a: E.append(('h', i, j))
    return E

def links(a, b, st):
    """list of (segA, segB) joins; seg = (i,j,q)."""
    L = []
    for i in range(a):
        L.append(((i, 0, NW), (i, 0, SW))); L.append(((i, b - 1, NE), (i, b - 1, SE)))
    for j in range(b):
        L.append(((0, j, NE), (0, j, NW))); L.append(((a - 1, j, SE), (a - 1, j, SW)))
    for e, s in st.items():
        t, i, j = e
        if t == 'v':
            l1, l2, r1, r2 = (i, j, NE), (i, j, SE), (i, j + 1, NW), (i, j + 1, SW)
        else:
            l1, l2, r1, r2 = (i, j, SW), (i, j, SE), (i + 1, j, NW), (i + 1, j, NE)
        L += {'X': [(l1, r2), (l2, r1)], 'A': [(l1, l2), (r1, r2)], 'P': [(l1, r1), (l2, r2)]}[s]
    return L

def loops(a, b, st):
    adj = {}
    for x, y in links(a, b, st):
        adj.setdefault(x, []).append(y); adj.setdefault(y, []).append(x)
    seen = set(); cycles = []
    for s0 in adj:
        if s0 in seen: continue
        cyc = [s0]; seen.add(s0); prev, cur = None, s0
        while True:
            nxt = [y for y in adj[cur] if y != prev] or adj[cur]
            y = nxt[0] if not (prev is None) else adj[cur][0]
            if y == s0 and len(cyc) > 1: break
            if y in seen: break
            cyc.append(y); seen.add(y); prev, cur = cur, y
        cycles.append(cyc)
    return cycles

def one_line(a, b, rng, skip=0.45):
    E = edges_of(a, b)
    st = {e: 'X' for e in E}
    n = len(loops(a, b, st))
    for sweep in range(20):
        order = E[:]; rng.shuffle(order)
        for e in order:
            if st[e] != 'X' or (n == 1 and rng.random() < skip) or (sweep > 0 and n == 1):
                continue
            m = rng.choice('AP'); st[e] = m
            n2 = len(loops(a, b, st))
            if n2 <= n: n = n2
            else: st[e] = 'X'
        if n == 1: break
    return st

def pos(i, j, side):
    x, y = j, -i
    return {'N': (x, y + .5), 'S': (x, y - .5), 'E': (x + .5, y), 'W': (x - .5, y)}[side]

def path(cyc):
    pts = []
    for k, (i, j, q) in enumerate(cyc):
        nxt = cyc[(k + 1) % len(cyc)]
        p0, p1 = [pos(i, j, s) for s in ENDS[q]]
        q0, q1 = [pos(nxt[0], nxt[1], s) for s in ENDS[nxt[2]]]
        shared = p0 if p0 in (q0, q1) else p1
        other = p1 if shared == p0 else p0
        if not pts: pts.append(other)
        pts.append(shared)
    if len(pts) > 1 and pts[-1] == pts[0]: pts.pop()
    return pts

def smooth(pts, it=4):
    for _ in range(it):
        out = []
        for k in range(len(pts)):
            p, q = pts[k], pts[(k + 1) % len(pts)]
            out += [(.75 * p[0] + .25 * q[0], .75 * p[1] + .25 * q[1]), (.25 * p[0] + .75 * q[0], .25 * p[1] + .75 * q[1])]
        pts = out
    return pts

def draw(ax, a, b, st, title=None):
    cyc = loops(a, b, st)
    for c in cyc:
        p = smooth(path(c)); p.append(p[0])
        ax.plot([x for x, _ in p], [y for _, y in p], color='#fbf6ea', lw=2.2, solid_capstyle='round')
    for i in range(a):
        for j in range(b):
            ax.plot(j, -i, 'o', color='#fbf6ea', ms=3.5)
    ax.set_aspect('equal'); ax.axis('off')
    ax.set_facecolor('#7a3b2e')
    if title: ax.set_title(title, color='#fbf6ea', fontsize=10)
    return len(cyc)
