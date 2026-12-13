import crab
from fractions import Fraction

crab.set_range(0, 14)
S2, A2 = crab.build(True)
S1, A1 = crab.build(False)
print('pair states', len(S2), 'edges two-way', sum(map(len, A2)), 'one-way', sum(map(len, A1)))

def ratios(f, ks):
    prev = None
    out = []
    for k in ks:
        v = f(k)
        if prev:
            out.append((k, v, v / prev))
        prev = v
    return out

print('\nfree two-voice, one-way rule (ordinary first species, no boundary)')
for k, v, r in ratios(lambda k: crab.free_count(k, S1, A1), range(1, 41)):
    if k % 5 == 0: print(k, f'{r:.6f}')
print('free two-voice, two-way rule')
for k, v, r in ratios(lambda k: crab.free_count(k, S2, A2), range(1, 41)):
    if k % 5 == 0: print(k, f'{r:.6f}')

print('\ncrab canons (boundary perfect), n, count, ratio to n-2, odd/even')
C = {n: crab.crab_count(n, S2, A2, True) for n in range(1, 61)}
C0 = {n: crab.crab_count(n, S2, A2, False) for n in range(1, 61)}
for n in range(4, 61):
    line = f'{n:3d} {C[n]:>40d}  r2={C[n]/C[n-2]:.6f}'
    if n % 2 == 1:
        line += f'  odd/even(n-1)={C[n]/C[n-1]:.4f}'
    if n in (8, 12, 16, 20, 30, 40, 60) or n > 56:
        print(line)
print('\nsmall table, boundary perfect / no boundary')
for n in range(1, 21):
    print(n, C[n], C0[n])
# share of crab canons among all melodies with the melodic rules
crab.set_range(0, 14)
def nmel(n):
    v = [1] * len(crab.NOTES)
    for _ in range(n - 1):
        v = [sum(v[i] for i, a in enumerate(crab.NOTES) if crab.mel_ok(a, b)) for b in crab.NOTES]
    return sum(v)
print('\nmelodies of length 16', nmel(16), 'crab (no boundary)', C0[16], 'share', C0[16] / nmel(16))
