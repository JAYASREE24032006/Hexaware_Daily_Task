import pyodbc
from src.db_connection import get_connection
from src.order_dao import OrderDAO


class OrderService:
    def place_order(self, customer_name, product_id, quantity):
        try:
            order_id = OrderDAO().create(
                customer_name, product_id, quantity
            )
        except pyodbc.Error as e:
            print("Order failed:", e)
            return False
        print("Order placed:", order_id)
        return True

    def get_stock(self, product_id):
        with get_connection() as conn:
            row = conn.cursor().execute(
                "SELECT Stock FROM Products WHERE ProductID = ?", product_id
            ).fetchone()
            return row[0] if row else None
