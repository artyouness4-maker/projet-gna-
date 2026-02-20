
def XOR_NRBG(bytes1, bytes2):
    """XOR de deux flux. Si une source est imprévisible, le XOR tend à rester imprévisible."""
    n = min(len(bytes1), len(bytes2))
    out = []
    for i in range(n):
        out.append((bytes1[i] ^ bytes2[i]) & 255)
    return out

