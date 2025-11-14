import pandas as pd
from sqlalchemy import create_engine
import os

# Define the database connection (creates the file if it doesn't exist)
db_file = 'ecom_data.db'
engine = create_engine(f'sqlite:///{db_file}')

# List of files to process (paths are correct here)
files_to_ingest = [
    'data/customers.csv',
    'data/products.csv',
    'data/orders.csv',
    'data/order_items.csv',
    'data/categories.csv'
]

print(f"Starting ingestion into {db_file}...")

for file_name in files_to_ingest:
    # --- START CORRECTED CODE ---
    # 1. Get the basename (just the file name and extension, e.g., 'customers.csv')
    base_file_name = os.path.basename(file_name)
    
    # 2. Get the table name by stripping the extension (e.g., 'customers')
    table_name = os.path.splitext(base_file_name)[0]
    # --- END CORRECTED CODE ---
    
    print(f"Processing {file_name} -> table: {table_name}")

    try:
        # Read CSV into a Pandas DataFrame
        df = pd.read_csv(file_name)

        # Ingest data into SQLite. 'replace' ensures a clean run.
        # This will now use the correct table name ('customers', not 'data/customers')
        df.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"Successfully ingested {len(df)} rows into {table_name}.")

    except FileNotFoundError:
        print(f"ERROR: {file_name} not found.")
    except Exception as e:
        print(f"An error occurred during ingestion of {file_name}: {e}")

print("Ingestion complete!")