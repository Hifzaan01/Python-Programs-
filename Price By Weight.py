import os
os.system("cls" if os.name == "nt" else "clear")
print("Weight(kg)   Rate(Per kg)")
print("Upto 10kg    Rs. 150")
print("Next 10kg    Rs. 175")
print("Next 20kg    Rs. 200")
print("Above 40kg   Rs. 250")
w = float(input("Enter the weight of the item (in kg): "))
if w <= 10:
    print("Total Price: Rs.", w * 150)
elif w <= 20:
    print("Total Price: Rs.", (10 * 150) + (w - 10) * 175)
elif w <= 40:
    print("Total Price: Rs.", (10 * 150) + (10 * 175) + (w - 20) * 200)
else:
    print("Total Price: Rs.", (10 * 150) + (10 * 175) + (20 * 200) + (w - 40) * 250)