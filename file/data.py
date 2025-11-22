filepath="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\file\\data.txt"

fr=open(filepath,"r")

list=[]

for line in fr:
    word=line.lower().rstrip("\n").split(" ").replace(",","").replace(".","")

    for w in word:
        list.append(w)
        print(w)