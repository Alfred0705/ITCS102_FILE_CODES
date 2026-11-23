def my_factorial(sagot):
    fact = 1
    for x in range(sagot, 0 , -1):
        fact *= x
    return fact 

def greet(name):
    greet = "hi " + name
    print(greet)

def box(num):
    for x in range(num+1):
        for y in range(num+1):
            if x == 0 or y == 0 or x == num or y == num:
                print(y, end =" ")
            else:
                print(" ", end =" ")
        print ()

print("output", my_factorial(5))

greet("alfred")

box(7)