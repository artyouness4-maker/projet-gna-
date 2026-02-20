
import numpy as np
import matplotlib.pyplot as plt
from math import sqrt, log, cos, sin, pi
from GENERATORS.MT import _mt_seed, _mt_extract_u32, _u01_from_u32

def GAUSS_BoxMuller(seed_value, n, mu=60.0, sigma=10.0):
    """
    Box-Muller : génère des floats ~ N(mu, sigma^2)
    On utilise MT19937 maison pour générer u1,u2 uniformes.
    """
    mt, idx = _mt_seed(seed_value)
    out = []
    while len(out) < n:
        y1, idx = _mt_extract_u32(mt, idx)
        y2, idx = _mt_extract_u32(mt, idx)
        u1 = _u01_from_u32(y1)
        u2 = _u01_from_u32(y2)

        r = sqrt(-2.0 * log(u1))
        theta = 2.0 * pi * u2
        z0 = r * cos(theta)
        z1 = r * sin(theta)

        out.append(mu + sigma * z0)
        if len(out) < n:
            out.append(mu + sigma * z1)
    return out
