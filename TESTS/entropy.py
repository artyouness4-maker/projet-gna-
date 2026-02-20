"""
Tests d'entropie (sur bytes 0..255)
- Entropie de Shannon
- Min-entropie
"""

from math import log


def _counts_256(data):
    counts = [0] * 256
    for b in data:
        counts[b] += 1
    return counts


def shannon_entropy(data):
    n = len(data)
    counts = _counts_256(data)
    e = 0.0
    for c in counts:
        if c > 0:
            p = c / n
            e -= p * log(p, 2)
    return e


def min_entropy(data):
    n = len(data)
    counts = _counts_256(data)
    pmax = max(counts) / n
    return -log(pmax, 2)