weight=int(input("enter the weight in kg"))
height=float(input("enter the height in meter"))

height_meter=height/100
bmi=weight/(height_meter**2)
bmi=round(bmi,2)
print("the bmi is",bmi)