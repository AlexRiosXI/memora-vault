import os
import json
def get_current_dir():
    return os.getcwd()

def get_file(work_name: str):
    with open(f"{work_name}.json", "r") as f:
        return json.load(f)