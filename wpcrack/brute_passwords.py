import sys
from wpcrack.core.colors import *

def brute_passwords(data:dict[str]):
    url = data["--url"]
    user = data["--user"]
    passwords_file = data["--passwords"]
    
    try:
        workers = int(data["--workers"])
    except ValueError as err:
        sys.exit(f"| {RED}{err}{RESET}")

    print(url, user, passwords_file, workers)
