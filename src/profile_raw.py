import pandas as pd
from pathlib import Path



def print_profile(name: str, df) -> None:
    print(f"Profile_{name}")
    print(f"Data size of {name}: {df.shape}")
    print("="*100)
    print(df.dtypes)
    print("="*100)
    print(df.head())
    print(f"Memory Usage: {df.memory_usage(deep=True).sum()} bytes")
    print("="*100)

    
def profile_zones(dest_dir: Path) -> None:
    file_name = "taxi_zone_lookup.csv"

    df = pd.read_csv(dest_dir/file_name)
    print_profile(file_name, df)


def profile_trips(dest_dir: Path) -> None:
    file_name = "yellow_tripdata_2024-01.parquet"

    df = pd.read_parquet(dest_dir/file_name)
    print_profile(file_name, df)


def main():
    project_root = Path(__file__).resolve().parent.parent
    raw_dir = project_root / "data" /"raw"
    profile_trips(raw_dir)
    profile_zones(raw_dir)


if __name__ == "__main__":
    main()