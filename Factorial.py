import os
os.system("cls" if os.name == "nt" else "clear")
n = int(input("Enter Two Digit Number For Factorial: "))
f = 1
for x in range (n,0,-1):
    f = f * x
print("Factorial of", n, "is", f)