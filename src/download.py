import requests
from pathlib import Path

BASE_URL = "https://d37ci6vzurychx.cloudfront.net"


def download_zone_lookup(dest_dir: Path) -> Path:
    file_name = "taxi_zone_lookup.csv"
    url = f"{BASE_URL}/misc/{file_name}"
    dest_dir.mkdir(parents=True, exist_ok=True)
    out = dest_dir / file_name

    if out.exists():
        print(f"{file_name} already exists")
        return out

    print(f"Downloading {file_name}")
    download_file(url, out)
    print(f"Downloaded {file_name} successfully")

    return out


def download_file(url: str, out: Path) -> None:
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        tmp_file = out.with_name(out.name + ".part")
        with tmp_file.open("wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024):
                f.write(chunk)
    tmp_file.replace(out)


def download_month(year: int, month: int, dest_dir: Path) -> Path:
    file_name = f"yellow_tripdata_{year}-{month:02d}.parquet"
    url = f"{BASE_URL}/trip-data/{file_name}"
    dest_dir.mkdir(parents=True, exist_ok=True)
    out = dest_dir / file_name

    if out.exists():
        print(f"{file_name} already exists")
        return out
    
    print(f"Downloading {file_name}")
    download_file(url, out)
    print(f"Downloaded {file_name} successfully")

    return out


def main():
    project_root = Path(__file__).resolve().parent.parent
    raw_dir = project_root / "data" / "raw"
    download_zone_lookup(raw_dir)
    download_month(2024, 1, raw_dir)


if __name__ == "__main__":
    main()
