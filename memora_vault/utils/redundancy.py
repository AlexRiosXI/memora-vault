from datetime import datetime

def get_file_name(work_name: str):
    return f"{work_name}_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.sql"