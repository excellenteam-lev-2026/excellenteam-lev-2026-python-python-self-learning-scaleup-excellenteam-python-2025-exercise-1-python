import random
import datetime

def main():
    date_str1 = input("הכנס תאריך ראשון (YYYY-MM-DD): ")
    date_str2 = input("הכנס תאריך שני (YYYY-MM-DD): ")

    date1 = datetime.datetime.strptime(date_str1, "%Y-%m-%d")
    date2 = datetime.datetime.strptime(date_str2, "%Y-%m-%d")

    epoch1 = int(date1.timestamp())
    epoch2 = int(date2.timestamp())

    start_epoch = min(epoch1, epoch2)
    end_epoch = max(epoch1, epoch2)

    random_epoch = random.randint(start_epoch, end_epoch)
    random_date = datetime.datetime.fromtimestamp(random_epoch)

    print(random_date.strftime("%Y-%m-%d"))

    if random_date.weekday() == 0:
        print("אין לי ויניגרט!")

if __name__ == "__main__":
    main()
