import sqlite3
import pandas as pd

# Task 5: Read Data into DataFrame

# Connect to a new SQLite database
with  sqlite3.connect("../db/lesson.db") as conn: 

    sql_statement = """
    SELECT line_item_id, quantity, line_items.product_id, product_name, price
    FROM line_items 
    JOIN products
    ON line_items.product_id = products.product_id
    """
    
    # Read data into a DataFrame
    df = pd.read_sql_query(sql_statement, conn)
    print(df.head())
    
    df['total'] = df['quantity'] * df['price']
    print(df.head())

    #Group and aggregate data
    df_summary = df.groupby('product_id').agg({
        'line_item_id':'count',
        'total':'sum',
        'product_name':'first'
    }).reset_index()

    print(df_summary.head())

    # Sort by product name
    df_summary = df_summary.sort_values(by='product_name')

    # Export to CSV
    df_summary.to_csv('order_summary.csv', index=False)


conn.close()