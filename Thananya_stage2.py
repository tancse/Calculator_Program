num1 = int(input("Value 1: "))
num2 = int(input("Value 2: "))
opr = input("operator: ")
res = 0
if opr == "+":
    res = num1 + num2
elif opr == "-":
    res = num1 - num2
elif opr == "*":
    res = num1 * num2
elif opr == "/":
    if num2 == 0:
        print("Erro: Division by zero is not possible")
    else:
        res = num1 / num2
else:
    print("Invalid Operator. Please use +, -, *, or / .")

if res > 0:
    print("Result = ", res, "\npositive")
elif res < 0:
    print("Result = ", res, "\nnegative")
else:
    print("Result = ", res, "\nzero")