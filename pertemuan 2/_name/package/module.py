def say_hello(name):
    print(f"hello selamat malam {name}")

def sum_math(*args):
    result=0
    for arg in args:
        result+=arg
    return result