"""
list comprehension is the easy way to create a list from iterable
syntax:
squares=[return_value iteration condition]
"""

arr=[30,4,2,4,5,6,8,4]

cubes=[i**3 for i in arr]

print(cubes)

num_p5=[num+5 for num in arr]
print(num_p5)

num_gt=[num for num in arr if num>25]
print(num_gt)