import sys
from wpcrack.core.colors import *

def check_users(data:dict[str]):
    users_file = data["--users"]
    url = data["--url"]

    print(users_file, url)
