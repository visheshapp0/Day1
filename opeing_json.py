import json

def openJson(json_file):
    with open(json_file, 'r') as jf:
        return json.load(jf)

def writeJson(json_file, data):
    with open(json_file, 'w') as jf:
        json.dump(data, jf, indent=4)

if __name__ == "__main__":
    data = openJson("data.json")
    data_to_write = {
        "name" : "Vishesh",
        "salary": 100000
    }

    data['employees'].append(data_to_write)
    writeJson("data.json", data_to_write)
    for emp in data['employees']:
        print("Name:", emp['name'])
        print("Salary:", emp['salary'])
        print("--------")