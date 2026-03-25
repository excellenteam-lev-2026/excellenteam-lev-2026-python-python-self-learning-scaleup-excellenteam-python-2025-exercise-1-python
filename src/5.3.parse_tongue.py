import os

def parse_tongue():
    words = []

    # נעבור על כל הקבצים בתיקייה
    for file in os.listdir():
        if file.endswith(".txt"):
            with open(file, "r") as f:
                content = f.read()

                # ננקה תווים מיותרים
                content = content.replace("\n", " ")
                parts = content.split()

                for p in parts:
                    clean = p.lower().strip()

                    if clean in ['python', 'isawesome', 'welldone', 'goodjob']:
                        words.append(clean)

    return words


if __name__ == "__main__":
    pass