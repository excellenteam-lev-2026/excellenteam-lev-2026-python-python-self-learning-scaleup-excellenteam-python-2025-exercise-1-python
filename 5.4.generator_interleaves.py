def add_inventory(inventory, **kwargs):
    for item, amount in kwargs.items():
        inventory[item] = inventory.get(item, 0) + amount
    return inventory

if __name__ == "__main__":
    print(add_inventory({'cheese': 2, 'milk': 1}, cheese=3, chocolate=5))
    print(add_inventory({'refrigerator': 7, 'goat': 1}, honey=2))
