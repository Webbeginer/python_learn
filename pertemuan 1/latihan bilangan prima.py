#kita akan membuat program untuk mementukan bilangan prima atau bukan dari range 1 sampai 250
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True
def main():
    primes= [str(n) for n in range(1, 251) if is_prime(n)]
    print(', '.join(primes))
main()


