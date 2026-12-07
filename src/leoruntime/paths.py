import os
from pathlib import Path

ESA_PREP = Path(
    os.environ.get(
        "ESA_PREP",
        "/Volumes/WD_2TB/college/low-orbit-study/resources/code/ESA-ADB-main/data/preprocessed/multivariate",
    )
)
PARQUET = Path(
    os.environ.get("LEO_PARQUET", "/Volumes/WD_2TB/college/low-orbit-study/data/parquet")
)
