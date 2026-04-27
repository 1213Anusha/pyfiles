import mysql.connector
#creating database
mydb= mysql.connector.connect(
    host="localhost",
    user="root",
    password="system"
)
mycursor=mydb.cursor()

mycursor.execute("CREATE DATABASE if not exists mydatabase")

#check if database exits
import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="system"
)

mycursor = mydb.cursor()

mycursor.execute("SHOW DATABASES")

for x in mycursor:
  print(x)

#CREATING table
import mysql.connector
mycursor = mydb.cursor()
mycursor.execute("CREATE TABLE customers (name VARCHAR(255), address VARCHAR(255))")
mydb.commit()