# [1,3,4]

num=[1,2,3,4,5,6]

num.sort()

for i in range(len(num)-1):
    j=i+1
    if (num[j]-num[i])!=1:
        number=num[i]+1
        print(number)
        break
    elif(num[j]==num[-1]):
        print(num[-1]+1)

