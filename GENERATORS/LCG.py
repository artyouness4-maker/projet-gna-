def LCG(seed_value, n):
    """sortie = octet de poids fort """
    a = 1664525
    c = 1013904223
    x = seed_value & 0xFFFFFFFF
    out = []
    for i in range(n):
        x = (a * x + c) & 0xFFFFFFFF
        out.append((x >> 24) & 255)
    return out