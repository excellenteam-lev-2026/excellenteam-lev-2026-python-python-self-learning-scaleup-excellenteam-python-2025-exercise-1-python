from PIL import Image


def remember_remember(img_path):
    # פותחים את התמונה
    img = Image.open(img_path)
    pixels = list(img.getdata())

    bits = []

    # ניקח את הביט האחרון מכל ערוץ צבע
    for pixel in pixels:
        for value in pixel[:3]:
            bits.append(str(value & 1))

    chars = []

    # כל 8 ביטים נהפוך לתו
    for i in range(0, len(bits), 8):
        byte = bits[i:i + 8]

        if len(byte) < 8:
            break

        num = int("".join(byte), 2)

        # הרבה פעמים שמים 0 בסוף כדי לסמן "נגמר"
        if num == 0:
            break

        chars.append(chr(num))

    message = "".join(chars)
    return message


if __name__ == "__main__":
    pass