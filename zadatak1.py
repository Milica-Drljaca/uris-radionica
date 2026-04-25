# Make python aplication that recognize if the user input is positive or negative text.
# The program should:
# 1. Accept user input
# 2. Determine if the text is positive or negative
# 3. Display the result in the appropriate color (positive - green; negative - red)
# 4. Work in a loop until the user enters “exit”    

import colorama
from colorama import Fore, Back, Style
colorama.init(autoreset=True)

while True:
    user_input = input("Enter text: ")
    if user_input == "exit":
        break
    if user_input.startswith("+"):
        print(Fore.GREEN + user_input + Style.RESET_ALL)
    elif user_input.startswith("-"):
        print(Fore.RED + user_input + Style.RESET_ALL)
    else:
        print(Fore.YELLOW + user_input + Style.RESET_ALL)     


