import pandas as pd
from sqlalchemy import create_engine

def csv_to_sqlite(csv_file):
    df = pd.read_csv(csv_file)

    engine = create_engine("sqlite:///data.db")
    df.to_sql("data", engine, if_exists="replace", index=False)

    return engine, df