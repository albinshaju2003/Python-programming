"""
lambda funs are 
"""
n1=2
n2=6
max2=lambda n1,n2:max(n1,n2)

print(max2(5,8))


is_even=lambda n: True if n%2==0 else False
print(is_even(5))

is_odd=lambda n :n%2!=0
print(is_odd(5))

is_neg=lambda n : n<0

print(is_neg(-4))

is_pos=lambda n :n>0
print(is_pos(-8))

n=['A','H','P','P','H','P','O']
num=lambda n: len(n)

print(num(n))