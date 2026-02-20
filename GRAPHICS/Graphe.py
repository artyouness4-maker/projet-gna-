import numpy as np 
import matplotlib.pyplot as plt 
from TESTS.correlation import autocorr_bytes

def plot_hist_bytes(data, title, save_path):
    plt.figure()
    plt.hist(np.array(data, dtype=np.uint8), bins=256, range=(0, 255))
    plt.title(title)
    plt.xlabel("byte (0..255)")
    plt.ylabel("count")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.show()
    plt.close()


def plot_autocorr_curve(data, max_lag, title, save_path):
    lags = list(range(1, max_lag + 1))
    vals = [autocorr_bytes(data, lag) for lag in lags]

    plt.figure()
    plt.plot(lags, vals)
    plt.title(title)
    plt.xlabel("lag")
    plt.ylabel("autocorr (normalisée)")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.show()
    plt.close()


def plot_pairs_heatmap(data, title, save_path):
    a = np.array(data[:-1], dtype=np.uint8)
    b = np.array(data[1:], dtype=np.uint8)

    H = np.zeros((256, 256), dtype=np.int64)
    for i in range(len(a)):
        H[a[i], b[i]] += 1

    plt.figure()
    plt.imshow(H, origin="lower", aspect="auto")
    plt.title(title)
    plt.xlabel("byte[i+1]")
    plt.ylabel("byte[i]")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.show()
    plt.close()