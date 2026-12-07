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
import sys
from wpcrack.core.colors import *
from wpcrack.core.core import update_url, get_proxy_requests, log_info, divide_line
from concurrent.futures import ThreadPoolExecutor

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

FOUND_USERS = []
WORKERS = 20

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
    global FOUND_USERS
    print(
            f"|{divide_line()[:-1]}\n"
            f"| {BLUE}{BOLD}Check users list{RESET}"
          )
    full_url = f"{url}/index.php?rest_route=/wp/v2/users"
    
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
                        f"| {GREEN}USER {BOLD}{count_user}{RESET} "
                        f"{YELLOW}(check {full_url}){RESET}\n"
                        f"| {BLUE}name{RESET}: {RED}{BOLD}{name}{RESET}\n"
                        f"| {BLUE}slug{RESET}: {RED}{BOLD}{slug}{RESET}\n"
                        f"| {BLUE}id{RESET}: {RED}{BOLD}{_id}{RESET}\n"
                        f"| {BLUE}link{RESET}: {RED}{BOLD}{link}{RESET}"
                        )
                recording_user(name=name, slug=slug, link=link, _id=_id)
                user_info = {"name":name, "slug":slug, "link":link, "id":_id}
                FOUND_USERS.append(user_info)
            if len(FOUND_USERS) != 0:
                users = [user["name"] for user in FOUND_USERS]
                print(
                        f"|{divide_line()[:-1]}\n"
                        f"| {BOLD}USERS{RESET}: {GREEN}{BOLD}{users}{RESET}"
                        )
        except KeyboardInterrupt as err:
            print(f"| {RED}{err}{RESET}")
            log_info(info=f"{full_url} {err}")
            return None

    except KeyboardInterrupt as err:
        print(f"| {RED}{err}{RESET}")
        log_info(info=f"{full_url} {err}")
        return None

def check_id(url):
    try:
        response = requests.get(url, headers=HEADERS, proxies=PROXY)
        status_code = response.status_code
        print(
                f"| {GREEN}{url}{RESET} [{BOLD}{status_code}{RESET}]",
                end="\r"
                )
        if status_code == 200:
            try:
                result = response.json()
                name = result.get("name")
                slug = result.get("slug")
                _id = result.get("id")
                link = result.get("link")
                
                print(
                        f"|{divide_line()[:-1]}\n"
                        f"| check {YELLOW}{url}{RESET}"
                        f"| {BLUE}name{RESET}: {RED}{BOLD}{name}{RESET}\n"
                        f"| {BLUE}slug{RESET}: {RED}{BOLD}{slug}{RESET}\n"
                        f"| {BLUE}id{RESET}: {RED}{BOLD}{_id}{RESET}\n"
                        f"| {BLUE}link{RESET}: {RED}{BOLD}{link}{RESET}"
                        )
                user_info = {"name":name, "slug":slug, "link":link, "id":_id}
                if user_info not in FOUND_USERS:FOUND_USERS.append(user_info)

            except Exception as err:
                print(f"| {RED}{err}{RESET}")
        

    except Exception as err:
        print(f"| {RED}{err}{RESET}")

def processing_post(content:dict[str]):
    authors = set()
    link = None

    yoast_head_json = content.get("yoast_head_json")
    if yoast_head_json:
        yoast_author = yoast_head_json.get("author")
        if yoast_author:authors.add(yoast_author)
    
    excerpt_author = content.get("excerpt").get("author")
    if excerpt_author:authors.add(excerpt_author)

    try:
        link = content.get("_links").get("author")[0].get("href")
    except TypeError:
        pass

    print(
            f"| {GREEN}authors{RESET}:  {BOLD}{authors}{RESET}\n"
            f"| {GREEN}link{RESET}:     {BOLD}{link}{RESET}"
            )

def brute_post_id(url:str):
    print(
            f"|{divide_line()[:-1]}\n"
            f"| {BLUE}{BOLD}Check posts id{RESET}"
            )
    api_url = f"{url}/index.php?rest_route=/wp/v2/posts"

    try:
        posts_list = []
        response = requests.get(api_url, proxies=PROXY, headers=HEADERS)
        status_code = response.status_code
        if status_code == 200:
            posts = response.json()
            len_list_posts = len(posts)
            for count_post, post in enumerate(posts, start=1):
                post_id = post["id"]
                full_url = f"{api_url}/{post_id}"
                posts_list.append(full_url)
                print(f"| [{count_post}/{len_list_posts}]{GREEN}{full_url}{RESET}")
                response = requests.get(full_url, proxies=PROXY, headers=HEADERS)
                status_code == response.status_code
                if status_code != 200:
                    print(f"| {RED}{full_url} [{status_code}]{RESET}")
                    continue
                post_info = response.json()
                processing_post(content=post_info)
               
        else:
            print(f"| {RED}{api_url} [{status_code}]{RESET}")
    except Exception as err:
        print(f"| {RED}Error get posts: {err}{RESET}")
    
def brute_user_id(url:str):
    print(
            f"|{divide_line()[:-1]}\n"
            f"| {BLUE}{BOLD}Check users id{RESET}"
            )
    api_url = f"{url}/index.php?rest_route=/wp/v2/users"
    max_count = 100

    list_urls = []

    for count in range(max_count+1):
        full_url = f"{api_url}/{count}"
        list_urls.append(full_url)
    
    with ThreadPoolExecutor(max_workers=WORKERS) as executor:
        list(executor.map(check_id, list_urls))

def check_users(data:dict[str]):
    global RESULT_FILE, WORKERS

    try:
        url = data["--url"]
        workers = data["--workers"]

        try:
            WORKERS = int(workers)
        except Exception as err:
            sys.exit(f"| {RED}{err}{RESET}")

        print(
                f"| {GREEN}URL{RESET}:      {BOLD}{url}{RESET}\n"
                f"| {GREEN}Workers{RESET}:  {BOLD}{WORKERS}{RESET}\n"
                f"|{divide_line()[:-1]}"
                )

        RESULT_FILE = f"{url.split("://")[1]}-check-users.json"
        RESULT_FILE = RESULT_FILE.replace("/", "--")
        if os.path.exists(RESULT_FILE):os.remove(RESULT_FILE)

        response = requests.get(url, proxies=PROXY, headers=HEADERS)
        status_code = response.status_code
        print(f"| {GREEN}URL {BOLD}{url}{RESET} [{BOLD}{status_code}{RESET}]")
    
        check_wp_users(url=url)
        brute_user_id(url=url)
        brute_post_id(url=url)
    except KeyboardInterrupt:
        sys.exit(f"{RED}\nExit...{RESET}")

