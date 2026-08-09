def interleave(*iterables):
    return [item for tup in zip(*iterables) for item in tup]

def interleave_generator(*iterables):
    for tup in zip(*iterables):
        yield from tup

if __name__ == "__main__":
    print(interleave('abc', [1, 2, 3], ('!', '@', '#')))
    print(list(interleave_generator('abc', [1, 2, 3], ('!', '@', '#'))))
