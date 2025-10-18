from . import Function
DATA_TEMPLATE={
    'id': 'XXXXXX',
    'add_date_time': 'YYYY-MM-DD HH:MM:SS',
    'judul': 250*' ',
    'penulis': 250*' ',
    'tahun': 'YYYY'
}

def init_console():
    try:
        with open('data.txt', 'r') as file:
            file.readlines()
    except FileNotFoundError:
        print("Data file not found. Initializing database...")
        Function.create_firts_data()

    