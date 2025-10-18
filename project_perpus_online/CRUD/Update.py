from . import Function
from .Read import read_console
def update_console():
    read_console()  # Display current data before updating
    print("\nMasukkan no buku yang ingin anda update:")
    user_input = input("No: ")
    if user_input.isdigit():
        Function.update(index=user_input)
    else:
        print("Invalid input. Please enter a valid number.")