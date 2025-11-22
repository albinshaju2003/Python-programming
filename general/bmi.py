height_in_cm=int(input("Enter your height in cm: "))
weight_in_kg=int(input("Enter your weight in kg: "))
height_in_m=height_in_cm/100
bmi=weight_in_kg/(height_in_m**2)
print("Your BMI is:",bmi)