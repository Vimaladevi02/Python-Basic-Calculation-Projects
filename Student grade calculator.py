print("Student Grade Calculator")
name=input("Enter Student Name:")
tamil=int(input("Enter Tamil Mark:"))
eng=int(input("Enter English Mark:"))
maths=int(input("Enter Maths Mark:"))
sci=int(input("Enter Science Mark:"))
soc=int(input("Enter Social Science Mark:"))

totalmarks=(tamil+eng+maths+sci+soc)
average=(totalmarks/500)*100

if average>=90:
    grade="A+"
elif average>=80:
    grade="A"
elif average>=70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"
if average >= 50:
    result = "PASS"
else:
    result = "FAIL"

print("Student Name:",name)
print("Total Marks:",totalmarks)
print("Average:",average)
print("Grade:",grade)
print("Result:",result)
