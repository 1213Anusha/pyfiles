import mysql.connector    
from mysql.connector import Error  
import csv

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="system",
    database="employe1"
)
cursor = conn.cursor()
csv_file = r"C:\Users\LENOVO\Downloads\Employe2.csv"

with open(csv_file, newline='', encoding='utf-8', mode='r') as file:
    reader = csv.reader(file)
    next(reader)  # Skip the header row if there is one
    for row in reader:
        sql = "INSERT INTO employe (id, Name, Salary, Dept) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, row)
        print(f"Inserted row :{row}")

conn.commit()
print("CSV data inserted successfully!")
cursor.close()
conn.close()


