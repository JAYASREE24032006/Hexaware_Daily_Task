from collections import Counter, defaultdict
from itertools import groupby
from statistics import mean


def revenue_per_category(sales):
    totals = defaultdict(float)
    for order in sales:
        totals[order["category"]] += order["revenue"]
    return dict(sorted(totals.items()))


def top_customers(sales, n):
    totals = Counter()
    for order in sales:
        totals[order["customer"]] += order["revenue"]
    return sorted(totals.items(), key=lambda x: (-x[1], x[0]))[:n]


def partition_orders(sales, limit):
    high = [order for order in sales if order["revenue"] >= limit]
    low = [order for order in sales if order["revenue"] < limit]
    return high, low


def monthly_sales(sales):
    month = lambda order: order["date"][:7]
    ordered = sorted(sales, key=month)
    return {key: sum(order["revenue"] for order in group)
            for key, group in groupby(ordered, key=month)}


def repeat_customers(sales):
    counts = Counter(order["customer"] for order in sales)
    return {customer: count for customer, count in sorted(counts.items())
            if count > 1}


def average_basket(sales):
    total = sum(order["revenue"] for order in sales)
    return total / len(sales) if sales else 0


def average_using_mean(sales):
    return mean(order["revenue"] for order in sales) if sales else 0


def region_city_count(sales):
    result = defaultdict(Counter)
    for order in sales:
        result[order["region"]][order["city"]] += 1
    return {region: dict(sorted(cities.items()))
            for region, cities in sorted(result.items())}
