import os

import pandas as pd
import psycopg2
from psycopg2.extras import execute_values

from extract import extract

COLUMNS = ["time", "pm10", "pm2_5", "carbon_monoxide", "nitrogen_dioxide", "ozone"]


def load(df):
    conn = psycopg2.connect(os.environ["DATABASE_URL"])
    with conn, conn.cursor() as cur:
        # 1) สร้างตาราง: time เป็น TIMESTAMP PRIMARY KEY ที่เหลือเป็น REAL
        cur.execute("""
            CREATE TABLE IF NOT EXISTS air_quality (
                time TIMESTAMP PRIMARY KEY,
                pm10 REAL,
                pm2_5 REAL,
                carbon_monoxide REAL,
                nitrogen_dioxide REAL,
                ozone REAL
            )
        """)

        # 2) เตรียมข้อมูล: ค่า NaN ต้องแปลงเป็น None
        rows = [
            tuple(None if pd.isna(value) else value for value in row)
            for row in df[COLUMNS].itertuples(index=False, name=None)
        ]

        # 3) ใส่ข้อมูลแบบรันซ้ำได้
        execute_values(cur, """
            INSERT INTO air_quality (time, pm10, pm2_5, carbon_monoxide, nitrogen_dioxide, ozone)
            VALUES %s
            ON CONFLICT (time) DO UPDATE SET
                pm10 = EXCLUDED.pm10,
                pm2_5 = EXCLUDED.pm2_5,
                carbon_monoxide = EXCLUDED.carbon_monoxide,
                nitrogen_dioxide = EXCLUDED.nitrogen_dioxide,
                ozone = EXCLUDED.ozone
        """, rows)

    print(f"Loaded {len(rows)} rows")
    conn.close()


if __name__ == "__main__":
    load(extract())