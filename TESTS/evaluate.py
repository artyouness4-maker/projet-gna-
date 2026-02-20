
"""
Fichier central: combine tous les tests et affiche le rapport.
"""

from TESTS.entropy import shannon_entropy, min_entropy
from TESTS.uniformity import chi2_uniform, ks_uniform_bytes
from TESTS.correlation import autocorr_bytes
from TESTS.bits import bit_balance, bit_autocorr, runs_test_bits
from TESTS.compression import compression_ratio


def evaluate_rng(name, data):
    runs, runs_exp = runs_test_bits(data)

    return {
        "name": name,
        "n_bytes": len(data),
        "H_shannon": shannon_entropy(data),
        "H_min": min_entropy(data),
        "chi2": chi2_uniform(data),
        "KS": ks_uniform_bytes(data),
        "acorr1": autocorr_bytes(data, 1),
        "acorr8": autocorr_bytes(data, 8),
        "bit_ones": bit_balance(data),
        "bit_acorr1": bit_autocorr(data, 1),
        "runs": runs,
        "runs_exp": runs_exp,
        "compress_ratio": compression_ratio(data),
    }


def print_report(results):
    print("\n=== RAPPORT TESTS RNG ===")

    for r in results:
        print("\nRNG:", r["name"], "(n=%d bytes)" % r["n_bytes"])
        print("  Shannon entropy (<=8):", round(r["H_shannon"], 4))
        print("  Min-entropy (<=8):    ", round(r["H_min"], 4))
        print("  Chi2 (uniformité):    ", round(r["chi2"], 2))
        print("  KS (uniforme):        ", round(r["KS"], 6))
        print("  Autocorr bytes (1):   ", round(r["acorr1"], 6))
        print("  Autocorr bytes (8):   ", round(r["acorr8"], 6))
        print("  Bit balance (~0.5):   ", round(r["bit_ones"], 6))
        print("  Bit autocorr (1):     ", round(r["bit_acorr1"], 6))
        print("  Runs bits:            ", r["runs"], "(attendu ~", round(r["runs_exp"], 1), ")")
        print("  Compression ratio ~1: ", round(r["compress_ratio"], 4))