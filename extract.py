import requests
import pandas as pd

URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

PARAMS = {
    "latitude": 18.7969,
    "longitude": 98.9831,
    "hourly": "pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,ozone",
    "past_days": 7,
    "timezone": "Asia/Bangkok",
}


def extract():
    """ดึงข้อมูลคุณภาพอากาศจาก Open-Meteo แล้วคืนค่าเป็น DataFrame"""
    response = requests.get(URL, params=PARAMS, timeout=30)

    if response.status_code != 200:
        raise SystemExit(f"Error: {response.status_code} {response.text}")

    df = pd.DataFrame(response.json()["hourly"])
    df["time"] = pd.to_datetime(df["time"])
    return df


if __name__ == "__main__":
    df = extract()
    print(df.head())
    print(len(df))
    print(df.isna().sum())