def group_by(f, iterable):
    """
    Groups elements from an iterable into a dictionary based on the result 
    of applying function 'f' to each element.
    """
    result_dict = {}
    
    for item in iterable:
        # מחשבים את המפתח על ידי הפעלת הפונקציה f על האיבר הנוכחי 
        key = f(item)
        
        # אם המפתח עדיין לא קיים במילון, נפתח עבורו רשימה חדשה 
        if key not in result_dict:
            result_dict[key] = []
            
        # מוסיפים את האיבר המקורי לרשימה המשויכת למפתח שלו 
        result_dict[key].append(item)
        
    return result_dict


if __name__ == '__main__':
    # בדיקה:
    test_list = ["hi", "bye", "yo", "try"]
    result = group_by(len, test_list)
    
    print(f"Grouping by length: {result}")
 

# Output:
# Grouping by length: {2: ['hi', 'yo'], 3: ['bye', 'try']}