"""
Attaque 2 : réutilisation keystream (démo stream cipher)

On génère un keystream via MT maison (seed = 123 ^ nonce).
Si nonce réutilisé => même keystream => c1 xor c2 = m1 xor m2
"""

from ATTACKS.common import xor_bytes
from GENERATORS.MT import _mt_seed, _mt_extract_u32


def prng_stream_encrypt_demo(msg_bytes, nonce):
    ks = []
    mt, idx = _mt_seed(123 ^ nonce)
    for _ in range(len(msg_bytes)):
        y, idx = _mt_extract_u32(mt, idx)
        ks.append((y >> 24) & 255)
    ks = bytes(ks)
    return xor_bytes(msg_bytes, ks)


def demo():
    print("==============================")
    print("ATTAQUE 2 : keystream réutilisé (démo)")
    print("==============================")
    nonce = 999

    m1 = b"ATTACK AT DAWN!!!!"
    m2 = b"DEFEND AT DUSK!!!!"

    c1 = prng_stream_encrypt_demo(m1, nonce)
    c2 = prng_stream_encrypt_demo(m2, nonce)

    print("c1 XOR c2 =", xor_bytes(c1, c2))
    print("m1 XOR m2 =", xor_bytes(m1, m2))
    print("Leak OK ?", xor_bytes(c1, c2) == xor_bytes(m1, m2))