def join(*lists, sep='-'):
    if not lists:
        return None
        
    result = []
    for i in range(len(lists)):
        result.extend(lists[i])
        if i < len(lists) - 1:
            result.append(sep)
            
    return result

if __name__ == "__main__":
    print(join([1, 2], [8], [9, 5, 6], sep='@'))
    print(join([1, 2], [8], [9, 5, 6]))
    print(join([1]))
    print(join())
