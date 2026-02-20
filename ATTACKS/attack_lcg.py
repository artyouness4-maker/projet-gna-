"""
Attaque 1 : bruteforce seed LCG
"""

from GENERATORS.LCG import LCG


def attack_lcg_seed_bruteforce(observed, max_seed=65535):
    for s in range(max_seed + 1):
        if LCG(s, len(observed)) == observed:
            return s
    return None


def demo():
    print("==============================")
    print("ATTAQUE 1 : LCG seed recovery")
    print("==============================")
    secret_seed = 4242
    observed = LCG(secret_seed, 10)
    found = attack_lcg_seed_bruteforce(observed, 65535)

    print("observed =", observed)
    print("secret   =", secret_seed)
    print("found    =", found)