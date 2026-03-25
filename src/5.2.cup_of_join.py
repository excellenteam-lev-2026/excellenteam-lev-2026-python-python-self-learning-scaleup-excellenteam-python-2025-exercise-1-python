def cup_of_join(*lists, sep=None):
    result = []

    for lst in lists:
        for item in lst:
            result.append(item)

        if sep is not None:
            result.append(sep)

    return result


if __name__ == "__main__":
    pass