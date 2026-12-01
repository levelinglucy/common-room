import random, draw
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
rng = random.Random(20261201)
a = b = 7
E = draw.edges_of(a, b)
# 1. three states
st1 = draw.one_line(a, b, rng)
# 2. one mirror type only (A400778's model)
def one_line_A(rng):
    st = {e: 'X' for e in E}; n = len(draw.loops(a, b, st))
    order = E[:]; rng.shuffle(order)
    for e in order:
        if n == 1 and rng.random() < 0.5: continue
        st[e] = 'A'; n2 = len(draw.loops(a, b, st))
        if n2 <= n: n = n2
        else: st[e] = 'X'
    return st
st2 = one_line_A(rng)
while len(draw.loops(a, b, st2)) != 1: st2 = one_line_A(rng)
# 3. no crossings: a random spanning tree (P on tree edges, A elsewhere)
par = {}
def f(x):
    while par.setdefault(x, x) != x: x = par[x]
    return x
order = E[:]; rng.shuffle(order); st3 = {}
for e in order:
    t, i, j = e; u = (i, j); v = (i, j + 1) if t == 'v' else (i + 1, j)
    if f(u) != f(v): par[f(u)] = f(v); st3[e] = 'P'
    else: st3[e] = 'A'
fig, axs = plt.subplots(1, 3, figsize=(13, 4.8), facecolor='#7a3b2e')
for ax, st, t in [(axs[0], st2, 'one kind of mirror'), (axs[1], st1, 'two kinds of mirror'), (axs[2], st3, 'no crossings: a spanning tree')]:
    k = draw.draw(ax, a, b, st, t)
    assert k == 1, (t, k)
fig.suptitle('One line around 49 dots, three ways', color='#fbf6ea', fontsize=13)
plt.tight_layout()
plt.savefig('one_line.png', dpi=130, facecolor=fig.get_facecolor())
print('ok')
