import time

def running_2000(func, *args, **kwargs):
    # לוקחים זמן לפני
    start = time.time()

    # מריצים את הפונקציה עם מה שקיבלנו
    func(*args, **kwargs)

    # זמן אחרי
    end = time.time()

    # ההפרש זה כמה זמן לקח
    duration = end - start

    return duration


if __name__ == "__main__":
    pass