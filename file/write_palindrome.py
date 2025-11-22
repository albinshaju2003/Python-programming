words=["hello","hai","madam","neveroddoreven","cricket","malayalam","steponnopets"]

filepath="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\file\\panidromes.txt"

fw=open(filepath,"w")

for word in words:
    if word==word[::-1]:
        fw.write(word+"\n")
