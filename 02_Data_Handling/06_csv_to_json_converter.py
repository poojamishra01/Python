import csv
import json
import os

INPUT_FILE = "raw_data.csv"
OUTPUT_FILE = "converted_data.json"

def load_data(filename):
    if not os.path.exists(filename):
        print("CSV  file  does not exist! ")
        return []
    with open(filename,'r',encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)

def csv_to_json(datas, filename):
    if not datas:
        print(f"Nothing to write in {filename}")
        return
    with open(filename ,'w',newline="",encoding='utf-8') as f:
        json.dump(datas,f,indent=4)
        print(f"{len(datas)} records has been added to {filename}")

def preview_json(datas, limit =3 ):
    for data in datas[:limit]:
        print(json.dumps(data))

def main():
    datas = load_data(INPUT_FILE)
    csv_to_json(datas,OUTPUT_FILE)
    preview_json(datas)

if __name__ == '__main__':
    main()

    
    
