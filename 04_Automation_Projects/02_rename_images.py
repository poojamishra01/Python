"""
Challenge: Batch Rename Files in a Folder

Goal:
- Scan all files in a selected folder
- Rename them with a consistent pattern:
    e.g., "image_1.jpg", "image_2.jpg", ...
- Ask the user for:
    - A base name (e.g., "image")
    - A file extension to filter (e.g., ".jpg")
- Preview before renaming
- Optional: allow undo (save original names in a file)

Teaches: File iteration, string formatting, renaming, user input
"""

import os

def rename_images(folder, base_name, extension):
    files = [f for f in os.listdir(folder) if f.lower().endswith(extension.lower())]

    if not files:
        print("No images to rename! ")
        return
    for idx, file in enumerate(files, start =1):
        new_name = f"{base_name}_{idx}{extension}"
        print(f"{file} => {new_name}")
    confirm = input("enter (y) for confirmation or (n) for rejection:" ).strip().lower()

    if confirm != 'y':
        print("since you rejedcted images will have same name as before . thank you. ")
        return
    
    for idx, file in enumerate(files, start =1):
        new_name = f"{base_name}_{idx}{extension}"
        src = os.path.join(folder,file)
        dest = os.path.join(folder,new_name)
        os.rename(src, dest)

    print(f" {len(files)} has been renamed successfully . Thank You. ")



def main():
    folder = input("Enter the folder name or blank for current path : ").strip().lower() or os.getcwd()

    if not os.path.isdir(folder):
        print("Invalid folder path")
        return
    
    base_name = input("Enter base name for images : ").strip().lower()
    extension = input("Enter extension for images : ").strip().lower()

    rename_images(folder,base_name,extension)


if __name__ == "__main__":
    main()
    