def group_by(func, iterable):
    result = {}
    for item in iterable:
        result.setdefault(func(item), []).append(item)
    return result

if __name__ == "__main__":
    print(group_by(len, ["hi", "bye", "yo", "try"]))
