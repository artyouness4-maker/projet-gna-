"""
Tests sur les bits
- Balance des bits
- Autocorr des bits
- Runs test (nombre de runs)
"""

import numpy as np


def _to_bitlist(data):
    bits = []
    for b in data:
        for k in range(7, -1, -1):
            bits.append((b >> k) & 1)
    return bits


def bit_balance(data):
    bits = _to_bitlist(data)
    return sum(bits) / len(bits)


def bit_autocorr(data, lag):
    bits = np.array(_to_bitlist(data), dtype=float)
    bits -= bits.mean()

    if lag <= 0 or lag >= len(bits):
        return 0.0

    den = np.mean(bits * bits)
    if den == 0:
        return 0.0

    return np.mean(bits[:-lag] * bits[lag:]) / den


def runs_test_bits(data):
    """
    Runs test basique:
    - runs = nb de changements + 1
    - expected = (2*ones*zeros)/n + 1
    """
    bits = _to_bitlist(data)
    n = len(bits)
    ones = sum(bits)
    zeros = n - ones

    if ones == 0 or zeros == 0:
        return 1, 1.0

    runs = 1
    for i in range(1, n):
        if bits[i] != bits[i - 1]:
            runs += 1

    expected = (2.0 * ones * zeros) / n + 1.0
    return runs, expected