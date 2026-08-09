def get_recipe_price(prices, optionals=None, **amounts):
    if optionals is None:
        optionals = []
        
    total_price = 0
    for item, amount in amounts.items():
        if item not in optionals and item in prices:
            total_price += (amount / 100) * prices[item]
            
    if total_price == int(total_price):
        return int(total_price)
    return total_price

if __name__ == "__main__":
    print(get_recipe_price({'chocolate': 18, 'milk': 8}, chocolate=200, milk=100))
    print(get_recipe_price({'chocolate': 18, 'milk': 8}, optionals=['milk'], chocolate=300))
    print(get_recipe_price({}))
