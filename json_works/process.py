from json import load

file_path="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\json_works\\movies.json"

fr=open(file_path,"r")

movielist=load(fr)

# print(movielist)

for m in movielist:
    print(m.get("name"),m.get("collection"))