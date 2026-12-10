import sqlite3
from extract import extract

COLUMNS = ["time", "pm10", "pm2_5", "carbon_monoxide", "nitrogen_dioxide", "ozone"]


def load(df):
    conn = sqlite3.connect("air_quality.db")

    # 1) สร้างตาราง (ถ้ายังไม่มี)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS air_quality (
            time TEXT PRIMARY KEY,
            pm10 REAL,
            pm2_5 REAL,
            carbon_monoxide REAL,
            nitrogen_dioxide REAL,
            ozone REAL
        )
    """)

    # 2) เตรียมข้อมูล (ต้องอยู่ก่อน executemany)
    rows = [
        (t.strftime("%Y-%m-%d %H:%M:%S"), pm10, pm25, co, no2, o3)
        for t, pm10, pm25, co, no2, o3 in df[COLUMNS].itertuples(index=False)
    ]

    # 3) ใส่ข้อมูล (รันซ้ำได้ ไม่ซ้ำแถว)
    conn.executemany("""
        INSERT OR REPLACE INTO air_quality
            (time, pm10, pm2_5, carbon_monoxide, nitrogen_dioxide, ozone)
        VALUES (?, ?, ?, ?, ?, ?)
    """, rows)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    df = extract()
    load(df)