def group_by(func, items):
    # אם הרשימה ריקה אין מה לעשות
    if not items:
        return {}

    result = {}

    # עוברים על כל האיברים
    for item in items:
        key = func(item)  # מחשבים לפי מה לקבץ

        # אם זו פעם ראשונה שהמפתח הזה מופיע
        if key not in result:
            result[key] = []

        # מוסיפים את האיבר לקבוצה שלו
        result[key].append(item)

    return result


if __name__ == "__main__":
    pass