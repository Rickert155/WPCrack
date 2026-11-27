import sys
from wpcrack.core.colors import *
from wpcrack.core.core import update_url
from wpcrack.core.driver_firefox import driver_firefox

def check_users(data:dict[str]):
    users_file = data["--users"]
    url = data["--url"]
    url = update_url(url=url)

    driver = driver_firefox()
    driver.get(url)
    input("...")

