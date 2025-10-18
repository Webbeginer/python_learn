# Function tanpa argumen
def say_hello():
    print('Malem..')

say_hello()

# Function dengan argumen default
def say_goodbye(name="blablabla"):
    print(f"Selamat tinggal {name}")

say_goodbye('Faizal')

# Function dengan return
def sum_number(a: int, b: int):
    result = a + b
    return result

sum_result = sum_number(4, 5)
print(sum_result)

# Function dengan *args (banyak argumen)
def multiple_number(*args):
    result = 1
    for arg in args:
        result *= arg
    return result

result_multiple = multiple_number(1, 2, 3, 5)
print(result_multiple)

# Function biasa dengan beberapa argumen
def human(name, age, education):
    print(f"Welcome {name}, age {age}, education {education}")

human("Faizal", 22, "Senior")

# Function dengan **kwargs
def employee(**data):
    name = data['name']
    age = data['age']
    education = data['education']
    print(f"Welcome {name}, age {age}, education {education}")

employee(name='Faizal', age=22, education='S1')

# Latihan 1 - Operasi Matematika
def operation_math(*numbers, **kwargs):
    operation = kwargs.get('operation')
    
    if operation == 'multiple':
        result = 1
        for number in numbers:
            result *= number
        return result
    
    elif operation == 'sum':
        result = 0
        for number in numbers:
            result += number
        return result

# Pemanggilan fungsi
start_multiple_operation = operation_math(1, 2, 3, 4, operation='multiple')
start_sum_operation = operation_math(1, 2, 3, 4, operation='sum')

print(start_multiple_operation)  # Output: 24
print(start_sum_operation)       # Output: 10

# funtion dengan lambda
def sum_angka(angka):
    return angka + angka
print(sum_angka(4))

sum_number= lambda angka:angka+angka
print(sum_number(6))

# kegunaan lambda
list_name=['faizal', 'izal', 'blabla']
list_name.sort()
print(f'sorted list {list_name}')
list_name.sort(key=len)
print(f'sorted bt length {list_name}')

# shor dengan custom 
def panjang_nama(nama):
    return len(nama)
list_name.sort(key=panjang_nama)
print(f"sorte list by custom {list_name}")

# versi lambda
list_name.sort(key=lambda nama: len(nama))
print(f"ini sorted by lambda {list_name}")

# anonymous function
# currying <- huskel curry
def eksponen(angka, n):
    return angka**n
print_result= eksponen(3,2)
print(print_result)

# dengan currying menjadi
def eksponen(n):
    return lambda angka:angka**n
eksponen2= eksponen(2)
print(f'ini hasil dari pangkat 2 = {eksponen2(5)}')
eksponen3= eksponen(3)
print(f'ini hasil dari pangkat 3 {eksponen3(4)}')
print(f'ini hasil dari ekponen bebas {eksponen(4)(2)}')