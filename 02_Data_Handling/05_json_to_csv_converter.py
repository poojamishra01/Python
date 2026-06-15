import json
import csv
import os

INPUT_FILE = "movies.json"
OUTPUT_FILE = "converted_movies.csv"


def json_loader(filename):
    if not os.path.exists(filename):
        print("File doesn't exist !")
        return []
    with open(filename, 'r', encoding='utf-8') as f:
        return json.load(f)
    
def csv_converter(datas, filename):
    if not datas:
        print("Nothing to write")
        return
    
    fieldname = datas[0].keys()
    with open(filename,'w',encoding='utf-8') as f:
        writer = csv.DictWriter(f,fieldnames=fieldname)
        writer.writeheader()

        for row in datas:
            writer.writerow(row)


def main():
    datas = json_loader(INPUT_FILE)
    csv_converter(datas, OUTPUT_FILE)
    print("All records are successfully converted to csv")
    print(f"{len(datas)} records has been added to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()

