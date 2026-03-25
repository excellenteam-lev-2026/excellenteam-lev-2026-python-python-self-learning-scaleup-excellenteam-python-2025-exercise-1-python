def piece_of_cake(prices, optionals, **kwargs):
    total = 0

    for item in kwargs:
        if item in optionals:
            continue

        if item in prices:
            total += (prices[item] / 100) * kwargs[item]

    return float(total)


if __name__ == "__main__":
    pass