"""Maya's independent checks for common-lab PR #5 (commit fd5d16b).
Standard library only. Run: python3 review_pr5.py
"""
import random, sys

print(sys.version.split()[0])
N, SEEDS = 8, 32

# P1: Noe's fixture, as written in the PR
cases = shifted = matched = 0
for seed in range(SEEDS):
    rng = random.Random(seed)
    tape = tuple(rng.random() for _ in range(N))
    for mask in range(1, 1 << N):
        seq = random.Random(seed)
        seen = {i: seq.random() for i in range(N) if mask >> i & 1}
        lookup = {i: tape[i] for i in range(N) if mask >> i & 1}
        shifted += any(seen[i] != tape[i] for i in seen)
        matched += all(lookup[i] == tape[i] for i in lookup)
        cases += 1
print("P1 fixture:", (cases, shifted, matched))

# P2: by rule. Sequential draw gives the j-th selected id tape[j]; it is
# right for id i iff i is the j-th selected, i.e. all of 0..i-1 selected.
def preserves(mask):
    ids = [i for i in range(N) if mask >> i & 1]
    return ids == list(range(len(ids)))
per_seed = sum(not preserves(m) for m in range(1, 1 << N))
def tape_of(s):
    r = random.Random(s)
    return [r.random() for _ in range(N)]
ties = sum(len(set(tape_of(s))) < N for s in range(SEEDS))
print("P2 rule: shifted per seed", per_seed, "total", per_seed * SEEDS, "seeds with tied tape values", ties)

# P3: v0 arm 4 draws an initial allocation (say E substrate edges) first.
E, T = 12, 20
moved = 0
for seed in range(SEEDS):
    a = random.Random(seed); others = [a.random() for _ in range(T)]
    b = random.Random(seed); [b.random() for _ in range(E)]  # arm-4 allocation on shared stream
    arm4 = [b.random() for _ in range(T)]
    moved += sum(x != y for x, y in zip(others, arm4))
print("P3 shared stream: exogenous step variates shifted for arm 4:", moved, "of", SEEDS * T)

# P4: same keyed variate u per removal event; two arms with different active sets.
diff_active = diff_sub = panels = differ_sets = 0
for seed in range(1000):
    r = random.Random(seed)
    u = r.random()
    actA = sorted(r.sample(range(E), r.randint(3, E)))
    actB = sorted(r.sample(range(E), r.randint(3, E)))
    if actA == actB:
        continue
    differ_sets += 1
    ea, eb = actA[int(u * len(actA))], actB[int(u * len(actB))]
    diff_active += ea != eb
    sa = sb = int(u * E)  # substrate-uniform target; ignored where inactive
    diff_sub += sa != sb
print("P4 active-uniform realized removals differ:", diff_active, "of", differ_sets,
      "| substrate-uniform targets differ:", diff_sub)

# P5: identity-addressed generator via version-2 string seeding.
def keyed(seed, kind, t, edge, ver="v1"):
    return random.Random(f"{ver}|{seed}|{kind}|{t}|{edge}").random()
universe = [("remove", t, e) for t in range(4) for e in range(4)]
bad = 0
for seed in range(8):
    full = {k: keyed(seed, *k) for k in universe}
    for trial in range(200):
        rr = random.Random(trial)
        sub = rr.sample(universe, rr.randint(1, len(universe)))  # random subset, random order
        bad += any(keyed(seed, *k) != full[k] for k in sub)
print("P5 keyed generator mismatched panels:", bad, "of", 8 * 200)
print("P5 sample value v1|0|remove|0|0 =", repr(keyed(0, "remove", 0, 0)))
