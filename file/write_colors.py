colors=["red","blue","green","orange"]
filepath="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\file\\colors.txt"
fw=open(filepath,"w")

for i in colors:
    fw.write(i+"\n")