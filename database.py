import pyodbc

connection=pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=.\\SQL2025;"
    "DATABASE=InventoryManagement;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

cursor=connection.cursor()

cursor.execute("SELECT Name,Price,Stock FROM Products")

rows=cursor.fetchall()

for row in rows:
    print(row)