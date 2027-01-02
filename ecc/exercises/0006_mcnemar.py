"""Did the gate help, or did it get lucky? An exact McNemar test.

Each task was tried twice: once with ECC's GateGuard hook, once without.
Pairs with the same result both times say nothing about the gate, so only the
pairs that differ count. If the gate does nothing, each of those is a coin toss.

    python3 exercises/0006_mcnemar.py 15 8
"""
import sys
from math import comb


def p_value(gate_only, off_only):
    """How often a fair coin would be at least this lopsided, either way."""
    n = gate_only + off_only
    tail = sum(comb(n, k) for k in range(min(gate_only, off_only) + 1)) / 2**n
    return min(1, 2 * tail)


if __name__ == "__main__":
    gate_only, off_only = int(sys.argv[1]), int(sys.argv[2])
    p = p_value(gate_only, off_only)
    print(f"passed only with the gate: {gate_only}, only without it: {off_only}")
    print(f"p = {p:.3f}:", "unlikely to be luck alone" if p < 0.05 else "luck could explain this")
