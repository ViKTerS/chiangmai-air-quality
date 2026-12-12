import os
import sys

import pandas as pd
import psycopg2

conn = psycopg2.connect(os.environ["DATABASE_URL"])
query = open(sys.argv[1], encoding="utf-8").read()

with conn.cursor() as cur:
    cur.execute(query)
    columns = [d[0] for d in cur.description]
    rows = cur.fetchall()

conn.close()
print(pd.DataFrame(rows, columns=columns))