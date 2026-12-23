units = int(input("Enter electricity units: "))

if units <= 200:
    bill = units * 0.50

elif units <= 400:
    bill = (200 * 0.50) + (units - 200) * 0.65 + 100

elif units <= 600:
    bill = (200 * 0.50) + (200 * 0.65) + (units - 400) * 0.80 + 200

else:
    bill = (200 * 0.50) + (200 * 0.65) + (200 * 0.80) + (units - 600) * 1.00 + 425

print("Electricity Bill =", bill)


