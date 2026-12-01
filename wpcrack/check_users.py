"""
            DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE
                    Version 2, December 2004

 Copyright (C) 2026 Rickert155 <maksim@webcadev.ru>

 Everyone is permitted to copy and distribute verbatim or modified
 copies of this license document, and changing it is allowed as long
 as the name is changed.

            DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE
   TERMS AND CONDITIONS FOR COPYING, DISTRIBUTION AND MODIFICATION

  0. You just DO WHAT THE FUCK YOU WANT TO.
"""
import os
import requests
import json
from wpcrack.core.colors import *
from wpcrack.core.core import update_url, get_proxy_requests, log_info, divide_line

HEADERS = {
        "User-Agent":(
            "Mozilla/5.0 (X11; Linux x86_64; rv:161.0) "
            "Gecko/20100101 Firefox/161.0"
            ),
        "Accept-Language":"en-US;q=0.8,en;q=0.7",
        "Cookie":"wordpress_test_cookie=WP%20Cookie%20check"
        }

PROXY = get_proxy_requests()

RESULT_FILE = ""

def recording_user(name:str, slug:str, _id:int, link:link):
    if not os.path.exists(RESULT_FILE):
        data = {}
        with open(RESULT_FILE, "w") as file:
            json.dump(data, file, indent=4)

    with open(RESULT_FILE, "r") as file:
        data = json.load(file)

    data[_id] = {
            "name":name,
            "slug":slug,
            "link":link
            }

    with open(RESULT_FILE, "w") as file:
        json.dump(data, file, indent=4)


def check_wp_users(url:str):
    full_url = f"{url}/wp-json/wp/v2/users"
    
    try:
        response = requests.get(full_url, proxies=PROXY, headers=HEADERS)
        status_code = response.status_code
        if status_code != 200:
            print(
                    f"| {RED}URL {BOLD}{full_url}{RESET} "
                    f"[{BOLD}{status_code}{RESET}]{RESET}"
                    )
            return None
        try:
            result = response.json()
            for count_user, user in enumerate(result, start=1):
                _id = user.get("id")
                name = user.get("name")
                slug = user.get("slug")
                link = user.get("link")
                print(
                        f"|{divide_line()[:-1]}\n"
                        f"| {GREEN}USER {BOLD}{count_user}{RESET}\n"
                        f"| {BLUE}name{RESET}: {RED}{BOLD}{name}{RESET}\n"
                        f"| {BLUE}slug{RESET}: {RED}{BOLD}{slug}{RESET}\n"
                        f"| {BLUE}id{RESET}: {RED}{BOLD}{_id}{RESET}\n"
                        f"| {BLUE}link{RESET}: {RED}{BOLD}{link}{RESET}"
                        )
                recording_user(name=name, slug=slug, link=link, _id=_id)
        except KeyboardInterrupt as err:
            print(f"| {RED}{err}{RESET}")
            log_info(info=f"{full_url} {err}")
            return None

    except KeyboardInterrupt as err:
        print(f"| {RED}{err}{RESET}")
        log_info(info=f"{full_url} {err}")
        return None
    

def check_users(data:dict[str]):
    global RESULT_FILE

    url = data["--url"]
    url = update_url(url=url)
    
    RESULT_FILE = f"{url.split("://")[1]}-check-users.json"
    RESULT_FILE = RESULT_FILE.replace("/", "--")
    if os.path.exists(RESULT_FILE):os.remove(RESULT_FILE)

    response = requests.get(url, proxies=PROXY, headers=HEADERS)
    status_code = response.status_code
    print(f"| {GREEN}URL {BOLD}{url}{RESET} [{BOLD}{status_code}{RESET}]")

    check_wp_users(url=url)



    
