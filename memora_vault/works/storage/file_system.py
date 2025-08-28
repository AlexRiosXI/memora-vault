from memora_vault.utils.printing import print_cyan
from memora_vault.utils.question import ask_question

def create_file_system_storage_config():
    path = None
    print_cyan("Creating file system storage config")
    path = ask_question("Enter the path of the storage: ", nullable=False)
    return {
        "type": "fs",
        "path": path
    }