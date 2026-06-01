print(  "******calculator******")
print("\n")
8
num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))
print("enter the operation you want to perform: 1 for Addition\n, 2 for Subtraction\n, 3 for Multiplication\n, 4 for Division")

entered_number = int(input("enter the number form 1 to 4:"))
if entered_number == 1:
    print("sum of num1 and num2 is", num1 + num2)
elif entered_number == 2:
    print("difference of num1 and num2 is", num1 - num2)    
elif entered_number == 3:
    print("product of num1 and num2 is", num1 * num2)    
elif entered_number == 4:
    if num2 != 0:
        print("division of num1 and num2 is", num1 / num2)    
    else:
        print("division by zero is not allowed")
else:  
    print("invalid input, please enter a number from 1 to 4")

