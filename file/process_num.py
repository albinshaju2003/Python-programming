num=[4,6,2,8,6,9,3,2,1,7]
odd_path="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\file\\odd_num.txt"

even_path="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\file\\even_num.txt"

fodd=open(odd_path,"w")
feven=open(even_path,"w")

for n in num:
    if n%2==0:
        feven.write(str(n)+"\n")

    else:
        fodd.write(str(n)+"\n")