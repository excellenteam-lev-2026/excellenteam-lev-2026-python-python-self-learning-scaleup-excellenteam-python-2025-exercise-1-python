from PIL import Image


def get_hidden_message(image_path):
    """
    Decodes a hidden message from an image where each column has one black pixel.
    The row number of the black pixel corresponds to the character's ASCII value.
    """
    # פתיחת התמונה בעזרת ספריית PIL 
    img = Image.open(image_path)
    img = img.convert('RGB')
    width, height = img.size
    
    # טעינת נתוני הפיקסלים לגישה מהירה
    pixels = img.load()
    
    message = ""
    
    # עוברים על התמונה משמאל לימין 
    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            
            # בדיקה אם הפיקסל כהה מספיק כדי להיחשב שחור
            if r < 10 and g < 10 and b < 10:
                message += chr(y)
                break
                
    return message


if __name__ == '__main__':
    image_path = "resources/code.png"
    try:
        decoded_text = get_hidden_message(image_path)
        print(f"The terrorist's message is: {decoded_text}")
    except FileNotFoundError:
        print(f"Error: Could not find the file at {image_path}")


# Output:
# The terrorist's message is: Place gunpowder beneath the House of Lords. 11/05/1605