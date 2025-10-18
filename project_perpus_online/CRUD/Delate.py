from .Read import read_console
from . import Function
def delate_console():
    read_console()  # sebelum menghapus, tampilkan data
    print("\nMasukkan no buku yang ingin anda hapus:")
    user_input = input("No: ")
    if user_input.isdigit():
        Function.delate(index=user_input)
    else:
        print("Input tidak valid. Silakan masukkan nomor yang benar.")