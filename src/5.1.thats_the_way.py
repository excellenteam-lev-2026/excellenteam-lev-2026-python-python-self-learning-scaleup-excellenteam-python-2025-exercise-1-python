import os

def thats_the_way(path: str) -> list:
    """
    Finds files starting with 'deep' in a given directory.

    :param path: The path to the directory to search in.
    :return: A list of filenames that start with 'deep'.
    """
    list_of_files = os.listdir(path)
    deep_files = [file for file in list_of_files if file.startswith("deep") and os.path.isfile(os.path.join(path, file))]
    return deep_files

if __name__ == '__main__':
    path_to_check = "." 
    result = thats_the_way(path_to_check)
    print(f"files: {result}")