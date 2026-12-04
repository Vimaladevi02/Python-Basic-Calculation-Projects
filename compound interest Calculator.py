print("COMPOUND INTEREST CALCULATOR")
principal=float(input("Enter Principal Amount: "))
rate=float(input("Enter Rate of Interest: "))
time=float(input("Enter Time in Years: "))

amount=principal* (1+rate/100)** time
interest=amount-principal

print("Compound Interest =",interest)
print("Total Amount =",amount)
