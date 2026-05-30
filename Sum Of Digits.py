import os
os.system("cls" if os.name == "nt" else "clear")
n = int(input("Enter The Number: "))
r = 0
while n!= 0:
    r = r + n % 10
    n = n // 10
print("Sum of Digits is:", r)