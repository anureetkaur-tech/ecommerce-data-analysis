import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="anureet715",   # put your MySQL password if any
        database="E_COMMERCE"
    )