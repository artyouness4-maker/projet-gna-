def xor_bytes(a, b):
    n = min(len(a), len(b))
    return bytes([a[i] ^ b[i] for i in range(n)])
