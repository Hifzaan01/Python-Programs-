import os
os.system("cls" if os.name == "nt" else "clear")

while True:

    print("1-ADD")
    print("2-SUBTRACT")
    print("3-MULTIPLY")
    print("4-DIVIDE")
    x = int(input("Enter Your Choice: "))
    if x>0 and x<5:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if x==1:
            print("Result =", num1 + num2)
        elif x==2:
            print("Result =", num1 - num2)
        elif x==3:
            print("Result =", num1 * num2)
        elif x==4:
            if num2 != 0:
                print("Result =", num1 / num2)
            else:
                print("Error: Division by zero is not allowed.")
    else:
        print("Invalid Number")

    choice = input("Calculate again? (yes/no): ")
    if choice == "no":
        break