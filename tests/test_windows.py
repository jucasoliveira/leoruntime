import numpy as np
import pandas as pd
from leoruntime.data.windows import make_windows


def test_window_label_is_any_anomaly():
    df = pd.DataFrame(
        {"c": np.arange(10.0), "is_anomaly_c": [0]*5 + [1] + [0]*4})
    Xw, yw = make_windows(df, ["c"], ["is_anomaly_c"], w=3, stride=1)
    assert Xw.shape == (8, 1, 3)
    assert yw[:, 0].tolist() == [0, 0, 0, 1, 1, 1, 0, 0]
