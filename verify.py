import pyarrow.parquet as pq
import sys

try:
    table = pq.read_table("brick/data.parquet")
    print(f"Read {table.num_rows} rows.")
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
