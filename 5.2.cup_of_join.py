def join(*lists, delimiter='-'):
    """
    Joins multiple lists with a delimiter between them.
    """
    if not lists:
        return []
        
    result = []
    for i, lst in enumerate(lists):
        result.extend(lst)
        # מוסיפים מפריד רק אם זו לא הרשימה האחרונה
        if i < len(lists) - 1:
            result.append(delimiter)
            
    return result

if __name__ == '__main__':
    # בדיקה
    print(join([1, 2], [3, 4], delimiter='!')) 
    print(join([1, 2], [8], [9, 5, 6]))
    print(join([1]))
        

# Output:
# [1, 2, '!', 3, 4]
# [1, 2, '-', 8, '-', 9, 5, 6]
# [1]