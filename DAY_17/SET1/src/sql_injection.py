from src.db_connection import get_connection


class SQLInjectionDemo:
    def unsafe_query(self, customer_name):
        return ("SELECT * FROM Orders WHERE CustomerName = "
                f"'{customer_name}'")

    def safe_search(self, customer_name):
        with get_connection() as conn:
            return conn.cursor().execute(
                "SELECT * FROM Orders WHERE CustomerName = ?",
                customer_name
            ).fetchall()
