import os
import CRUD as CRUD
if (__name__)== '__main__':
    sistem_operasi = os.name
    match sistem_operasi:
        case 'posix': os.system('clear')
        case 'nt': os.system('cls')

    # init data base dulu
    CRUD.init_console()

    while(True):
        print('SELAMAT DATANG')
        print('DI PERPUSTAKAAN ONLINE')
        print('='*30)
        
        print('\n Pilh menu:')
        print('1. Red')
        print('2. Create')
        print('3. Update')
        print('4. Delate')

        print('\n'+ '='*30)
        while(True):
            main_input_user= (input('Masukkan No menu [1,2,3,4]: '))
            try:
                if main_input_user in ['1', '2', '3', '4']:
                    match main_input_user:
                        case '1': CRUD.read_console() 
                        case '2': CRUD.create_console()
                        case '3': CRUD.update_console()
                        case '4': CRUD.delate_console()
                    break
                else:
                    print('Masukkan No menu yang ada!')  
            except:
                print('Masukkan No menu yang ada!')

        isdone= input('Menu utama (n) | selesaikan program (y): ')
        if isdone == 'y' or isdone == 'Y':
            break
    print('program sudah berakhir')