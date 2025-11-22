a_list=[2,7,"j"]
a_list.append("k")
print(a_list)

l=[2,8,6,0,5]
l.pop(1)
print(l)

l.insert(0,'l')
print(l)

print(l.index(6))
print(l.count('l'))
k=[]
k=l

k.append('uii')
print(l,k)
j=l.copy()

j.append(555)
print(j)
num=[1,5,3,7,5,3,8]
num.sort(reverse=True)
print(num)

# num2=[4,4,4,40,5,2,3]
# num2.extend(num)
# print(num2)

num.remove(5)
num.remove(5)

print(num)