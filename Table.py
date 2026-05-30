import os
os.system("cls" if os.name == "nt" else "clear")
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")