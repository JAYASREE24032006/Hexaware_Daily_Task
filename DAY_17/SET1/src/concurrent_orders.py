from concurrent.futures import ThreadPoolExecutor
import pyodbc
from src.order_dao import OrderDAO


class ConcurrentOrders:
    def place_order(self, customer_id):
        try:
            OrderDAO().create(f"Customer_{customer_id}", 101, 1)
            return True
        except pyodbc.Error:
            return False

    def run_concurrent_orders(self):
        with ThreadPoolExecutor(max_workers=5) as pool:
            results = list(pool.map(self.place_order, range(1, 21)))
        print("Total requests:", len(results))
        print("Successful:", sum(results))
        print("Failed:", len(results) - sum(results))
        return results
