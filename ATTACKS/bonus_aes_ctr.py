"""
Bonus : AES-CTR nonce réutilisé

Si même (key, nonce) est réutilisé :
  c1 = m1 xor ks
  c2 = m2 xor ks
=> c1 xor c2 = m1 xor m2
"""

from ATTACKS.common import xor_bytes


def aes_ctr_encrypt(key, nonce, plaintext):
    try:
        from Crypto.Cipher import AES
    except ImportError:
        raise ImportError("PyCryptodome manquant. Installe: pip install pycryptodome")
    cipher = AES.new(key, AES.MODE_CTR, nonce=nonce)
    return cipher.encrypt(plaintext)


def demo():
    print("==============================")
    print("BONUS : AES-CTR nonce reuse")
    print("==============================")
    try:
        key = b"\x01" * 16
        nonce = b"\x02" * 8

        m1 = b"ATTACK AT DAWN!!!!"
        m2 = b"DEFEND AT DUSK!!!!"

        c1 = aes_ctr_encrypt(key, nonce, m1)
        c2 = aes_ctr_encrypt(key, nonce, m2)

        leak = xor_bytes(c1, c2)
        check = xor_bytes(m1, m2)

        print("Leak OK ?", leak == check)
        print("c1 XOR c2 =", leak)
        print("m1 XOR m2 =", check)

    except Exception as e:
        print("AES-CTR non exécuté :", e)