import re

def long_cat_is_long(text):
    # נשתמש ברגקס כדי לשלוף רק מילים (בלי סימנים כמו . , וכו')
    words = re.findall(r"[a-zA-Z]+", text)

    result = {}

    for w in words:
        word = w.lower()  # נוריד לאותיות קטנות כדי לא לקבל כפילויות

        # אם כבר שמנו את המילה – אין צורך שוב
        if word not in result:
            result[word] = len(word)

    return result


if __name__ == "__main__":
    pass