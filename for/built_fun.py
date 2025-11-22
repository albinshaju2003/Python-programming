num=5
st="albin"
stw=st.upper()
stre=stw.lower()
cap=stre.capitalize()
cse=cap.casefold()
sto=st.isalnum()
stp=st.isdigit()
stu=st.isalpha()

print(stw,stre,cap,cse,sto,stp,stu)

yt="luminartechnolab1"

print(yt.index("lab"))
print(yt[5])
print(yt.count("a"))
print(yt.startswith("luminarr"))
print(yt.endswith("b1"))
print(yt.strip("r1"))
print(yt.lstrip("lumr"))
print(yt.rstrip("kh1"))