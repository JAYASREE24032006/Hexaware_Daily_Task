def calculate_fees_procedural(fees):
    result = []
    for fee in fees:
        if fee >= 25000:
            result.append(fee * 0.90)
        else:
            result.append(fee)
    return result


def calculate_fees_lambda(fees):
    return list(map(lambda fee: fee * 0.90 if fee >= 25000 else fee,
                    fees))


def calculate_fees_comprehension(fees):
    return [fee * 0.90 if fee >= 25000 else fee for fee in fees]
