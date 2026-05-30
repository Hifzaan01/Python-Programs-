import os
os.system("cls" if os.name == "nt" else "clear")
n1 = int(input("Enter The Starting Number of The Table: "))
n2 = int(input("Enter The Ending Number of The Table: "))  
for t in range(n1, n2 + 1):
    for a in range(1, 11):
        print(t, "x", a, "=", t * a)
    print()