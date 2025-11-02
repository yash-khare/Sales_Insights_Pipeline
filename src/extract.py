import pandas as pd
import os

def extract_data():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    sales_path = os.path.join(base_dir, "data", "sales_data.csv")
    customer_path = os.path.join(base_dir, "data", "customer_data.csv")
    
    sales_df = pd.read_csv(sales_path)
    customer_df = pd.read_csv(customer_path)
    
    print(f"Sales rows: {sales_df.shape[0]}, Customers rows: {customer_df.shape[0]}")
    return sales_df, customer_df