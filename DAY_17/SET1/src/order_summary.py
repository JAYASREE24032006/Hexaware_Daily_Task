from src.db_connection import get_connection


class OrderSummary:
    def fetch(self, size=None):
        with get_connection() as conn:
            cursor = conn.cursor().execute(
                "SELECT * FROM vw_order_summary ORDER BY OrderID"
            )
            if size == 1:
                return cursor.fetchone()
            if size is None:
                return cursor.fetchall()
            return cursor.fetchmany(size)

    def fetch_one(self):
        return self.fetch(1)

    def fetch_many(self, size):
        if size < 1:
            return []
        with get_connection() as conn:
            return conn.cursor().execute(
                "SELECT * FROM vw_order_summary ORDER BY OrderID"
            ).fetchmany(size)

    def fetch_all(self):
        return self.fetch()
