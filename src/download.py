import requests
from pathlib import Path

def download_month(year: int, month: int, dest_dir: Path) -> Path:

    url_name = f"yellow_tripdata_{year}-{month:02d}.parquet"
    url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/{url_name}"
    dest_dir.mkdir(parents=True, exist_ok=True)

    r = requests.get(url)
    out = dest_dir / url_name
    out.write_bytes(r.content)
    return out

def main():
    
    project_root = Path(__file__).resolve().parent.parent
    raw_dir = project_root / "data" / "raw"
    download_month(2024, 1, raw_dir)

if __name__ == "__main__":
    main()
