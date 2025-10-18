# Belajar if
a = 5
b = 5

if a > b:
    print(f"{a} more than {b}")
elif a == b:
    print(f"{a} equal to {b}")
else:
    print(f"{a} less than {b}")

# Kondisi dengan boolean
weather = "rain"
do_what = "use umbrella"
actually = False

if weather == "rain" and actually:
    print(f"You must {do_what}")
else:
    print(f"Reality: not {weather}")

# Match-case (seperti switch-case)
day = 4
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day")

# While loop
number = 2
while number < 10:
    if number % 2 == 1:
        print("Bilangan ganjil")
    else:
        print(number)
    number += 1

# For loop
handphones = ['xiaomi', 'samsung', 'blackberry', 'apple', 'huawei']

for handphone in handphones:
    if handphone == 'samsung':
        print(f"{handphone} dengan kualitas tinggi")
    elif handphone == 'apple':
        print(f"{handphone} handphone dengan tampilan bagus")
    else:
        print(handphone)
