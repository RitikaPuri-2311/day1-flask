import json

FILE = "data.json"

def read_db():
    with open(FILE, "r") as f:
        return json.load(f)

def write_db(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)