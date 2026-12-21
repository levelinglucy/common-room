"""Decay day of 2233322211n for each final digit n, and of the census's
shortest 24-day seeds. For n >= 4 the target set adds the transuranic
atoms, taken as the pieces present late in the decay of the single digit n."""
import json
from chem import *
E = set(json.load(open('elements.json')))
def late(seed):
    s = set()
    for t, cur in enumerate(evolve(seed, 70)):
        if t >= 40: s |= set(cur)
    return s
def dd(s, T):
    for t, cur in enumerate(evolve(s, 60)):
        if all(p in T for p in cur): return t
for n in '123456789':
    T = E | (late(n) if n >= '4' else set())
    if n >= '4': print('  digit', n, 'transuranics:', sorted(late(n) - E))
    print('2233322211' + n, dd('2233322211' + n, T))
for s in ['2233322211', '333222112', '333222113']:
    print(s, dd(s, E))
