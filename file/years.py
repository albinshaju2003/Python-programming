"""
write all years from 1890 2025
"""

filepath="C:\\Users\\albin\\OneDrive\\Desktop\\Developer_journey\\python_works\\file\\years.txt"

fw=open(filepath,"w")

for i in range(1890,2025):
    fw.write(str(i)+"\n")