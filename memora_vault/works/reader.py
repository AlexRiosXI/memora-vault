from memora_vault.utils.printing import print_info
from memora_vault.works.db_types.db_types import execute_db_work
from memora_vault.works.storage.storage import execute_storage_work

def execute_work(work_config: dict):
    print_info(f"Executing work {work_config['work_name']}")
    dump = execute_db_work(work_config)
    execute_storage_work(work_config, dump)

    