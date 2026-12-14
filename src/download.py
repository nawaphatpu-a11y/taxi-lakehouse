import requests
from pathlib import Path

def download_month(year: int, month: int, dest_dir: Path) -> Path:

    file_name = f"yellow_tripdata_{year}-{month:02d}.parquet"
    url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/{file_name}"
    dest_dir.mkdir(parents=True, exist_ok=True)
    out = dest_dir / file_name

    if out.exists():
        print(f"{file_name} already exists")
        return out
    
    print(f"Downloading {file_name}")
    r = requests.get(url)
    out.write_bytes(r.content)
    print(f"Downloaded {file_name} successfully")

    return out

def main():
    project_root = Path(__file__).resolve().parent.parent
    raw_dir = project_root / "data" / "raw"
    download_month(2024, 1, raw_dir)

if __name__ == "__main__":
    main()
