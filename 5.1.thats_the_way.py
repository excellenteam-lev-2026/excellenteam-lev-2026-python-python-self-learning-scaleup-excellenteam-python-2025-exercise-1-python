import os

def thats_the_way(folder_path):
    """
    Returns a list of files in the given folder that start with the prefix 'deep'.
    """
    deep_files = []
    
    # עוברים על כל השמות שנמצאים בתוך התיקייה
    for file_name in os.listdir(folder_path):
        # בודקים אם הקובץ מתחיל ב-"deep"
        if file_name.startswith("deep"):
            # מוודאים שזה קובץ ולא תיקייה 
            if os.path.isfile(os.path.join(folder_path, file_name)):
                deep_files.append(file_name)
                
    return deep_files


if __name__ == '__main__':
    # בדיקה על תיקיית images 
    path = "images"
    if os.path.exists(path):
        result = thats_the_way(path)
        print(f"Files found: {result}")
    else:
        print(f"Path '{path}' not found. Please make sure the folder exists.")


# Output:
# Files found: ['deep_learning.png.bmp', 'deep_sea.txt.txt']