from colorama import Fore, Style, Back

def print_error(message):
    print(Fore.RED + message + Style.RESET_ALL)

def print_success(message):
    print(Fore.GREEN + message + Style.RESET_ALL)

def print_warning(message):
    print(Fore.YELLOW + message + Style.RESET_ALL)

def print_info(message):
    print(Fore.CYAN + message + Style.RESET_ALL)

def print_cyan(message):
    print(Fore.CYAN + message + Style.RESET_ALL)

def print_magenta(message):
    print(Fore.MAGENTA + message + Style.RESET_ALL)

def print_white(message):
    print(Fore.WHITE + message + Style.RESET_ALL)

def print_black(message):
    print(Fore.BLACK + message + Style.RESET_ALL)

def print_question(message):
    return input(Fore.BLUE + message + Style.RESET_ALL)