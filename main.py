 import time
 import psycopg2

 # Database connection
 def connect_to_database():
    while True:
        try:
        connection = psycopg2.connect(
            host="db",
            database="warehouse_db",
            user="admin",
            password="secretpassword"
        )
        return connection
       except:
        print("Database is starting... waiting 4 seconds.")
        time.sleep(4)
        
             