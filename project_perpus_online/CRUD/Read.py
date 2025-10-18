from . import Function
def read_console():
    data=Function.read()
    if data:
        data_buku= [line.strip().split(',') for line in data]

        print('\n'+'=' * 105)
        print(f'{"No": ^4} | {"judul": ^40} | {"Penulis": ^40} | {"Tahun": ^10}')
        print('-' * 105)
        for index, buku in enumerate(data_buku, start=1):
            id= buku[0].strip()
            add_date_time= buku[1].strip()
            judul= buku[2].strip()
            penulis= buku[3].strip()
            tahun= buku[4].strip()
            print(f'{index: <4} | {judul: <40} | {penulis: <40} | {tahun: <10}')
        print('=' * 105+ '\n')
            
    else:
        print("No data found.")
    

    