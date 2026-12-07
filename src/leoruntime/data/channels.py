import pandas as pd

LIGHT_M1 = [f"channel_{i}" for i in range(41, 47)]
LIGHT_M2 = [f"channel_{i}" for i in range(18, 29)]


def label_cols(channels):
    return [f"is_anomaly_{c}" for c in channels]
