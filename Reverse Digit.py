import os
os.system("cls" if os.name == "nt" else "clear")
n = int(input("Enter The Number To Reverse: "))
x = 0
while n!=0:
    x = (x*10) + n%10
    n =  n//10
print("Reversed Number is:", x)

