import os
import shutil
import sys

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Code": [".py", ".js", ".html", ".css"],
    "Archives": [".zip", ".rar"]
}

def get_files_in_folder(folder_path):
    all_items = os.listdir(folder_path)
    files = []

    for item in all_items:
        full_path = os.path.join(folder_path, item)
        if os.path.isfile(full_path):
            files.append(item)

    return files

# Categorize files based on extension
def get_category(file_name):
    _, ext = os.path.splitext(file_name)
    ext = ext.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category

    return "Others"

# Move file safely without overwriting
def move_file(folder_path, file_name, category):
    source_path = os.path.join(folder_path, file_name)
    target_folder = os.path.join(folder_path, category)

    if not os.path.exists(target_folder):
        os.mkdir(target_folder)

    target_path = os.path.join(target_folder, file_name)

    base, ext = os.path.splitext(file_name)
    counter = 1

    while os.path.exists(target_path):
        new_name = f"{base}({counter}){ext}"
        target_path = os.path.join(target_folder, new_name)
        counter += 1

    shutil.move(source_path, target_path)


def main():
    if len(sys.argv) < 2:
        print("Usage: python organizer.py <folder_path>")
        return

    folder_path = sys.argv[1]

    if not os.path.exists(folder_path):
        print("Error: Folder does not exist.")
        return

    print(f"Organizing folder: {folder_path}")

    files = get_files_in_folder(folder_path)

    print("Files found:")
    for f in files:
        print(f)

    print("File Categories:")
    for f in files:
        category = get_category(f)
        move_file(folder_path, f, category)
        print(f"Moved {f} → {category}")

if __name__ == "__main__":
    main()