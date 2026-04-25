# Make a script that checks the strength of a password based on its length.
# 1. User enters a password.
# 2. The program displays a rating (e.g. Weak, Medium, Strong) in different colors.
# 3. The program should display a personalized message indicating how the password should be made more secure.

import colorama
from colorama import Fore, Back, Style
colorama.init(autoreset=True)

while True:
    password = input("Enter password (or type 'exit' to quit): ")
    if password.lower() == "exit":
        break

    if len(password) < 8:
        print(Fore.RED + "Weak" + Style.RESET_ALL)
        print("Your password is too short. It should be at least 8 characters long and ideally include a mix of uppercase, lowercase, numbers, and symbols.")
    elif len(password) < 12:
        print(Fore.YELLOW + "Medium" + Style.RESET_ALL)
        print("Your password is of moderate length. Consider making it longer (e.g., 12+ characters) and include a wider mix of uppercase, lowercase, numbers, and symbols to make it stronger.")
    else:
        print(Fore.GREEN + "Strong" + Style.RESET_ALL)
        print("Your password is secure. Great job!")


