# belajar import dari file lain
# import dari file math function
# cara pertama
import math_function
# cara kedua
from math_function import sum_math, multiple_math

eksponen2=math_function.eksponen_math(2)
print(eksponen2(3)) 

sum_in_math= sum_math(1,2,3,4)
print(sum_in_math)

# import yang ada di dalam foldel lain
# cara yang pertama
# import file_function.condition
# cara kedua
from file_function.condition import list_number_condition
# cari tampilkan angka ganjil dengan tulisan ganjil
list_numbers= [1,2,3,4,5,6,7,8,9,10]
for number in list_numbers:
    list_number_condition(number)
