from extract import extract_data
from transform import transform_data
from load import load_to_postgres

def main():
    sales_df, customer_df = extract_data()
    transformed_df = transform_data(sales_df, customer_df)
    load_to_postgres(transformed_df)

if __name__ == "__main__":
    main()