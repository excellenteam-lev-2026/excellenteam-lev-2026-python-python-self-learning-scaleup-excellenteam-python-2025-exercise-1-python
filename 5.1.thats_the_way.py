import os

def get_deep_files(folder_path):
    deep_files = []
    
    if not os.path.exists(folder_path):
        return deep_files
        
    for filename in os.listdir(folder_path):
        if filename.startswith("deep"):
            full_path = os.path.join(folder_path, filename)
            if os.path.isfile(full_path):
                deep_files.append(filename)
                
    return deep_files

if __name__ == "__main__":
    test_folder = "images"
    if not os.path.exists(test_folder):
        os.makedirs(test_folder)
        
    test_files = ["deep_learning.png", "deep_sea.jpg", "regular_image.png"]
    
    for f in test_files:
        with open(os.path.join(test_folder, f), "w") as file:
            file.write("test data")
            
    result = get_deep_files(test_folder)
    
    print(result)
    
    if len(result) == 2:
        print("Success: 2 files found.")
    else:
        print("Failed.")
