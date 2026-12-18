from src.db_connection import get_connection


class OrderDAO:
    def create(self, customer_name, product_id, quantity):
        with get_connection(autocommit=True) as conn:
            row = conn.cursor().execute(
                "EXEC dbo.usp_PlaceOrder ?, ?, ?",
                (customer_name, product_id, quantity)
            ).fetchone()
            return row[0]

    def get_by_id(self, order_id):
        with get_connection() as conn:
            row = conn.cursor().execute(
                "SELECT * FROM Orders WHERE OrderID = ?", order_id
            ).fetchone()
            return row

    def update_status(self, order_id, status):
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE Orders SET Status = ? WHERE OrderID = ?",
                           status, order_id)
            return cursor.rowcount

    def delete(self, order_id):
        with get_connection() as conn:
            cursor = conn.cursor()
            row = cursor.execute(
                "SELECT ProductID, Quantity FROM Orders "
                "WITH (UPDLOCK, HOLDLOCK) WHERE OrderID = ?", order_id
            ).fetchone()
            if row is None:
                return 0
            cursor.execute("DELETE FROM Orders WHERE OrderID = ?", order_id)
            cursor.execute("UPDATE Products SET Stock = Stock + ? "
                           "WHERE ProductID = ?", row[1], row[0])
            return 1

    def list(self):
        with get_connection() as conn:
            return conn.cursor().execute(
                "SELECT * FROM Orders ORDER BY OrderID"
            ).fetchall()
