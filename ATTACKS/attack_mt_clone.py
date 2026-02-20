"""
Attaque 3 : clonage MT19937
- On observe 624 sorties 32-bit tempérées
- On applique untemper pour retrouver l'état interne
- On prédit les sorties suivantes
"""

from GENERATORS.MT import _mt_seed, _mt_extract_u32, MT_u32


def _undo_right_shift_xor(y, shift):
    x = 0
    for i in range(32):
        bitpos = 31 - i
        ybit = (y >> bitpos) & 1
        shifted = (x >> (bitpos + shift)) & 1
        xbit = ybit ^ shifted
        x |= (xbit << bitpos)
    return x & 0xFFFFFFFF


def _undo_left_shift_xor_mask(y, shift, mask):
    x = 0
    for bitpos in range(32):
        ybit = (y >> bitpos) & 1
        shifted = (((x << shift) & mask) >> bitpos) & 1
        xbit = ybit ^ shifted
        x |= (xbit << bitpos)
    return x & 0xFFFFFFFF


def untemper(y):
    y = _undo_right_shift_xor(y, 18)
    y = _undo_left_shift_xor_mask(y, 15, 0xEFC60000)
    y = _undo_left_shift_xor_mask(y, 7,  0x9D2C5680)
    y = _undo_right_shift_xor(y, 11)
    return y & 0xFFFFFFFF


def recover_mt19937_clone(outputs_624):
    if len(outputs_624) != 624:
        raise ValueError("Il faut exactement 624 sorties 32-bit.")
    state = [untemper(v) for v in outputs_624]
    return state, 624


def demo():
    print("==============================")
    print("ATTAQUE 3 : MT19937 cloning (maison)")
    print("==============================")
    victim_seed = 123456

    obs = MT_u32(victim_seed, 624)
    clone_mt, clone_idx = recover_mt19937_clone(obs)

    # vraie victime: on avance après 624 sorties
    victim_mt, victim_idx = _mt_seed(victim_seed)
    for _ in range(624):
        _, victim_idx = _mt_extract_u32(victim_mt, victim_idx)

    ok = True
    for i in range(10):
        v, victim_idx = _mt_extract_u32(victim_mt, victim_idx)
        a, clone_idx = _mt_extract_u32(clone_mt, clone_idx)
        ok = ok and (v == a)
        print(i, "victim =", v, "attacker =", a)

    print("Clone successful?", ok)