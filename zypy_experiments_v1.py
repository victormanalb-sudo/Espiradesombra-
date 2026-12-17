import itertools
import numpy as np
from collections import defaultdict

def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))

# 1) Two progressions: same visible position, opposite phase/direction.
def position(x, direction, t, modulus=4):
    return (x + direction * t) % modulus
phase_separation = [
    (x, position(x, +1, 1) != position(x, -1, 1))
    for x in range(4)
]

# 2) K3: parity of three change flags.
k3 = {change: change[0] ^ change[1] ^ change[2]
       for change in itertools.product([0, 1], repeat=3)}
k3_blind = [change for change, out in k3.items()
            if any(change) and out == 0]

# 3) Gray and Antigray cycles over all 3-bit states.
gray_int = [i ^ (i >> 1) for i in range(8)]
gray = [tuple((x >> bit) & 1 for bit in (2, 1, 0)) for x in gray_int]
states = list(itertools.product([0, 1], repeat=3))
antigray = None
for perm in itertools.permutations(states[1:]):
    candidate = (states[0],) + perm
    if all(hamming(candidate[i], candidate[(i+1) % 8]) >= 2
           for i in range(8)):
        antigray = candidate
        break
gray_d = [hamming(gray[i], gray[(i+1) % 8]) for i in range(8)]
anti_d = [hamming(antigray[i], antigray[(i+1) % 8]) for i in range(8)]

# 4) Permutation/pairing: three pair partitions of the same four signals.
signals = (0, 0, 1, 0)
pairings = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))]
pair_outputs = [tuple(signals[i] ^ signals[j] for i,j in p)
                for p in pairings]

# 5) Nested operations: distinct interiors may collapse to the same endpoint.
# These are explicit toy operations (bit flips and reset-to-zero), not the
# user's complete Z/Toffoli matrix.
ops = {
    "flip0": lambda s: (1-s[0], s[1]),
    "flip1": lambda s: (s[0], 1-s[1]),
    "reset0": lambda s: (0, s[1]),
    "reset1": lambda s: (s[0], 0),
}
start = (1,1)
endpoint_groups = defaultdict(list)
for names in itertools.product(ops, repeat=3):
    s = start
    trajectory = [s]
    for name in names:
        s = ops[name](s)
        trajectory.append(s)
    endpoint_groups[s].append((names, tuple(trajectory)))
largest = max(endpoint_groups.values(), key=len)
distinct_interiors = len(set(tr[1:-1] for _, tr in largest))

# 6) Local energy transfer on a 5-node ring; no central reservoir.
energy = np.array([10., 0., 0., 0., 0.])
total_initial = float(energy.sum())
variance_initial = float(energy.var())
variance = [variance_initial]
for _ in range(20):
    flux = np.array([0.25*(energy[i]-energy[(i+1)%len(energy)])
                     for i in range(len(energy))])
    energy = energy - flux + np.roll(flux, 1)
    variance.append(float(energy.var()))

# 7) Selective sampling: sampling a period-4 cycle every 4 steps.
cycle = ["A", "B", "C", "D"]
full_reads = [cycle[t % 4] for t in range(12)]
sample_times = [0, 4, 8]
sampled_reads = [cycle[t % 4] for t in sample_times]

print("1 Phase: opposite directions separate after one step for all starts:",
      all(ok for _, ok in phase_separation), phase_separation)
print("2 K3 blind nonzero change patterns:", k3_blind)
print("3 Gray Hamming distances:", gray_d)
print("  Antigray Hamming distances:", anti_d)
print("4 Pairing outputs for", signals, ":", pair_outputs)
print("5 Same endpoint: paths in largest group =", len(largest),
      "; distinct interior trajectories =", distinct_interiors)
print("6 Energy total:", total_initial, "->", float(energy.sum()))
print("  Variance:", variance_initial, "->", float(energy.var()), "after 20 steps")
print("7 Full sampling reads:", len(full_reads), "; selective reads:",
      len(sampled_reads), "; sampled sequence:", sampled_reads)
