from memora_vault.utils.printing import print_error, print_question, print_info
import re
def ask_question(question, value=None, nullable=False, error_message="Value cannot be empty", options=None, regex=None):

    while True:
        if value:
            if regex and not re.match(regex, value):
                print_error(f"Invalid value: {value}")
                value = None
                continue
            return value
        value = print_question(question)
        if not value and nullable:
            return value
        
        if not value and not nullable:
            print_error(error_message)
            continue

        if options and value.lower() not in options:
            print_error(f"Invalid option: {value}")
            print_info(f"Available options: {', '.join(options)}")
            value = None
            continue
        
        
        


    
        