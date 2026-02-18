num1 = int(input("Value 1: "))
num2 = int(input("Value 2: "))
opr = input("operator: ")

if opr == "+":
    print("Result = ", num1 + num2)
elif opr == "-":
    print("Result = ", num1 - num2)
elif opr == "*":
    print("Result = ", num1 * num2)
elif opr == "/":
    if num2 == 0:
        print("Erro: Division by zero is not possible")
    else:
        print("Result = ", num1 / num2)
else:
    print("Invalid Operator. Please use +, -, *, or / .")