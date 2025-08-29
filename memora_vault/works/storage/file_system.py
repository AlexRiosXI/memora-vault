from memora_vault.utils.printing import print_cyan, print_info, print_error
from memora_vault.utils.question import ask_question
import os
from memora_vault.utils.redundancy import get_file_name





def create_file_system_storage_config():
    path = None
    print_cyan("Creating file system storage config")
    path = ask_question("Enter the path of the storage: ", nullable=False)
    return {
        "type": "fs",
        "path": path
    }


def execute_file_system_storage_work(storage_config: dict, dump: bytes, work_name: str):
    print_info(f"Saving dump in file storage")
    #verify if path exists
    if not os.path.exists(storage_config["path"]):
        print_error(f"Path {storage_config['path']} does not exist")
        exit()
    #save dump in path
    file_name = get_file_name(work_name)
    path = os.path.join(storage_config["path"],file_name)
    with open(path, "wb") as f:
        f.write(dump)
    print_info(f"Dump saved successfully")