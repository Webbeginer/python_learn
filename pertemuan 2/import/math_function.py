def sum_math(*args):
    result= 0
    for arg in args:
        result +=arg
    return result
def multiple_math(*args):
    result= 1
    for arg in args:
        result *=arg
    return result
def eksponen_math(n):
    return lambda angka:angka**n
eksponen2= eksponen_math(2)(3)