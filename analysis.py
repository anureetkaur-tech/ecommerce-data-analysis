import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="anureet715",
    database="E_COMMERCE"
)

query = """
SELECT o.ORDER_ID, o.ORDER_DATE, p.PRODUCT_NAME, p.PRICE, od.QUANTITY,
(p.PRICE * od.QUANTITY) AS TOTAL
FROM ORDERS o
JOIN ORDER_DETAILS od ON o.ORDER_ID = od.ORDER_ID
JOIN PRODUCTS p ON od.PRODUCT_ID = p.PRODUCT_ID
"""

df = pd.read_sql(query, conn)

print(df.head())
# Total revenue
total_revenue = df['TOTAL'].sum()
print("Total Revenue:", total_revenue)

# Top selling product
top_product = df.groupby('PRODUCT_NAME')['QUANTITY'].sum().idxmax()
print("Top Product:", top_product)

import matplotlib.pyplot as plt

# Sales per product
product_sales = df.groupby('PRODUCT_NAME')['QUANTITY'].sum()

product_sales.plot(kind='bar')
plt.title("Product Sales")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.show()

df['ORDER_DATE'] = pd.to_datetime(df['ORDER_DATE'])

monthly_sales = df.groupby(df['ORDER_DATE'].dt.month)['TOTAL'].sum()

monthly_sales.plot(kind='line')
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()