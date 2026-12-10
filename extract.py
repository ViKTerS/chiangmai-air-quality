import requests
import pandas as pd

URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

params = {
    "latitude": 18.7969,
    "longitude": 98.9831,
    "hourly": "pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,ozone",
    "past_days": 7,
    "timezone": "Asia/Bangkok"
}

# 1) เรียก API
response = requests.get(URL, params=params, timeout=30)

# 2) ถ้า status_code ไม่ใช่ 200 ให้ print ข้อความแล้วหยุด
if response.status_code != 200:
    print(f"Error: {response.status_code}", response.text)
    exit()
hourly_data = response.json()["hourly"]

# 3) เอา response.json()["hourly"] ไปสร้าง DataFrame
df = pd.DataFrame(hourly_data)

# 4) แสดงผล
print(df.head())
print(len(df))