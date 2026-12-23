
import sqlite3

# Sample customer information
customers = {
    1: {
        "customer_id": 1,
        "name": "Rahul",
        "plan": "Basic"
    },
    2: {
        "customer_id": 2,
        "name": "Priya",
        "plan": "Premium"
    },
    3: {
        "customer_id": 3,
        "name": "Arun",
        "plan": "Standard"
    }
}


# Tool 1: Get customer information
def get_customer(customer_id):
    customer = customers.get(customer_id)

    if customer:
        return customer

    return {
        "error": f"Customer {customer_id} not found"
    }


# Tool 2: Get order status
def get_order_status(order_id):
    conn = sqlite3.connect("data/orders.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT order_id, customer_id, status FROM orders WHERE order_id = ?",
        (order_id,)
    )

    order = cursor.fetchone()
    conn.close()

    if order:
        return {
            "order_id": order[0],
            "customer_id": order[1],
            "status": order[2]
        }

    return {
        "error": f"Order {order_id} not found"
    }
