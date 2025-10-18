# Variabel number dengan nilai integer
number = 10

# Variabel huruf dengan nilai string
huruf = "ini integer"

# Variabel kebenaran dengan nilai boolean
kebenaran = True

def show():
    print(number, huruf, kebenaran)
    print(type(number), type(huruf), type(kebenaran))

show()

# Ini namanya list
fruits = ["banana", "strawberry", "grape"]

# Cara pertama mengambil data (index)
print(fruits[0], fruits[1], fruits[2])

# Cara kedua: slicing (mengambil sebagian)
print(fruits[1:2])  # Output: ['strawberry']

# Cara ketiga: loop
for fruit in fruits:
    print(fruit)

# Menambahkan data ke list:
# - data.append(item)
# - data.extend([item1, item2])
# - data.insert(index, item)

# Menghapus data dari list:
# - data.remove(item)
# - data.pop(index)
# - data.clear()
# - del data[index]

# Ini tuple
animals = ("elephant", "ant", "rabbit")

# Cara pertama mengambil data (unpacking)
gajah, semut, kelinci = animals
print(gajah, semut, kelinci)

# Cara kedua: akses pakai index
print(animals[0], animals[1], animals[2])

# Cara ketiga: loop
for animal in animals:
    print(animal)

# Catatan tuple:
# - Tambah data: buat tuple baru → data = data + ("baru",)
# - Hapus data: ubah ke list → temp = list(data)

# Ini set (tidak punya index, data tidak berurutan)
cars = {"BMW", "Ferrari", "Lamborghini"}

# Menambahkan data
cars.add("Mercedes")

# Menghapus data
# - cars.discard("BMW")
# - cars.pop()

# Cara pertama mengambil data dari set
for car in cars:
    print(car)

# Cara kedua: ubah ke list
car_list = list(cars)
print(car_list[0:3])

# Ini dictionary
job_seeker = {
    "name": "Faizal",
    "age": 22,
    "hobby": "scroll"
}

# Cara pertama ambil data
print(job_seeker["name"])

# Cara kedua: pakai get
print(job_seeker.get("age"))

# Cara ketiga: loop
for key, value in job_seeker.items():
    print(f"{key}: {value}")

# Menambah data:
# - job_seeker["status"] = "open"
# - job_seeker.update({"skill": "Python"})

# Menghapus data:
# - del job_seeker["age"]
# - job_seeker.pop("hobby")
