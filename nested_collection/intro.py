"""
collection inside collection

data=[
[].[],[]
]                   list of list

data=[
{key:value},{key:value},{key:value}

]                  list of dictionary

"""

students=[
    {"id":1,"name":"basith","qualifiaction":"bca","colloege":"st joseph","pass_out_year":2025},
    {"id":2,"name":"abhin","qualifiaction":"btech","colloege":"ace","pass_out_year":2025},
    {"id":3,"name":"adarsh","qualifiaction":"bca","colloege":"amstk","pass_out_year":2025},
    {"id":4,"name":"aibin","qualifiaction":"btech","colloege":"mbits","pass_out_year":2024},
    {"id":5,"name":"alfiya","qualifiaction":"bsccs","colloege":"kmm","pass_out_year":2025},
]

# for st in students:
#     print(st.get(("name"))

all_st_names=[st.get("name") for st in students]
print(all_st_names)

all_clg_name=[st.get("college") for st in students]
# print(all_clg_name)

bca_stud=[st.get("name") for st in students if st.get("qualifiaction")=="bca" ]
print(bca_stud)

passedat_25=[st.get("name") for st in students if st.get("pass_out_year")==2025 ]
print(passedat_25)