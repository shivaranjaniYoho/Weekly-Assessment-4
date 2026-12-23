
import sqlite3

# Create a database for storing order details
def create_database():
    conn = sqlite3.connect("data/orders.db")
    cursor = conn.cursor()

    # Create orders table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER,
            status TEXT
        )
    """)

    # Add sample orders
    cursor.execute("""
        INSERT OR IGNORE INTO orders VALUES
        (1042, 2, 'Out for delivery'),
        (1043, 1, 'Shipped'),
        (1044, 3, 'Processing')
    """)

    conn.commit()
    conn.close()

# Run database creation
if __name__ == "__main__":
    create_database()
    print("Order database created successfully!")
