import argparse
from memora_vault.utils.printing import print_error
from memora_vault.works.work_creator import list_works
from memora_vault.utils.file import get_file
import uuid
from memora_vault.utils.logger import run_logger
from memora_vault.works.reader import execute_work

class Run:
    def __init__(self, file_name):
        self.job_id = str(uuid.uuid4())
        self.file_name = file_name

    def run_work(self):
        run_logger.info(f"[{self.job_id}] Job started")
        if self.file_name not in list_works():
            print_error(f"[{self.job_id}] Work {self.file_name} no encontrado")
            run_logger.error(f"[{self.job_id}] Work {self.file_name} no encontrado")
            exit()
        run_logger.info(f"[{self.job_id}] Work {self.file_name} found")
        file = get_file(self.file_name)
        execute_work(file)
        run_logger.info(f"[{self.job_id}] Job finished successfully")
    
    
