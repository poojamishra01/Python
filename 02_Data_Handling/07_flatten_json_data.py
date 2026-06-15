"""
Challenge : JSON Flattener

{
  "user": {
    "id": 1,
    "name": "Riya",
    "email": "riya@example.com",
    "address": {
      "city": "Delhi",
      "pincode": 110001
    }
  },
  "roles": ["admin", "editor"],
  "is_active": true
}

Flatten this to:

{
  "user.id": 1,
  "user.name": "Riya",
  "user.email": "riya@example.com",
  "user.address.city": "Delhi",
  "user.address.pincode": 110001,
  "roles.0": "admin",
  "roles.1": "editor",
  "is_active": true
}


"""
import os
import json

INPUT_FILE = "json_data_to_flatten.json"
OUTPUT_FILE = "flattened_json_data.json"

def load_json(filename):
    if not os.path.exists(filename):
        print("Input file does not exist")
        return
    try:
        with open(filename,'r',encoding='utf-8') as f:
            data = json.load(f)
            return data
    except Exception as e:
        print("Exception : ",e)

def flatten_data(data,parent_key ='',sep = '.'):
    flatten ={}
    if isinstance(data, dict):
        for k,v in data.items():
            main_key = f"{parent_key}{sep}{k}" if parent_key else k
            print(f"in dict {main_key}")
            flatten.update(flatten_data(v,main_key,sep=sep))

    elif isinstance(data, list):
        for idx,value in enumerate(data):
            main_key = f"{parent_key}{sep}{idx}" if parent_key else str(idx)
            print(f"in list {main_key}")
            flatten.update(flatten_data(value,main_key,sep=sep))

    else:
        flatten[parent_key] = data
    # print(flatten)
    return flatten

def main():
    sep = input("Enter seaparator like . 0r - : ").strip() or '.'
    data = load_json(INPUT_FILE)
    if not data:
        print("No data to flatten !")
        return
    fllattened_data= flatten_data(data,sep=sep)
    if not fllattened_data:
        print("Some issue in flattening data !")
        return
    with open(OUTPUT_FILE,'w',encoding='utf-8') as f:
        json.dump(fllattened_data,f, indent =4)
    print("Data has been saved successfully in output file .")    


if __name__ == '__main__':
    main()

    