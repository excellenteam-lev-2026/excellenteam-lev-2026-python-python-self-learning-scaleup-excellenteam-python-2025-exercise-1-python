import time


def timer(f, *args, **kwargs):
    """
    Measures the execution time of a given function 'f' with its arguments.
    """
    # תיעוד זמן ההתחלה (בשניות)
    start_time = time.time()
    
    # הרצת הפונקציה f עם כל הפרמטרים שהתקבלו
    f(*args, **kwargs)
    
    # תיעוד זמן הסיום
    end_time = time.time()
    
    # החזרת ההפרש- משך זמן הביצוע
    return end_time - start_time


if __name__ == '__main__':
    # בדיקה 1: 
    execution_time = timer(print, "Hello")
    print(f"Time taken for print('Hello'): {execution_time} seconds")

    # בדיקה 2: 
    execution_time = timer("Hi {name}".format, name="Bug")
    print(f"Time taken for format: {execution_time} seconds")


# Output:
# Hello
# Time taken for print('Hello'): 0.0 seconds
# Time taken for format: 0.0 seconds