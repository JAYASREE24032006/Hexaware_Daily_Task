from src.sales_reader import read_sales
from src.analytics import (
    revenue_per_category, top_customers, partition_orders, monthly_sales,
    repeat_customers, average_basket, average_using_mean, region_city_count
)
from src.comparison import using_comprehension, using_loop


def main():
    print("SET 3 - SALES ANALYTICS")
    sales = read_sales("data/sales.csv")
    print("Valid sales records:", len(sales))
    print(f"Total revenue: {sum(s['revenue'] for s in sales):,.2f}")
    print("ID    CUSTOMER       REVENUE")
    for order in sales:
        print(f"{order['order_id']:<5} {order['customer']:<12}"
              f"{order['revenue']:>10,.2f}")

    print("\nREVENUE PER CATEGORY")
    for category, revenue in revenue_per_category(sales).items():
        print(f"{category}: {revenue:,.2f}")
    print("\nTOP 3 CUSTOMERS")
    for customer, amount in top_customers(sales, 3):
        print(f"{customer}: {amount:,.2f}")

    high, low = partition_orders(sales, 2000)
    print("\nHIGH AND LOW VALUE ORDERS")
    print("High:", [o["order_id"] for o in high], "Count:", len(high))
    print("Low: ", [o["order_id"] for o in low], "Count:", len(low))

    print("\nMONTHLY SALES")
    for month, total in monthly_sales(sales).items():
        print(f"{month}: {total:,.2f}")
    print("\nREPEAT CUSTOMERS")
    for customer, count in repeat_customers(sales).items():
        print(f"{customer}: {count}")

    print("\nAVERAGE ORDER VALUE")
    print(f"Manual average: {average_basket(sales):,.2f}")
    print(f"statistics.mean: {average_using_mean(sales):,.2f}")
    print("\nREGION AND CITY WISE ORDERS")
    for region, cities in region_city_count(sales).items():
        for city, count in cities.items():
            print(f"{region} - {city}: {count}")

    print("\nDISCOUNT COMPARISON")
    a = using_comprehension(sales)
    b = using_loop(sales)
    print("ID    ORIGINAL     DISCOUNTED")
    for order, final in zip(sales, b):
        print(f"{order['order_id']:<5} {order['revenue']:>10,.2f}"
              f" {final:>12,.2f}")
    print("Both results equal:", a == b)
    print(f"Total after discounts: {sum(b):,.2f}")


if __name__ == "__main__":
    main()
