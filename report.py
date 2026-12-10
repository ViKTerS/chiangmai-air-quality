import sqlite3
import sys
import pandas as pd

conn = sqlite3.connect("air_quality.db")
query = open(sys.argv[1], encoding="utf-8").read()
print(pd.read_sql_query(query, conn))
conn.close()