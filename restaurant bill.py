<<<<<<< HEAD
name = input("Enter customer name: ")

print("1. Pizza - 150")
print("2. Burger - 100")
print("3. Coffee - 50")

choice = int(input("Enter choice: "))
qty = int(input("Enter quantity: "))

if choice == 1:
    item = "Pizza"
    price = 150
elif choice == 2:
    item = "Burger"
    price = 100
else:
    item = "Coffee"
    price = 50

total = price * qty
discount = total * 5 / 100
bill = total - discount

print("Customer:", name)
print("Food:", item)
print("Quantity:", qty)
print("Final Bill:", bill)
=======
name = input("Enter customer name: ")

print("1. Pizza - 150")
print("2. Burger - 100")
print("3. Coffee - 50")

choice = int(input("Enter choice: "))
qty = int(input("Enter quantity: "))

if choice == 1:
    item = "Pizza"
    price = 150
elif choice == 2:
    item = "Burger"
    price = 100
else:
    item = "Coffee"
    price = 50

total = price * qty
discount = total * 5 / 100
bill = total - discount

print("Customer:", name)
print("Food:", item)
print("Quantity:", qty)
print("Final Bill:", bill)
print("Discount (5%):",discount)
>>>>>>> f94d746a7553e2c1ab1273bee2889774bff67489
