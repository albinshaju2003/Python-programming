gender=input("Enter your gender (M/F): ")
age=int(input("Enter your age: "))
weight=int(input("Enter your weight in kg: "))
height=int(input("Enter your height in cm: "))

activity_level=1.2

"""
the basal metabolic rate (BMR)

10*weight(kg) + 6.25*height(cm) - 5*age(y) + 5 (for men) 
10*weight(kg) + 6.25*height(cm) - 5*age(y) - 161 (for women)
"""

if gender.upper() == "M":
    bmr = 10 * weight + 6.25 * height - 5 * age + 5
else:
    bmr = 10 * weight + 6.25 * height - 5 * age - 161

calories_needed = bmr * activity_level

print(f"Your BMR is: {bmr:.2f} calories/day")