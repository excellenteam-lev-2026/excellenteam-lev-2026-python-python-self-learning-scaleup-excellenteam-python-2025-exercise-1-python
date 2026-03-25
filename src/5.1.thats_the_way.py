import os

def thats_the_way(directory):
    files = os.listdir(directory)
    result = []

    for f in files:
        if len(f) >= 4:
            if f[0] == 'd':
                if f.startswith("deep"):
                    result.append(f)

    return result


if __name__ == "__main__":
    pass