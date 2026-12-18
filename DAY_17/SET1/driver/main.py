from src.order_dao import OrderDAO
from src.order_service import OrderService
from src.order_summary import OrderSummary
from src.sql_injection import SQLInjectionDemo
from src.concurrent_orders import ConcurrentOrders


def main():
    print("SET 1 - ORDER MANAGEMENT")
    dao = OrderDAO()
    ids = [dao.create(name, product, qty) for name, product, qty in [
        ("Arun", 101, 2), ("Kumar", 102, 5),
        ("Priya", 103, 3), ("Ravi", 102, 9)
    ]]
    print("Created orders:", ids)
    print("Order by ID:", tuple(dao.get_by_id(ids[0])[:5]))
    print("Updated:", dao.update_status(ids[0], "Completed"))
    print("All orders:")
    for row in dao.list():
        print(tuple(row[:5]))
    print("Deleted:", dao.delete(ids[1]))
    print("Remaining IDs:", [row[0] for row in dao.list()])

    print("\nTRANSACTION AND STOCK VALIDATION")
    service = OrderService()
    print("Stock before:", service.get_stock(101))
    service.place_order("Arun", 101, 5)
    print("Stock after successful order:", service.get_stock(101))
    service.place_order("Kumar", 101, 1000)
    print("Stock after failed order:", service.get_stock(101))
    service.place_order("Ravi", 999, 2)
    service.place_order("Arun", 101, 0)

    print("\nPARAMETERIZED QUERY")
    demo = SQLInjectionDemo()
    print("Unsafe query example (not executed):")
    print(demo.unsafe_query("O'Neil"))
    print("Safe Arun matches:", len(demo.safe_search("Arun")))
    print("Safe apostrophe input:", len(demo.safe_search("O'Neil")))

    print("\nFETCH METHODS")
    summary = OrderSummary()
    print("fetchone:", tuple(summary.fetch_one()[:6]))
    print("fetchmany(3):", len(summary.fetch_many(3)))
    print("fetchall:", len(summary.fetch_all()))

    print("\nCONCURRENT ORDERS")
    print("Stock before:", service.get_stock(101))
    ConcurrentOrders().run_concurrent_orders()
    print("Remaining stock:", service.get_stock(101))


if __name__ == "__main__":
    main()
