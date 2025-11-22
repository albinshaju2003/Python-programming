words=["hai","hello","hai"]
upper=[]
for w in words:
    upper.append(w.upper())

print(upper)

uppper=[w.upper() for w in words]
print(uppper)

# create a new dictionary from words set word as key and value as length of the word

length={w:len(w) for w in words}
print(length)



