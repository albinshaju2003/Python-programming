"""
read all years from years.txt and display leap years
"""

filepath="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\file\\years.txt"

fr=open(filepath,"r")

for k in fr:
    c=k.rstrip("\n")
    if int(c)%4==0 and int(c)%100!=0 or int(c)%100==0 and int(c)%400==0:
        print(int(c))