def BBS(seed_value, n):
    """
    BBS démo (p,q petits => pas sécurisé en vrai).
    Bits = LSB(x), groupés par octet.
    """
    p = 383
    q = 503
    N = p * q

    x = (seed_value * seed_value) % N
    if x == 0:
        x = 1

    out = []
    for i in range(n):
        byte = 0
        for b in range(8):
            x = (x * x) % N
            byte |= (x & 1) << b
        out.append(byte)
    return out

