def get_secret_messages(file_path):
    with open(file_path, "rb") as file:
        current_message = ""
        
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
                
            for byte in chunk:
                if 97 <= byte <= 122:
                    current_message += chr(byte)
                elif byte == 33:
                    if len(current_message) >= 5:
                        yield current_message + "!"
                    current_message = ""
                else:
                    current_message = ""

if __name__ == "__main__":
    try:
        for message in get_secret_messages("resources/logo.jpg"):
            print(message)
    except FileNotFoundError:
        pass
