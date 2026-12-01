choice = input("Use one number or two? Enter 1 or 2:")

if choice == "1":
    num1 = int(input("Enter first number: "))
    x = int(input("Enter the power: "))
    print(num1**x)

elif choice == "2":
     num1 = int(input("Enter the first number: "))
     operation = input("choose *, / or +:")
     num2 = int(input("Enter the second number: "))


     if operation == "*":
        print(num1 * num2)
     elif operation == "-":
           print(num1 - num2)

     elif operation == "+":
          print(num1 + num2)

     elif operation == "/":
        if num2 == 0:
           print("Cannot divide by zero")
        else:
             print(num1/num2)
     else:
          print("Unknown operation")

else:
     print("Please choose 1 or 2.")






