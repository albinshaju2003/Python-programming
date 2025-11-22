def is_prime(n):
    flag="prime"
    for i in range(2,n):
        if n%i==0:
            flag="not prime"
            break
    return flag   
# n=int(input("enter num"))
# print(n," is ",is_prime(n))


def upto_limit(limit):
    for num in range(1,limit+1):
        if is_prime(num)=="prime":
            print(num)

upto_limit(30)              
        

