def interleave(*iterables):
    """
    Returns a list of elements interleaved from one or more iterables.
    """
    result = []
    # נבדוק מה אורך האיטרבל הקצר ביותר כדי לדעת מתי לעצור
    min_length = min(len(it) for it in iterables)
    
    for i in range(min_length):
        for it in iterables:
            result.append(it[i])
            
    return result


def generator_interleaves(*iterables):
    """
    A generator version of interleave that yields elements one by one.
    """
    min_length = min(len(it) for it in iterables)
    
    for i in range(min_length):
        for it in iterables:
            yield it[i]


if __name__ == '__main__':
    # בדיקת הגרסה הרגילה
    test_result = interleave('abc', [1, 2, 3], ('!', '@', '#'))
    print(f"List version: {test_result}")

    # בדיקת גרסת הגנרטור
    gen = generator_interleaves('abc', [1, 2, 3], ('!', '@', '#'))
    print(f"Generator version: {list(gen)}")


# Output:
# List version: ['a', 1, '!', 'b', 2, '@', 'c', 3, '#']
# Generator version: ['a', 1, '!', 'b', 2, '@', 'c', 3, '#']