print("BMI CALCULATOR")
weight=int(input("Enter your weight in kg:"))
height=float(input("Enter your height in meters:"))
calculate=weight/(height*height)
if(calculate<18.5):
    print("you are in the underwight category")
elif(calculate<=24.9):
    print("you are in the Normal wight category")
elif(calculate<=29.9):
     print("you are in the over wight category")
elif(calculate>=30):
     print("you are in the obesity category")
else:
    print("invalid weight and height")
