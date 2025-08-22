#!/usr/bin/env python3
import os
import sys
import subprocess
from colorama import Fore, Style, init

init(autoreset=True)

LOCAL_DBS = {
    "usernames": "local_dbs/usernames.txt",
    "emails": "local_dbs/emails.txt",
    "phones": "local_dbs/phones.txt"
}

def print_banner():
    print(f"""{Fore.CYAN}
=========================================
#             GodSpeed OSINT            #
#           Toolkit for Termux          #
#                                       #
#         Contact: tg @realGODSPEED     #
#                                       #
#            [vokazaru]                 #
=========================================
{Style.RESET_ALL}""")

def search_local_db(query, db_type):
    if db_type in LOCAL_DBS and os.path.exists(LOCAL_DBS[db_type]):
        print(f"{Fore.GREEN}[*] Поиск в локальной базе...")
        with open(LOCAL_DBS[db_type], 'r', encoding='utf-8') as f:
            for line in f:
                if query.lower() in line.lower():
                    print(f"{Fore.YELLOW}[Найдено] {line.strip()}")

def search_username():
    username = input(f"{Fore.GREEN}[?] Введите username: ")
    search_local_db(username, "usernames")
    print(f"{Fore.GREEN}[*] Поиск в интернете...")
    os.chdir("tools/sherlock")
    subprocess.run(["python", "sherlock.py", username])
    os.chdir("../..")

def main_menu():
    while True:
        print(f"\n{Fore.CYAN}[Главное меню]")
        print(f"{Fore.YELLOW}[1] Поиск по username")
        print(f"{Fore.YELLOW}[2] Поиск по email")
        print(f"{Fore.YELLOW}[3] Поиск по номеру телефона")
        print(f"{Fore.YELLOW}[0] Выход")
        
        choice = input(f"\n{Fore.GREEN}[?] Выберите опцию: ")
        
        if choice == "1":
            search_username()
        elif choice == "0":
            sys.exit()

if __name__ == "__main__":
    print_banner()
    main_menu()
