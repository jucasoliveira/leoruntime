import numpy as np
from numpy.lib.stride_tricks import sliding_window_view


def make_windows(df, channels, labels, w: int, stride: int):
    X = df[channels].to_numpy(np.float32)                          # (T, C)
    y = df[labels].to_numpy(np.uint8)                              # (T, C)
    Xw = sliding_window_view(X, w, axis=0)[::stride]               # (N, C, w)
    yw = sliding_window_view(y, w, axis=0)[::stride].max(
        axis=-1)  # (N, C): 1 if any point anomalous
    return Xw, yw
