from src.discount_rule import DiscountRule
from src.discountservice import apply_discounts
from src.fees_structure import (
    calculate_fees_procedural, calculate_fees_lambda,
    calculate_fees_comprehension
)
from src.dis_operations import (
    sort_fees, calculate_discounted_fees, create_discount_rules,
    create_dispatch, execute_discount
)
from src.closure import create_discounts_wrong, create_discounts_correct


def main():
    fee = 50000
    rules = [
        DiscountRule("Early-bird", 10),
        DiscountRule("Sibling", 5),
        DiscountRule("Scholarship", 20)
    ]
    early_bird, sibling, scholarship = rules
    print("SET 2 - FEE DISCOUNT ENGINE")
    print(f"Original fee: {fee:,.2f}")
    print("INDIVIDUAL DISCOUNTS")
    for rule in rules:
        print(f"{rule.name:<12}: {rule(fee):,.2f}")

    print("\nCHAINED DISCOUNTS")
    final = apply_discounts(fee, rules)
    print(f"Final fee: {final:,.2f}")
    print(f"Savings: {fee - final:,.2f}")

    print("\nTHREE PROGRAMMING APPROACHES")
    fees = [10000, 25000, 50000, 15000, 30000]
    a = calculate_fees_procedural(fees)
    b = calculate_fees_lambda(fees)
    c = calculate_fees_comprehension(fees)
    print("Original:", fees)
    print("Procedural:", a)
    print("Lambda:", b)
    print("Comprehension:", c)
    print("All results equal:", a == b == c)

    print("\nBOUND AND CONSTRUCTOR REFERENCES")
    fees = [50000, 10000, 30000, 25000]
    print("Original:", fees)
    print("Sorted:", sort_fees(fees, early_bird))
    print("Discounted:", calculate_discounted_fees(fees, early_bird))
    names = ["Early-bird", "Sibling", "Scholarship"]
    percentages = [10, 5, 20]
    for rule in create_discount_rules(names, percentages):
        print(f"{rule.name}: {rule.percentage}%")

    print("\nDICTIONARY DISPATCH")
    dispatch = create_dispatch(early_bird, sibling, scholarship)
    for key in ("early_bird", "sibling", "scholarship", "sports"):
        print(f"{key:<12}: {execute_discount(dispatch, key, fee):,.2f}")

    print("\nLATE BINDING CLOSURE")
    wrong = create_discounts_wrong(percentages)
    correct = create_discounts_correct(percentages)
    print("Before fixing:", [f(fee) for f in wrong])
    print("After fixing: ", [f(fee) for f in correct])


if __name__ == "__main__":
    main()
