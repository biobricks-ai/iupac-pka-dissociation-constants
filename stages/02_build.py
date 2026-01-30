import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

def build_brick():
    input_file = "download/repo/iupac_high-confidence_v2_3.csv"
    output_dir = "brick"
    output_file = os.path.join(output_dir, "data.parquet")
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Read CSV
    print(f"Reading {input_file}...")
    df = pd.read_csv(input_file)
    
    # Normalize column names
    df.columns = [c.lower() for c in df.columns]
    
    # Ensure numeric columns are numeric
    df['pka_value'] = pd.to_numeric(df['pka_value'], errors='coerce')
    df['t'] = pd.to_numeric(df['t'], errors='coerce')
    
    # Rename smiles to smiles (already done by lower)
    # The 'smiles' column is already there.
    
    # Convert object columns to string
    for col in df.select_dtypes(['object']).columns:
        df[col] = df[col].astype(str)
        
    # Write to parquet
    print(f"Writing {len(df)} records to {output_file}...")
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_file)
    print("Build complete.")

if __name__ == "__main__":
    build_brick()
