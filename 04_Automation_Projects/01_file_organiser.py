"""
 Challenge: File Sorter by Type

Goal:
- Scan the current folder (or a user-provided folder)
- Move files into subfolders based on their type:
    - .pdf → PDFs/
    - .jpg, .jpeg, .png → Images/
    - .txt → TextFiles/
    - Others → Others/
- Create folders if they don't exist
- Ignore folders during the move

Teaches: File system operations, automation, file handling with `os` and `shutil`
"""

import os
import shutil

EXTENSTION_MAP = {
    "PDFs" : [".pdf"],
    "Images" : [".png",".jpg",".jpeg"],
    "TextFiles":[".txt"],
    "JsonFile" :[".json"],
    "CsvFiles" : [".csv"]
}

def destination_finder(filename):
    ext = os.path.splitext(filename)[1].lower() # splits the filename to name and extension
    for folder, extension in EXTENSTION_MAP.items():
        if ext in extension:
            return folder
    return "Others"
        
def sort_files(folderpath):
    for file in os.listdir(folderpath):
        if file == "01_file_organiser.py" :
            continue
        full_path = os.path.join(folderpath,file) # 04_Automation_Projects/sample.txt
       
        if os.path.isfile(full_path):
            destination_folder = destination_finder(file)
            print(destination_folder)
            destination_path = os.path.join(folderpath,destination_folder) #04_Automation_Projects/Images
    
            os.makedirs(destination_path, exist_ok= True)
            shutil.move(full_path, os.path.join(destination_path,file))
            print(f"Moved {file} to {destination_path}")


def main():
    folder = input("Enter the folder path or blank").strip().lower()
    folder = folder or os.getcwd()

    sort_files(folder)
    print("Files sorted successfully !")

main()


            








