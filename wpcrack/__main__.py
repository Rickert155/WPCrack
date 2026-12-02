import sys
from wpcrack.core.core import init_project, greeting
from wpcrack.core.colors import *
from wpcrack.brute_users import brute_users
from wpcrack.brute_passwords import brute_passwords
from wpcrack.check_users import check_users

COMMANDS = {
        "brute-users":{
            "args":["--url", "--users"],
            "description":"Check users by wordlist.",
            "template":(
                "python3 -m wpcrack brute-users "
                "--url=http://example.com/wp-login.php "
                "--users=wordlist.txt"
                ),
            "module":brute_users
            },
        "check-users":{
            "args":["--url", "--workers"],
            "description":"Check users by api WordPress",
            "template":(
                "python3 -m wpcrack check-users --url=https://example.com --workers=10"
                ),
            "module":check_users
            },
        "brute-passwords":{
            "args":["--url", "--user", "--passwords", "--workers"],
            "description":"Brute force login page",
            "template":(
                "python3 -m wpcrack brute-passwords"
                " --url=http://example.com/wp-login.php "
                "--user=admin --passwords=wordlist.txt "
                "--workers=10"
                ),
            "module":brute_passwords
            }
        }

def main():
    greeting()
    init_project()

    all_modes = [mode for mode in COMMANDS]
    
    params = sys.argv[1:]

    if len(params) == 0 or params[0] not in all_modes:
        for count_mode, mode in enumerate(COMMANDS, start=1):
            args = COMMANDS[mode]["args"]
            description = COMMANDS[mode]["description"]
            template = COMMANDS[mode]["template"]
            print(
                    f"| {RED}[{count_mode}]{RESET} {GREEN}{mode}{RESET} "
                    f"{BOLD}{args}{RESET}\n"
                    f"|     {YELLOW}Description{RESET}: {description}\n"
                    f"|     {BLUE}Template{RESET}: {BOLD}{template}{RESET}"
                    )
        sys.exit()

    mode = params[0]
    args = COMMANDS[mode]["args"]
    template = COMMANDS[mode]["template"]
    
    user_args = params[1:]
    if len(user_args) != len(args):
        sys.exit(f"| {RED}{mode} args{RESET}: {args}")
    
    data = {}
    for arg in user_args:
        try:
            key, value = arg.split("=", 1)
            if key not in args:
                sys.exit(
                        f"| {RED}unknown key{RESET}: {BOLD}{key}{RESET}\n"
                        f"| {RED}{mode} args{RESET}: {args}"
                        )
            data[key]=value
        except ValueError:
            sys.exit(
                    f"| {RED}{mode} args{RESET}: {args}\n"
                    f"| {RED}template{RESET}: {BOLD}{template}{RESET}"
                    )
        
    user_args = [key for key, value in data.items()]
    if set(user_args) != set(args):
        sys.exit(
                f"| {RED}{mode} args{RESET}: {args}\n"
                f"| {RED}template{RESET}: {BOLD}{template}{RESET}"
                )
    COMMANDS[mode]["module"](data=data)


if __name__ == "__main__":
    main()
