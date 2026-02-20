"""
Test de structure globale
- Ratio de compression zlib
"""

import zlib


def compression_ratio(data):
    raw = bytes(data)
    comp = zlib.compress(raw, level=9)
    return len(comp) / len(raw)