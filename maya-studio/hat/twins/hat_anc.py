"""Hat tiling with metatile ancestry. Wraps ../hat.py (port of Kaplan's hatviz).
tiling_anc(L) -> hats [(label, T)], anc: list per level k=1..L of (ids array, types list, centres dict id->(x,y))
anc[k-1][0][h] = id of hat h's level-k metatile instance.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import hat as H
from hat import mul, transPt, ident

def name_tiles(tiles):
    for m, n in zip(tiles, 'HTPF'): m.name = n
    return tiles

def build(L, which='H'):
    tiles = name_tiles(H.initial())
    for _ in range(L - 1):
        tiles = name_tiles(H.metatiles(H.patch(*tiles)))
    top = dict(zip('HTPF', tiles))[which]
    hats = []; path_ids = []   # per hat: tuple of instance ids from level L down to 1
    inst = []                  # id -> (level, type, centre)
    def walk(g, T, level, stack):
        if isinstance(g, H.Hat):
            hats.append((g.label, T)); path_ids.append(tuple(stack)); return
        cx = sum(p[0] for p in g.shape) / len(g.shape); cy = sum(p[1] for p in g.shape) / len(g.shape)
        iid = len(inst); inst.append((level, g.name, transPt(T, (cx, cy))))
        stack.append(iid)
        for Tc, ch in g.children: walk(ch, mul(T, Tc), level - 1, stack)
        stack.pop()
    walk(top, ident, L, [])
    return hats, path_ids, inst

if __name__ == '__main__':
    hats, P, inst = build(4)
    print(len(hats), len(inst), P[0], inst[P[0][0]], inst[P[0][-1]])
