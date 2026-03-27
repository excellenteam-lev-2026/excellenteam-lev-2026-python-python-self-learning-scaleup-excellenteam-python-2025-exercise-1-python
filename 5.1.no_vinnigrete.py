import datetime
import random


def no_vinnigrete():
    """
    Receives two dates from the user, picks a random date between them,
    and checks if it falls on a Monday.
    """

    print("Note: Please enter dates after 1970-01-01 due to OS Epoch limitations.")
    # קליטת קלט מהמשתמש בפורמט YYYY-MM-DD
    date_str1 = input("Enter first date (YYYY-MM-DD): ")
    date_str2 = input("Enter second date (YYYY-MM-DD): ")

    # המרה של המחרוזות לאובייקטים של datetime
    d1 = datetime.datetime.strptime(date_str1, '%Y-%m-%d')
    d2 = datetime.datetime.strptime(date_str2, '%Y-%m-%d')

    # מציאת התאריך המוקדם והמאוחר, למקרה שהמשתמש הפך ביניהם
    start_date = min(d1, d2)
    end_date = max(d1, d2)

    # EPOCH : הפיכת התאריכים לשניות
    start_timestamp = int(start_date.timestamp())
    end_timestamp = int(end_date.timestamp())

    # הגרלת מספר שניות אקראי
    random_timestamp = random.randint(start_timestamp, end_timestamp)

    # הפיכה חזרה של השניות האקראיות לתאריך
    random_date = datetime.datetime.fromtimestamp(random_timestamp)

    # הדפסת התאריך שהוגרל
    print(f"The random date is: {random_date.strftime('%Y-%m-%d')}")

    # בדיקה אם התאריך הוא יום שני (Monday = 0 ב-weekday)
    if random_date.weekday() == 0:
        print("אין לי ויניגרט!")


if __name__ == '__main__':
    no_vinnigrete()


# Output:
# Note: Please enter dates after 1970-01-01 due to OS Epoch limitations.
# Enter first date (YYYY-MM-DD): 2000-05-14
# Enter second date (YYYY-MM-DD): 1990-01-01
# The random date is: 1995-08-24
