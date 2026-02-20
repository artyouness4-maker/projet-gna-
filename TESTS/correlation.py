# -*- coding: utf-8 -*-
"""
Tests de corrélation
- Autocorrélation des bytes (lags)
"""

import numpy as np


def autocorr_bytes(data, lag):
    x = np.array(data, dtype=float)
    x -= x.mean()

    if lag <= 0 or lag >= len(x):
        return 0.0

    den = np.mean(x * x)
    if den == 0:
        return 0.0

    return np.mean(x[:-lag] * x[lag:]) / den