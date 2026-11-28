num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
ch=input("Enter operation (+, -, *, /, %): ")
match ch:
    case '+':
        print(num1+num2)
    case '-':
        print(num1-num2)
    case '*':
        print(num1*num2)
    case '/':
        if num2==0:
            print("Division by zero is not allowed")
        else:
            print(num1/num2)
    case '%':
        if num2==0:
            print("Division by zero is not allowed")
        else:
            print(num1%num2)
    case _:
        print("Invalid operation")