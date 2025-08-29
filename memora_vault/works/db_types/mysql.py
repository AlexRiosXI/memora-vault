from memora_vault.utils.printing import  print_info, print_success, print_cyan
from memora_vault.utils.question import ask_question

import subprocess



def create_mysql_work_config():
    print_cyan("Creating MySQL work config")
    host = None
    port = None
    db_name = None
    db_user = None
    db_password = None
            
    host = ask_question("Enter the host of the database: (leave empty for localhost)", nullable=True)
    if not host:
        host = "localhost"
        print_info(f"Host: {host}")
    
    port = ask_question("Enter the port of the database: (leave empty for default port 3306)", nullable=True, regex=r"^\d+$")
    if not port:
        port = 3306
        print_info(f"Port: {port}")
    port = int(port)

    db_name = ask_question("Enter the name of the database: ", nullable=False)
    db_user = ask_question("Enter the username of the database: ", nullable=False)
    db_password = ask_question("Enter the password of the database: ", nullable=False)        

    
    
    print_success("Work config created successfully")
    return {
        "host": host,
        "port": port,
        "db_name": db_name,
        "db_user": db_user,
        "db_password": db_password,
    }
    

def execute_mysql_work(work_config: dict):
    print_info(f"Creating dump of mysql work")
    user = work_config['db_user']
    password = work_config['db_password']
    host = work_config['host']
    db_name = work_config['db_name']
    
    cmd = [
        "mysqldump",
        f"--user={user}",
        f"--password={password}",
        f"--host={host}",
        db_name
    ]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    print_info(f"Dump created successfully")
    return result.stdout 
    
    





    
    