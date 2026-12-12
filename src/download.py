from pathlib import Path


def download_month(year: int, month: int, dest_dir: Path) -> Path:
    # 1. สร้าง URL จาก year, month
    # 2. ถ้าไฟล์มีแล้ว -> return เลย
    # 3. โหลดแบบ stream ทีละ chunk เขียนลงไฟล์
    # 4. return path ของไฟล์

    url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_{year}-{month:02d}.parquet"
    print(url)
    return 

if __name__ == "__main__":
    raw_dir = Path("data/raw")
    download_month(2024, 1, raw_dir)
