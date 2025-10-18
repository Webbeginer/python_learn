#belajar tentang read
print(3*"=", 'membaca file', 3*"=")
file= open("read_file.txt", mode='r')
print(file.read())

# membaca satu baris aja
# print(file.readline())
# membaca menjadikan isinya menjadi array
# print(file.readlines())
print(f"apakah file sudah di tutup: {file.closed}")
file.close()
print('menutup file')
print(f"apakah file sudah di tutup: {file.closed}")

# cara lain tanpa mengguanakn open dan close
with open("read_file.txt", mode='r') as file:
    print(file.readlines(),)


# belajar write
#mode w membuat ketika masih belum ada kalau sudah ada maka akan membuat lagi
#mode r+ akan menimpa
#mode a maka akan memamsukkan atau append
print(3*"=", "belajar write", 3*"=")
with open('write_file.txt', mode='w', encoding='UTF-8') as file:
    file.write('selamat belajar')
    

with open('write_file.txt', mode='a', encoding='UTF-8') as file:
    file.write('\nmasih belajar nih..')

with open('write_file.txt', mode='r+', encoding='UTF-8') as file:
    data= file.read()
    print(data)

   