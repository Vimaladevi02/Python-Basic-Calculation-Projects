print("SIMPLE INTEREST CALCULATOR")
principal =float(input("Enter Principal Amount: "))
rate =float(input("Enter Rate of Interest: "))
time =float(input("Enter Time in Years: "))

interest=(principal*rate * time) / 100
amount=principal + interest

print("Simple Interest =",interest)
print("Total Amount =", amount)
