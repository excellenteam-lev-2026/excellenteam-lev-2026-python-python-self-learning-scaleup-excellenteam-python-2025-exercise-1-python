from PIL import Image

def decrypt_message(image_path):
    try:
        img = Image.open(image_path).convert('RGB')
        width, height = img.size
        message = ""
        
        for x in range(width):
            for y in range(height):
                if img.getpixel((x, y)) == (0, 0, 0):
                    message += chr(y)
                    break
                    
        return message
    except FileNotFoundError:
        return ""

if __name__ == "__main__":
    print(decrypt_message("resources/code.png"))
