
import zlib
import hmac
import hashlib




def _hmac_sha256(key, data):
    return hmac.new(key, data, hashlib.sha256).digest()


def hmac_drbg_init(entropy, nonce=b"", personalization=b""):
    """HMAC-DRBG init (SP800-90A) : retourne (K, V)."""
    K = b"\x00" * 32
    V = b"\x01" * 32
    seed_material = entropy + nonce + personalization

    K = _hmac_sha256(K, V + b"\x00" + seed_material)
    V = _hmac_sha256(K, V)
    K = _hmac_sha256(K, V + b"\x01" + seed_material)
    V = _hmac_sha256(K, V)
    return K, V


def hmac_drbg_generate(K, V, n_bytes, additional_input=b""):
    """Génère n_bytes octets. Retourne (out_bytes, K, V) mis à jour."""
    if additional_input:
        K = _hmac_sha256(K, V + b"\x00" + additional_input)
        V = _hmac_sha256(K, V)
        K = _hmac_sha256(K, V + b"\x01" + additional_input)
        V = _hmac_sha256(K, V)

    out = b""
    while len(out) < n_bytes:
        V = _hmac_sha256(K, V)
        out += V
    out = out[:n_bytes]

    # Update final
    K = _hmac_sha256(K, V + b"\x00")
    V = _hmac_sha256(K, V)
    return out, K, V


def DRBG_HMAC(seed_value, n):
    """
    Wrapper projet : retourne liste d'int 0..255.
    seed_value -> entropie DÉTERMINISTE (reproductible).
    """
    entropy = seed_value.to_bytes(32, "big", signed=False)
    nonce = b"GNAs_nonce"
    K, V = hmac_drbg_init(entropy, nonce=nonce, personalization=b"GNAs_DRBG")
    out_bytes, K, V = hmac_drbg_generate(K, V, n)
    return list(out_bytes)
