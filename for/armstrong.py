def armstrong(n):
    num=n
    sum=0
    length=len(str(n))
    while(n!=0):
        digit=n%10
        sum=sum+digit**length
        n=n//10
    
        
    return "armstrong" if sum==num else "not armstrong"    
print("the number is ",armstrong(154))

