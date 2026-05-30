import os
os.system("cls" if os.name == "nt" else "clear")
sub1 = float(input("Enter marks of subject 1: "))
sub2 = float(input("Enter marks of subject 2: "))
sub3 = float(input("Enter marks of subject 3: "))
sub4 = float(input("Enter marks of subject 4: "))
sub5 = float(input("Enter marks of subject 5: "))
t = sub1 + sub2 + sub3 + sub4 + sub5
p = t / 5
print("Total marks =", t)
print("Percentage =", str(p) + "%")
if p>= 60:
    print("First Division")
elif p>= 45:
    print("Second Division")
elif p>= 33:
    print("Third Division")
else:
    print("Fail")