import os
import pandas as pd
from sqlalchemy import create_engine

# Conexão com o Postgres (mesmos dados que você usou no dbt)
engine = create_engine("postgresql://postgres:postgres@localhost:5432/postgres")

# Pasta onde estão os CSVs
raw_folder = "data/raw"

# Carrega cada CSV como uma tabela no schema "raw"
for filename in os.listdir(raw_folder):
    if filename.endswith(".csv"):
        table_name = filename.replace(".csv", "").replace("olist_", "").replace("_dataset", "")
        filepath = os.path.join(raw_folder, filename)

        print(f"Carregando {filename} -> tabela raw.{table_name}")

        df = pd.read_csv(filepath)
        df.to_sql(
            table_name,
            engine,
            schema="raw",
            if_exists="replace",
            index=False
        )

print("Carga concluída!")