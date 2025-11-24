import os

def find_file(filename, search_path="/"):
    matches = []
    for root, dirs, files in os.walk(search_path):
        if filename in files:
            matches.append(os.path.join(root, filename))
    return matches

if __name__ == "__main__":
    filename = input("Enter the file name you want to find: ")

    search_path = "/"

    print(f"\nSearching for '{filename}'...\n")

    results = find_file(filename, search_path)

    if results:
        print("File found at:")
        for path in results:
            print(path)
    else:
        print("No file with that name was found.")


