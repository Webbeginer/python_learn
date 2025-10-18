# dengan __name__ ini menjadi main 
print(__name__)
from package import say_hello, sum_math
say_hello('faizal')
# dengan itu kita juga bisa memberikan kondosi kalau __name__ == main bisa menjalankan fungsi
if(__name__ == "__main__"):
    sum_number= sum_math(1,2,3,4,5)
    print(sum_number)