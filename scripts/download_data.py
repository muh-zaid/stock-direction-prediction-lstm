"""Download the CS5352 dataset via kagglehub into ../data/.

Requires your own Kaggle authentication (kagglehub will prompt or use
your local Kaggle credentials). The CSV is not committed to the repo.
"""
import os
import shutil

import kagglehub

DATASET = "programmer3/financial-time-series-dataset"
FILENAME = "financial_timeseries_dataset.csv"


def main() -> None:
    path = kagglehub.dataset_download(DATASET)
    src = os.path.join(path, FILENAME)
    if not os.path.exists(src):
        raise FileNotFoundError(f"{FILENAME} not found in {path}: {os.listdir(path)}")
    dest_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, FILENAME)
    shutil.copyfile(src, dest)
    print(f"Copied to {os.path.normpath(dest)}")


if __name__ == "__main__":
    main()
