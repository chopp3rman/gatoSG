import mysql.connector

def get_connection():
    return mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "admin",
    database = "gatodb",
    port = 3306
)



#def get_connection():
    #return mysql.connector.connect(
    #host = "65.99.225.32",
   # user = "siste214_gato_si",
   # password = "ITSON@2026#si",
    #datebase = "siste214_gato_si",
    #port = 3306
#)