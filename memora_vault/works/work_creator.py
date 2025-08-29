from memora_vault.utils.printing import print_error, print_info, print_success, print_warning, print_question, print_cyan
from memora_vault.works.db_types.mysql import create_mysql_work_config
from memora_vault.works.storage.storage import create_storage_config
from memora_vault.utils.question import ask_question
from pydantic import BaseModel, Field
import json
import os


db_types = [
    "sqlite",
    "mysql",
    "postgresql",
    "mongodb",
    "redis",
]

def create_new_work():
    
    work_name = None
    db_type = None
    work_name = ask_question("Enter the name of the work: ", work_name, error_message="Work name cannot be empty")
    if os.path.exists(f"{work_name}.json"):
        print_error(f"Work config already exists: {work_name}.json")
        exit()
    db_type = ask_question("Enter the type of the database: ", db_type, error_message="Database type cannot be empty", options=db_types)   
    
    root_config = {
        "work_name": work_name,
        "db_type": db_type,
        "db_config": {},
        "storage_config": []
    }


    if db_type == "mysql":
        config =create_mysql_work_config()
        root_config["db_config"] = config
    

    storage_config = create_storage_config()
    root_config["storage_config"] = storage_config

    print_success(f"Work config created successfully")
    

    with open(f"{work_name}.json", "w") as f:
        json.dump(root_config, f)

    return root_config




    

    
def list_works():
    works = []
    for file in os.listdir("."):
        if file.endswith(".json"):
            works.append(file.replace(".json", ""))
    return works