from json import load

filepath="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\json_works\\companies.json"

fr=open(filepath,"r")

companies=load(fr)

all_company=[c.get("name")  for c in companies]

# print(all_company)



# display companies where employees  > 15k

# employee=[c.get("name") for c in companies if c.get("employee")>15000]
# print(employee)

# companies founded after 1991

after_year_1991=[c.get("name")  for c in companies if c.get("founded")>1991]

# print(after_year_1991)

comapany_employees={c.get("name"):c.get("employees") for c in companies}

# print(comapany_employees)

# produce new dictionary with name as key and count of products as value

product={p.get("name"):len(p.get("products")) for p in companies}
# print(product)

# comapny of tiktok

tiktok=[t.get("name") for t in companies if "TikTok" in t.get("products") ]

print(tiktok)