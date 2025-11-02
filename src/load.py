from sqlalchemy import create_engine

def load_to_postgres(df):
    user = "postgres"
    password = "DB%40123"   
    host = "localhost"
    port = "5433"
    database = "sales_insights"

    engine = create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}")
    df.to_sql("sales_table", con=engine, if_exists="replace", index=False)
    print("Loaded to PostgreSQL successfully!")