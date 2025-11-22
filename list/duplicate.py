duplicate=[]
num=[4,6,2,7,2,5,7,5]
num.sort()
for current in range(len(num)-1):
    next=current+1
    difference=num[next]-num[current]
    if(difference==0 and num[next] not in duplicate):
        duplicate.append(num[next])


print(duplicate)        