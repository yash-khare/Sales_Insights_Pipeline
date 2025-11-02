import pandas as pd

def transform_data(sales_df, customer_df):

    sales_df = sales_df.drop_duplicates()
    
    sales_df.fillna({'quantity':0, 'price':0}, inplace=True)
    
    sales_df['total_sales'] = sales_df['quantity'] * sales_df['price']
    
    sales_df['order_date'] = pd.to_datetime(sales_df['order_date'], errors='coerce')
    
    df = sales_df.merge(customer_df, on='customer_id', how='left')
    
    print(f"Transformed data rows: {df.shape[0]}")
    return df