import sys
from pathlib import Path

import pyarrow.csv as pv
import pyarrow.parquet as pq

from leoruntime.paths import ESA_PREP, PARQUET


def csv_to_parquet(src: Path, dst: Path) -> int:
    dst.parent.mkdir(parents=True, exist_ok=True)
    reader = pv.open_csv(src, read_options=pv.ReadOptions(block_size=64 << 20))
    rows = 0
    with pq.ParquetWriter(dst, reader.schema, compression="zstd") as w:
        for batch in reader:
            w.write_batch(batch)
            rows += batch.num_rows
    return rows


def main():
    # e.g.  uv run python -m leoruntime.data.convert \
    #           ESA-Mission1-semi-supervised/3_months.train.csv M1_3_months.train.parquet
    src, name = sys.argv[1], sys.argv[2]
    n = csv_to_parquet(ESA_PREP / src, PARQUET / name)
    print(f"{name}: {n} rows")


if __name__ == "__main__":
    main()
