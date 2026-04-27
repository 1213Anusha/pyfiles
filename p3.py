import mysql.connector

db1 = mysql.connector.connect(
    host="localhost",
    user="root",
    password="system"
)

print(db1)

mycursor = db1.cursor()
mycursor.execute("CREATE DATABASE IF NOT EXISTS mydatabase")
