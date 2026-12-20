
operation = input("please enter an operation (+, -, *, /)")
number1 = float(input("enter the first number : "))
number2 = float(input("enter the second number : "))

if (operation == '+'):
    result = number1 + number2 
elif (operation == '-'):
    result = number1 - number2
elif (operation == '*'):
    result = number1 * number2
elif (operation == '/'):
    result = number1 / number2

print (f"the result is {result}")




