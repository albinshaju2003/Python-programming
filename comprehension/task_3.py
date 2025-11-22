arr=[10,11,12,13,14,15,16,17]
oddeven={}

oddeven={key:"even" if key % 2==0 else "odd" for key in arr }
print(oddeven)