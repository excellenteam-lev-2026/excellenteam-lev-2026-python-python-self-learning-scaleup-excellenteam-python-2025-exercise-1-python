def interleave(*iterables):
    # אם לא שלחו כלום, פשוט אין מה לעשות
    if len(iterables) == 0:
        return []

    # נהפוך כל iterable לאיטרטור כדי שנוכל להתקדם עליו אחד אחד
    iterators = []
    for item in iterables:
        iterators.append(iter(item))

    result = []

    # ממשיכים כל עוד לפחות אחד מהם עדיין לא נגמר
    while len(iterators) > 0:
        new_iterators = []

        for it in iterators:
            try:
                result.append(next(it))
                new_iterators.append(it)
            except StopIteration:
                # האיטרטור הזה נגמר, אז לא נשמור אותו לסיבוב הבא
                pass

        iterators = new_iterators

    return result


def generator_interleave(*iterables):
    # אותו רעיון, רק עם yield
    if len(iterables) == 0:
        return

    iterators = []
    for item in iterables:
        iterators.append(iter(item))

    while len(iterators) > 0:
        new_iterators = []

        for it in iterators:
            try:
                value = next(it)
                yield value
                new_iterators.append(it)
            except StopIteration:
                pass

        iterators = new_iterators


if __name__ == "__main__":
    pass