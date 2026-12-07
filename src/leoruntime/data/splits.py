import pandas as pd


def split_by_time(df, cal_start, test_start="2007-01-01"):
    t = df["timestamp"]
    train = df[t < pd.Timestamp(cal_start)]
    cal = df[(t >= pd.Timestamp(cal_start)) & (t < pd.Timestamp(test_start))]
    return train, cal
