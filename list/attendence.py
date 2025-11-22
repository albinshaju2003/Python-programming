attendence=['A','H','P','P','H','P','O']
count=0
attendence[3]='A'
for i in attendence:
    if(i=="A"):
        print("Absent")
    elif(i=='O'):
        print("Online")
    elif(i=='H'):
        print("Holiday")
        count+=1
    elif(i=='P'):
        print("Present") 
print("holiday count is :",count)        
