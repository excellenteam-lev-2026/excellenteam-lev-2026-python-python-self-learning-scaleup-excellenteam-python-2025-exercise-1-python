def get_recipe_price(prices, optionals=None, **ingredients):
    """
    Calculates the total price of a recipe based on ingredient amounts and prices per 100g.
    """
    total_price = 0
    
    # אם לא הועברה רשימת אופציונליים, נגדיר רשימה ריקה כדי למנוע שגיאות 
    if optionals is None:
        optionals = []

    # עוברים על כל רכיב וכמות שהתקבלו ב-kwargs 
    for name, amount in ingredients.items():
        # בודקים אם הרכיב נמצא ברשימת ה'אופציונליים' - אם כן, נתעלם ממנו
        if name in optionals:
            continue
        
        # בודקים אם יש מחיר עבור הרכיב במילון המחירים
        if name in prices:
            # חישוב: (כמות בגרמים / 100) * מחיר ל-100 גרם
            item_price = (amount / 100) * prices[name]
            total_price += item_price
            
    return int(total_price)


if __name__ == '__main__':
    # בדיקה 1: צפוי 44
    print(get_recipe_price({'chocolate': 18, 'milk': 8}, chocolate=200, milk=100))
    
    # בדיקה 2: צפוי 54
    print(get_recipe_price({'chocolate': 18, 'milk': 8}, optionals=['milk'], chocolate=300))
    
    # בדיקה 3: צפוי 0
    print(get_recipe_price({}))


# Output:
# 44    
# 54
# 0