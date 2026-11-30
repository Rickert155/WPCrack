import os
import json
import shutil
import time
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
LOG_PATH = f"{LOG_DIR}/wpcrack.log"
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
                    },
                "fields":{
                    "login":"log",
                    "password":"pwd",
                    "login_error":"login_error",
                    "submit":"wp-submit"
                    },
                "headless":True
                }
        with open(SETTINGS_FILE, "w") as file:
            json.dump(data, file, indent=4)
        print(
                f"| {GREEN}Create settings: {SETTINGS_FILE}{RESET}"
                )
def recording_user(file_name:str, user:str):
    users = []
    if os.path.exists(file_name):
        with open(file_name, "r") as file:
            for exist_user in file.readlines():
                users.append(exist_user.strip())
    if user not in users:
        with open(file_name, "a+") as file:
            file.write(f"{user}\n")

def current_time():
    return time.strftime("%d/%m/%Y %H:%M:%S")

def log_info(info:str):
    c_time = current_time()
    with open(LOG_PATH, "a+") as file:
        file.write(f"[{c_time}] {info}\n")


def get_wordlist(wordlist_file:str):
    if not os.path.exists(wordlist_file):
        return None
    wordlist = set()
    with open(wordlist_file, "r", encoding="utf-8") as file:
        for line in file.readlines():
            wordlist.add(line.strip())
    return list(wordlist)

def get_form_fields():
    try:
        with open(SETTINGS_FILE, "r") as file:
            data = json.load(file)
        return data["fields"]
    except Exception as err:
        print(f"| {BOLD}Error get fields{RESET}: {RED}{err}{RESET}")
        data = {}
        data["login"] = "log"
        data["password"] = "pwd"
        data["submit"] = "wp-submit"
        data["login_error"] = "login_error"
        return data

def get_proxy():
    try:
        with open(SETTINGS_FILE, "r") as file:
            data = json.load(file)

        proxy_info = data["proxy"]["protocol"]
        proxy = {}
        try:
            proxy["host"] = proxy_info.split("://")[1].split(":")[0]
            proxy["port"] = proxy_info.split("://")[1].split(":")[1]
            return proxy
        except Exception as err:
            print(f"| {BOLD}Error get proxy{RESET}: {RED}{err}{RESET}")
            return None
            
    except Exception as err:
        print(f"| {BOLD}Error get proxy{RESET}: {RED}{err}{RESET}")
        return None

def get_mode():
    try:
        with open(SETTINGS_FILE, "r") as file:
            data = json.load(file)
        headless = data["headless"]
        return headless
    except Exception as err:
        print(f"| {BOLD}Error get mode: {RED}{err}{RESET}")
    
def update_url(url:str):
    """fix source url - add protocol and delete last '/' """
    if not url.startswith("https://") and not url.startswith("http://"):
        url = f"https://{url}"
    if url.endswith("/"):
        url = url[:-1]
    return url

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
