# -*- coding: utf-8 -*-
"""
Tests d'uniformité (bytes 0..255)
- Chi2 uniformité
- KS simple (sur byte/256 dans [0,1))
"""

import numpy as np


def _counts_256(data):
    counts = [0] * 256
    for b in data:
        counts[b] += 1
    return counts


def chi2_uniform(data):
    n = len(data)
    exp = n / 256.0
    s = 0.0
    counts = _counts_256(data)
    for c in counts:
        s += ((c - exp) ** 2) / exp
    return s


def ks_uniform_bytes(data):
    """
    KS simple: on normalise byte/256 -> [0,1)
    puis on compare xi trié à cdf=(i-0.5)/n.
    """
    x = np.array(data, dtype=float) / 256.0
    x.sort()
    n = len(x)

    dmax = 0.0
    for i, xi in enumerate(x, start=1):
        cdf = (i - 0.5) / n
        d = abs(cdf - xi)
        if d > dmax:
            dmax = d
    return dmax