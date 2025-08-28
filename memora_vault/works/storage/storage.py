from memora_vault.utils.printing import print_cyan
from memora_vault.utils.question import ask_question
from memora_vault.works.storage.file_system import create_file_system_storage_config
from memora_vault.works.storage.s3 import create_s3_storage_config

def create_storage_config():
    storage = []
    finished = False
    while True:
        if len(storage) == 0:
            print_cyan("Creating new storage")
            storage.append(create_single_storage_config())
        else:
            if ask_question("Do you want to add more storage? (y/n)", options=["y", "n"]) == "y":
                storage.append(create_single_storage_config())
            else:
                finished = True
        if finished:
            break
    return storage

        

    

def create_single_storage_config():
    storage_type = ask_question("Enter the type of the storage: ", options=["fs", "s3"])
    if storage_type == "fs":
        return create_file_system_storage_config()
    elif storage_type == "s3":
        return create_s3_storage_config()

    