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
            print("Database is starting... waiting 2 seconds.")
            time.sleep(2)

#View Current inventory
def curr_inventory():

    conn = None

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("SELECT sku, name, price, stock_quantity FROM products ORDER BY sku;")
        rows = cur.fetchall()

        print("\n===== Current Inventory =====")
        print(f"{'SKU':<10} {'Name':<30} {'Price':<12} {'Stock':<10}")
        print("-" * 65)

        for row in rows:
            sku, name, price, stock_quantity = row
            print(f"{sku:<10} {name:<30} ${price:<10.2f} {stock_quantity:<10}")  

    except Exception as e:
        print(f"Database Error: {e}")

    finally:
        if conn: conn.close()

# Check Sku
def check_stock(sku):

    conn = None

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("SELECT stock_quantity FROM products WHERE sku = %s;", (sku,))
        row = cur.fetchone()

        return int(row[0]) if row else None

    except Exception as e:
        print(f"Database Error: {e}")
        return None 

    finally:
        if conn: conn.close()

# Internal function to update stock quantity 
def _execute_update(sku, amount):
    
    conn = None
    
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute(
            "UPDATE products SET stock_quantity = stock_quantity + %s WHERE sku = %s;",
            (amount, sku)
        )

        conn.commit()

    finally:
        if conn: conn.close()

# Increase stock inventory
def increase_inventory(sku, quantity):

    print(f"Processing Restock for {sku}...")

    current = check_stock(sku)

    if current is None:
        print("Error: The sku is invalid.")
        return False

    _execute_update(sku, quantity)
    print("Stock Inventory Updated Successfully.")
    return True

    
# Decrease stock inventory
def reduce_inventory(sku, quantity): 

    print(f"Processing Sale/Shipment for {sku}...")

    current = check_stock(sku)

    if current is None:
        print("Error: The SKU is invalid.")
        return False

    if current < quantity:
        print(f"Error: Insufficient stock.")
        return False

    _execute_update(sku, -quantity)
    print("Inventory reduced successfully.")
    return True

# Main Menu
def main():
    get_db_connection()
    
    while True:
        print("\n===== Warehouse Inventory System =====")
        print("1. View Current Inventory")
        print("2. Increase Stock Inventory")
        print("3. Decrease Stock Inventory")
        print("4. Exit")   

        choice = input("Choose an option: ")

        if choice == "1":
            curr_inventory()

        elif choice == "2":
            sku = input("Enter product SKU: ").upper()
            
            try:
                quantity = int(input("Enter quantity to add to stock: "))
            except:
                print("Error: Quantity must be a number.")
                continue

            if quantity <= 0: 
                print("Error: Quantity must be a positive number.")
                continue

            increase_inventory(sku, quantity)

        elif choice == "3":
            sku = input("Enter product SKU: ").upper()
            
            try:
                quantity = int(input("Enter quantity to reduce stock: "))
            except:
                print("Error: Quantity must be a number.")
                continue

            if quantity <= 0: 
                print("Error: Quantity must be a positive number.")
                continue

            reduce_inventory(sku, quantity) 

        elif choice == "4": 
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")    

if __name__ == "__main__":
    main()  
            
