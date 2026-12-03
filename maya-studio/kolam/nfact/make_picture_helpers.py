import draw
def one_line_A(a, b, rng):
    """random one-line design with X and A only (copied from ../make_picture.py, made reusable)."""
    E = draw.edges_of(a, b)
    while True:
        st = {e: 'X' for e in E}; n = len(draw.loops(a, b, st))
        order = E[:]; rng.shuffle(order)
        for e in order:
            if n == 1 and rng.random() < 0.5: continue
            st[e] = 'A'; n2 = len(draw.loops(a, b, st))
            if n2 <= n: n = n2
            else: st[e] = 'X'
        if len(draw.loops(a, b, st)) == 1: return st
