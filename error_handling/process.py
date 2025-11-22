fileread="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\error_handling\\numbers.txt"

filewrite="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\error_handling\\destination.txt"


fr=open(fileread,"r")

fw=open(filewrite,"w")

listed=[]
maxnum=0
minnum=0
total=0
try:
    for l in fr:
        num=int(l.rstrip("\n"))
        listed.append(num)
        fw.append(l)

    listmax=max(listed)
    listmin=min(listed)
    total=sum(listed)
    print(listmax,listmin,total)
      
except Exception as e:
    print(e)
     







