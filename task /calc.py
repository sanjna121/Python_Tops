
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

choice = input("Enter choice (1, 2, 3, 4): ")

match choice:
    case 1:
        print("addition :" , a + b)

    case 2:
        print("subtraction :" ,  a - b)

    case 3:
        print("multi :" , a * b)

    case 4:
        print("div :" , a / b)

    case _:
        print("Invalid operator")
