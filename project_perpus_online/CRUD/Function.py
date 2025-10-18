from . import Databse
import random
import string
from datetime import datetime
def create_firts_data():
    judul= input('Masukkan judul buku: ')
    penulis= input('Masukkan nama penulis: ')
    while True:
        try:
            tahun= input('Masukkan tahun terbit: ')
            if len(tahun) == 4 and tahun.isdigit():
                break
            else:
                print("Tahun harus berupa 4 digit angka.")
        except ValueError:
            print("Input tidak valid. Silakan masukkan tahun terbit yang benar.")

    data= Databse.DATA_TEMPLATE.copy()
    data['id']= ''.join(random.choice(string.ascii_letters)for _ in range(6))
    data['add_date_time']= datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    data['judul']= judul + Databse.DATA_TEMPLATE['judul'][len(judul):]
    data['penulis']= penulis + Databse.DATA_TEMPLATE['penulis'][len(penulis):]
    data['tahun']= tahun

    data_buku= f"{data['id']},{data['add_date_time']},{data['judul']},{data['penulis']},{data['tahun']}\n"
    
    try:
        with open('data.txt', 'w', encoding='utf-8') as file:
            file.write(data_buku)
    except Exception as e:
        print(f"eror membuat dara perma: {e}")


def read():
    try:
        with open('data.txt', 'r') as file:
            data= file.readlines()
            return data
    except FileNotFoundError:
        print("Data file not found. Please create data first.")


def create():
    judul= input('Masukkan judul buku: ')
    penulis= input('Masukkan nama penulis: ')
    while True:
        try:
            tahun= input('Masukkan tahun terbit: ')
            if len(tahun) == 4 and tahun.isdigit():
                break
            else:
                print("Tahun harus berupa 4 digit angka.")
        except ValueError:
            print("Input tidak valid. Silakan masukkan tahun terbit yang benar.")
    data= Databse.DATA_TEMPLATE.copy()
    data['id']= ''.join(random.choice(string.ascii_letters) for _ in range(6))
    data['add_date_time']= datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    data['judul']= judul + Databse.DATA_TEMPLATE['judul'][len(judul):]
    data['penulis']= penulis + Databse.DATA_TEMPLATE['penulis'][len(penulis):]
    data['tahun']= tahun

    data_buku= f"{data['id']},{data['add_date_time']},{data['judul']},{data['penulis']},{data['tahun']}\n"
    try:
        with open('data.txt', 'a', encoding='utf-8') as file:
            file.write(data_buku)
            print("Data buku berhasil ditambahkan.")
    except Exception as e:
        print(f"An error occurred while creating data: {e}")

def update(**kwargs):
    index= kwargs.get('index')
    jumlah_buku= len(read())
    if 1 <= int(index) <= jumlah_buku:
        data= read()
        data_buku= data[int(index) - 1].strip().split(',')
        
        print("1. Judul:", data_buku[2])
        print("2. Penulis:", data_buku[3])
        print("3. Tahun:", data_buku[4])

        while True:
            user_option= input("Pilih data yang ingin diupdate (1/2/3): ")
            if user_option in ['1', '2', '3']:
                new_value= input("Masukkan data baru: ")
                if user_option == '1':
                    data_buku[2]= new_value + Databse.DATA_TEMPLATE['judul'][len(new_value):]
                elif user_option == '2':
                    data_buku[3]= new_value + Databse.DATA_TEMPLATE['penulis'][len(new_value):]
                elif user_option == '3':
                    while True:
                        try:
                            if len(new_value) == 4 and new_value.isdigit():
                                data_buku[4]= new_value
                                break
                            else:
                                print("Tahun harus berupa 4 digit angka.")
                        except ValueError:
                            print("Input tidak valid. Silakan masukkan tahun terbit yang benar.")
            is_done= input("Apakah Anda sudah selesai mengupdate? (y/n): ")
            if is_done.lower() == 'y':
                break            
        try:
            with open('data.txt', 'r+', encoding= 'utf-8') as file:
                lines= file.readlines()
                lines[int(index) - 1]= ','.join(data_buku) + '\n'
                file.seek(0)
                file.writelines(lines)
                print("Data buku berhasil diupdate.")
        except Exception as e:
            print(f"An error occurred while updating data: {e}")
    else:
        print("Invalid index. Please enter a valid number between 1 and", jumlah_buku)

def delate(**kwargs):
    index= kwargs.get("index")
    jumlah_buku= len(read())
    if 1 <= int(index) <= jumlah_buku:
        user_option= input(f"Anda akan menghapus data buku dengan nomor {index} (y/n): ")
        if user_option.lower() != 'y':
            print("Penghapusan dibatalkan.")
            return
        try: 
            with open('data.txt', 'r+', encoding='utf-8') as file:
                data= read()
                del data[int(index) - 1]
                file.seek(0)
                file.truncate()
                file.writelines(data)
                print("Data buku berhasil dihapus.")
        except Exception as e:
            print(f"gagal menghapus data: {e}")