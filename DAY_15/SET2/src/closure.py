def create_discounts_wrong(percentages):
    return [lambda fee: fee - fee * p / 100 for p in percentages]


def create_discounts_correct(percentages):
    return [lambda fee, p=p: fee - fee * p / 100 for p in percentages]
