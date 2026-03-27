def find_hidden_messages(file_path):
    """
    Reads a binary file in chunks and extracts hidden messages:
    at least 5 lowercase English letters followed by an exclamation mark.
    """
    messages = []
    current_message = ""
    
    # פתיחת הקובץ לקריאה בינארית 
    with open(file_path, 'rb') as f:
        # קריאה מדורגת - כל פעם 1024 בייטים כדי לא להעמיס על הזיכרון 
        while True:
            chunk = f.read(1024)
            if not chunk:
                break
            
            for byte in chunk:
                # המרה של הבייט לתו (char)
                char = chr(byte)
                
                # בדיקה אם התו הוא אות קטנה באנגלית 
                if char.islower():
                    current_message += char
                # בדיקה אם הגענו לסימן קריאה המסיים
                elif char == '!':
                    if len(current_message) >= 5:
                        messages.append(current_message)
                    current_message = ""
                else:
                    # כל תו אחר קוטע את הרצף
                    current_message = ""
                    
    return messages


if __name__ == '__main__':

    path = "resources/logo.jpg"
    try:
        secret_messages = find_hidden_messages(path)
        print(f"The hidden messages are: {secret_messages}")
    except FileNotFoundError:
        print(f"File not found at {path}. Please make sure the 'resources' folder exists.")


# Output:
# The hidden messages are: ['python', 'isawesome', 'welldone', 'goodjob']