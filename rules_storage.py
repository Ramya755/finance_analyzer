import json
def load_rules():
    with open("rules.json","r") as file:
        return json.load(file)