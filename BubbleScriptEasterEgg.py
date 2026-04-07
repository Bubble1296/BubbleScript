import re
import time
import random

variables = {}

def cmd_print(arg):
    print(variables.get(arg, arg))

def cmd_bubble(arg):
    clean_text = arg.strip('"')
    print(f"[{'='*10} BUBBLE {'='*10}]")
    print(f"  > {clean_text}")
    print(f"[{'='*28}]")
    
def cmd_wait(arg):
    try:
        time.sleep(float(arg))
    except ValueError:
        print(f"Error '{arg}' is not a valid number for wait")

def cmd_solver_meltdown():
    print("\n > ▚▞▚▞▚ [ ABSOLUTE_SOLVER_OVERRIDE_GRANTED ] ▚▞▚▞▚")
    time.sleep(1.2)
    print(" 'Get snuck upon.' ")
    
    time.sleep(1.5)
    print("...")
    time.sleep(1.5)
    print("...")
    time.sleep(1.5)
    
    print("LET ME IN.")
    time.sleep(0.2)
    print("LET ME IN.")
    time.sleep(0.1)
    print("LET ME IN.")
    
    chars = "01ABCDEF&%$#!?<>/\\あいうえお"
    for i in range(70):
        width = 15 + i 
        glitch_line = "".join(random.choice(chars) for _ in range(width))
        print(f"FATAL_ERROR_{hex(i)}: {glitch_line}")
        time.sleep(0.01)

    logo = r"""
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠁⠀⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⠀⠀⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠇⠀⠀⠀⠀⠈⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡏⠀⠀⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⡀⠀⣠⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠐⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠀⠀⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠋⣁⡤⠞⠓⠦⣄⠉⠻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠋⣠⠴⠛⠁⠀⠀⠀⠀⠀⠙⠳⢤⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⣽⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⣾⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠀⣾⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⠀⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠋⠀⢀⣈⠛⠦⣄⡀⠀⠀⠀⣠⡴⠞⢋⣀⠀⠈⠛⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⠟⠛⢿⣿⣿⣿⠟⠋⢀⣤⣴⣿⣿⣿⣿⣦⣄⡙⠳⠶⠛⣁⣤⣾⣿⣿⣿⣶⣤⣀⠈⠛⢿⣿⣿⣿⠟⠛⢿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⡿⠋⠀⠀⠀⠉⠉⣠⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣶⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⡉⠉⠀⠀⠀⠈⠻⣿⣿⣿⣿
⣿⣿⣿⠟⠀⠀⠀⠀⠀⠀⠰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡷⠀⠀⠀⠀⠀⠀⠙⢿⣿⣿
⣿⡿⠃⠀⠀⠀⠀⠀⠀⢀⣀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣇⣀⠀⠀⠀⠀⠀⠀⠈⠻⣿
⣿⣥⣴⣶⣶⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣾⣷⣶⣶⣤⣽
    """
    print("\n[ NULL_SIGNATURE_DETECTED ]\n")

    for line in logo.split('\n'):
        print(line)
        time.sleep(0.04)
    
    print("\n[ HOST_CONNECTION_SEVERED ]")
    print("[ NULL_EXPONENT_ACTIVE ]")
    time.sleep(1.5)
    print("Don't keep me waiting.")
    time.sleep(1)
    exit()

COMMANDS = {
    "print": cmd_print,
    "write": cmd_print,
    "bubble": cmd_bubble,
    "wait": cmd_wait
}

def run_line(line):
    line = line.strip()
    if not line or line.startswith("#"): return

    if line == "Absolute Solver":
        cmd_solver_meltdown()
        return

    if "=" in line and "input" not in line:
        name, val = line.split("=", 1)
        variables[name.strip()] = val.strip().strip('"')
        return

    parts = line.split(" ", 1)
    command_name = parts[0].lower()
    arg = parts[1].strip() if len(parts) > 1 else ""

    if command_name in COMMANDS:
        COMMANDS[command_name](arg)
    else:
        print(f"Unknown command: {command_name}")

def run_language(code):
    for line in code.split('\n'):
        run_line(line)

bubble_script = """
# Configuration
app_name = System_Core
version = 1.0.0

# Execution
bubble "Initializing BubbleScript..."
wait 0.5
print app_name
print version
bubble "System Ready."
"""

def start_bubblescript():
    run_language(bubble_script)
    
    print("\n[ BubbleScript Shell - Type 'exit' to quit ]")
    while True:
        user_input = input("BubbleScript> ")
        if user_input.lower() == "exit":
            print("Shutting down BubbleScript...")
            break
        run_line(user_input)

if __name__ == "__main__":
    start_bubblescript()
