num=[10,12,0,14,15,0,16,17,0]

pos1=int(input("enter position 1"))

pos2=int(input("enter position 2"))

try:
    num1=num[pos1]
    num2=num[pos2]


    try:
        result=num1//num2
        print(result)

    except ZeroDivisionError as ex:
        print(ex)

except IndexError as ew:
    print(ew)   


finally:
    print("writing to file")

    print("database commit")
