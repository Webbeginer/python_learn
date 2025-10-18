input_user= int(input('masukkan angka: '))
def devide_math(angka):
    return 20/angka
hasil= devide_math(input_user)
print(f"hasil dari devide: {hasil}")
# misalkan user memasukkan angka nol maka program akan eror
#ini yang dinamakan dengan eror runtime 
#cara mengatasinya menggunakan try n except
#penyempurnaan function

# kode yang bawah in tinggal di buat True biar jalan sengaja di matikan
while False: 
    try:
        input_user_2= int(input("masukkan angka lagi: "))
        def devided(angka):
            result_devided= 10/angka
            print(result_devided)
        devided(input_user_2)
        break
    except ZeroDivisionError:
        print('yang ada masukkan angka 0')
    except ValueError:
        print('yang ada masukkan bukan angka, coba lagi')

try:
    with open('pesan.txt', mode='r+', encoding='utf-8') as file:
        file.write('file ini di edit dari file sebelumnya')
        file.seek(0)  # kembali ke awal file sebelum membaca
        content = file.read()
        print("Isi file setelah diedit:", content)
except FileNotFoundError:
    with open('pesan.txt', mode='w', encoding='utf-8') as file:
        file.write('file ini baru dibuat karena tidak ada')
        print("File baru dibuat karena sebelumnya tidak ada.")
