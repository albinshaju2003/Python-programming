num=[10,12,0,14,15,0,16,17,0]

pos1=int(input("enter position 1"))

pos2=int(input("enter position 2"))


try:
    result=num[pos1]//num[pos2]
    print(result)

except Exception as e:
    print(e)    


