from memora_vault.utils.printing import print_info, print_error

from memora_vault.works.db_types.mysql import execute_mysql_work

def execute_db_work(work_config: dict):
    if work_config['db_type'] == 'mysql':
        return execute_mysql_work(work_config["db_config"])
    else:
        print_error(f"DB type {work_config['db_type']} not supported")