import os
import json
import shutil
from __init__ import (
        __author__, 
        __project__,
        __project_url__,
        __license__, 
        __version__
        )
from wpcrack.core.colors import *

HOME_DIR = os.environ["HOME"]
CONFIG_DIR = f"{HOME_DIR}/.config"
PROJECT_DIR = f"{CONFIG_DIR}/wpcrack"
LOG_DIR = f"{PROJECT_DIR}/logs"
SETTINGS_FILE = f"{PROJECT_DIR}/settings.json"

def init_project():
    if not os.path.exists(CONFIG_DIR):
        os.makedirs(CONFIG_DIR, exist_ok=True)
        print(f"| {GREEN}Create dir: {CONFIG_DIR}{RESET}")

    if not os.path.exists(PROJECT_DIR):
        os.makedirs(PROJECT_DIR, exist_ok=True)
        print(f"| {GREEN}Create dir: {PROJECT_DIR}{RESET}")

    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR, exist_ok=True)
        print(f"| {GREEN}Create dir: {LOG_DIR}{RESET}")

    if not os.path.exists(SETTINGS_FILE):
        data = {
                "proxy":{
                    "schema":"https",
                    "protocol":"socks5h://127.0.0.1:1080"
                    }
                }
        with open(SETTINGS_FILE, "w") as file:
            json.dump(data, file, indent=4)
        print(
                f"| {GREEN}Create settings: {SETTINGS_FILE}{RESET}"
                )


def divide_line():
    terminal_size = int(shutil.get_terminal_size().columns)
    line = "\U0001F89C"*terminal_size
    return line

def greeting():
    text = (
            f"|{divide_line()[:-1]}\n"
            f"| {RED}Author{RESET}:     {BOLD}{__author__}{RESET}\n"
            f"| {RED}Project{RESET}:    {BOLD}{__project__}{RESET}\n"
            f"| {RED}URL{RESET}:        {BOLD}{__project_url__}{RESET}\n"
            f"| {RED}License{RESET}:    {BOLD}{__license__}{RESET}\n"
            f"|{divide_line()[:-1]}"
            )
    print(text)
