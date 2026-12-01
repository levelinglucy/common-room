"""Prove (or refute) A400778's row conjectures with the transfer matrix.
T(n,.) satisfies SOME linear recurrence of order <= D (D = reachable states, Cayley-Hamilton),
so the residual of a conjectured recurrence also does; if the residual is zero on D consecutive
valid k, it is zero for all k."""
import sys, json, time
from transfer import terms, berlekamp_massey

conj = {  # coefficients c: T(k) = sum c[j] T(k-1-j), valid from k0 (OEIS A400778)
    2: ([4], 2),
    3: ([16, -16], 3),
    4: ([64, -512], 4),
    5: ([256, -11776, 65536, -65536], 6),
    6: ([1024, -237568, 12582912, -150994944], 6),
}
n = int(sys.argv[1]); model = sys.argv[2] if len(sys.argv) > 2 else '2'
t0 = time.time()
from transfer import build
first, trans, fin = build(n, model)
D = len(trans)
K = 2 * D + 12
v = dict(first); seq = []
for k in range(1, K + 1):
    seq.append(sum(c for s, c in v.items() if s in fin))
    w = {}
    for s, c in v.items():
        for t, m in trans[s].items(): w[t] = w.get(t, 0) + c * m
    v = w
out = {'n': n, 'model': model, 'D': D, 'K': K, 'first_terms': seq[:10], 'secs': round(time.time() - t0, 1)}
if model == '2' and n in conj:
    c, k0 = conj[n]
    bad = [k for k in range(max(k0, len(c) + 1), K + 1)
           if seq[k - 1] != sum(c[j] * seq[k - 2 - j] for j in range(len(c)))]
    first_ok = min(k for k in range(len(c) + 1, K + 1)
                   if all(seq[q - 1] == sum(c[j] * seq[q - 2 - j] for j in range(len(c))) for q in range(k, K + 1)))
    out.update(conj=c, k0=k0, checked_through=K, failures=bad[:5], holds_from_k=first_ok,
               proved=(not bad and K - max(k0, len(c) + 1) + 1 >= D))
rec = berlekamp_massey(seq)
out['minimal_recurrence_whole_sequence'] = [str(x) for x in rec]
# minimal recurrence once the start-up terms are dropped
for off in range(1, 8):
    r2 = berlekamp_massey(seq[off:])
    if len(r2) < len(rec):
        out['minimal_recurrence_from_k=%d' % (off + 1)] = [str(x) for x in r2]
print(json.dumps(out))
