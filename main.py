import time
import psycopg2

# Database connection
def get_db_connection():

    while True:
        try:
            return psycopg2.connect(
                host="db",
                database="warehouse_db",
                user="admin",
                password="secretpassword"
            )
        except:
            print("Database is starting... waiting 4 seconds.")
            time.sleep(4)

#View Current inventory
def curr_inventory():

    conn - None

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("SELECT sku, name, price, stock_quantity FROM products ORDER BY sku;")
        rows = cur.fetchall()

        print("\n===== Current Inventory =====")
        print(f"{'SKU':<10} {name:<30} ${price:<9} {stock_quantity:<10}")

    except Exception as e:
        print(f"Database Error: {e}")

    finally:
        if conn:
            conn.close()

# Check Sku
def check_stock(sku):

    conn = None

    try:
        conn = get_db_connection
        cur = conn.cursor()

        cur.execute("SELECT stock_quantity FROM products WHERE sku = %s;", (sku))
        row = cur.fetchone()

        return int(row[0]) if row else None

    except Exception as e:
        print(f"Database Error: {e}")
        return None 

    finally:
        if conn:
            conn.close()

