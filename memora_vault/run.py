import argparse
from memora_vault.utils.printing import print_success, print_info, print_error
from memora_vault.works.work_creator import list_works
from memora_vault.utils.file import get_file
import uuid
from memora_vault.utils.logger import run_logger
from memora_vault.works.reader import execute_work

class Run:
    def __init__(self, file_name):
        self.job_id = str(uuid.uuid4())
        self.file_name = file_name
        #run_logger.info(f"Job {self.job_id} started")
        



    def run_work(self):
        
        if self.file_name not in list_works():
            print_error(f"Work {self.file_name} no encontrado")
            exit()
        file = get_file(self.file_name)
        execute_work(file)
    
    
