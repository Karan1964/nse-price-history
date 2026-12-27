"""Take freshly fetched years into data/ and csv/, but never replace a file with one that has fewer trading days."""
import glob
import os
import shutil
import sys

import pandas as pd

bad = False
for f in sorted(glob.glob(os.path.join(sys.argv[1], "prices_*.parquet"))):
    name = os.path.basename(f)
    new, old = pd.read_parquet(f), os.path.join("data", name)
    n_new = new["date"].nunique()
    n_old = pd.read_parquet(old, columns=["date"])["date"].nunique() if os.path.exists(old) else 0
    print(f"{name}: {n_old} -> {n_new} trading days, last {new['date'].max():%Y-%m-%d}")
    if n_new < n_old:
        print("  fewer days than before: kept the old file")
        bad = True
        continue
    shutil.copy(f, old)
    miss = f"missing_{name[7:11]}.txt"
    if os.path.exists(os.path.join(sys.argv[1], miss)):
        shutil.copy(os.path.join(sys.argv[1], miss), os.path.join("data", miss))
    new.to_csv(os.path.join("csv", name.replace(".parquet", ".csv.gz")), index=False, compression="gzip")
sys.exit(1 if bad else 0)
