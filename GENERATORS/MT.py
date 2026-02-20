
import zlib
import hashlib
import numpy as np
from math import sqrt, log, cos, sin, pi


def _mt_seed(seed_value):
    """Initialise l'état MT: retourne (mt[624], index)."""
    n = 624
    f = 1812433253
    mt = [0] * n
    mt[0] = seed_value & 0xFFFFFFFF
    for i in range(1, n):
        prev = mt[i - 1]
        mt[i] = (f * (prev ^ (prev >> 30)) + i) & 0xFFFFFFFF
    return mt, n  # index=624 => twist requis avant extraction


def _mt_twist(mt):
    """Twist en place."""
    n = 624
    m = 397
    a = 0x9908B0DF
    upper_mask = 0x80000000
    lower_mask = 0x7FFFFFFF

    for i in range(n):
        x = (mt[i] & upper_mask) + (mt[(i + 1) % n] & lower_mask)
        xA = (x >> 1) & 0xFFFFFFFF
        if x & 1:
            xA ^= a
        mt[i] = (mt[(i + m) % n] ^ xA) & 0xFFFFFFFF


def _mt_extract_u32(mt, index):
    """Retourne (y32_tempered, new_index)."""
    n = 624
    if index >= n:
        _mt_twist(mt)
        index = 0

    y = mt[index]
    index += 1

    # Tempering
    y ^= (y >> 11)
    y ^= (y << 7) & 0x9D2C5680
    y ^= (y << 15) & 0xEFC60000
    y ^= (y >> 18)

    return y & 0xFFFFFFFF, index


def MT(seed_value, n):
    """MT19937: retourne n octets."""
    mt, idx = _mt_seed(seed_value)
    out = []
    for i in range(n):
        y, idx = _mt_extract_u32(mt, idx)
        out.append((y >> 24) & 255)
    return out


def MT_u32(seed_value, n32):
    """MT19937: retourne n32 sorties 32-bit (utile pour l'attaque clonage)."""
    mt, idx = _mt_seed(seed_value)
    out = []
    for i in range(n32):
        y, idx = _mt_extract_u32(mt, idx)
        out.append(y)
    return out