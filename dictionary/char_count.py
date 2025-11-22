text="abcbcdbcd"
# display character count
count={}
for ch in text:
    if ch in count:
        count[ch]+=1
    else:
        count[ch]=1

for k,v in count.items():
    print(k,":",v)            
