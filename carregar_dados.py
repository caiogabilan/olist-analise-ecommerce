import duckdb
from pathlib import Path

con = duckdb.connect("olist.duckdb")

for csv in Path("data").glob("*.csv"):
    nome = csv.stem.replace("olist_", "").replace("_dataset", "")
    con.execute(f"""
        CREATE OR REPLACE TABLE {nome} AS
        SELECT * FROM read_csv_auto('{csv.as_posix()}')
    """)
    qtd = con.execute(f"SELECT COUNT(*) FROM {nome}").fetchone()[0]
    print(f"{nome}: {qtd} linhas")

con.close()