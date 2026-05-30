import os
os.system("cls" if os.name == "nt" else "clear")
n = int(input("Enter a number to check if it's prime: "))
is_prime = True
if n > 1:
    for x in range(2, int(n**0.5) + 1):
        if n % x == 0:
            is_prime = False
            break
    if is_prime:
        print(n, "is a prime number")
    else:
        print(n, "is not a prime number")
else:
    print(n, "is not a prime number")