from activity23 import my_factorial
from activity23 import greet
from activity23 import box

while True:
    print("SELECT AN OPTION ")
    print("1 - Factorial")
    print("2 - Greet")
    print("3 - Box")
    print("4 - Exit")
    choose = int(input("Please type of your choose -->"))

    if choose == 1:
        print("Factorial")
        num = int(input("Enter a any number: "))
        print(my_factorial(num))

    elif choose == 2:
        print("Greetings")
        name = input("Enter a any name:  ")
        greet(name)

    elif choose == 3:
        print("BOX")
        num = int(input("Enter a box size: "))
        box(num)

    elif choose == 4:
        print("System Exit")
        break
    else:
        print("Invalid choice ")
