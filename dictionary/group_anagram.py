words=["listen","act","post","earth","silent","cat","stop","heart"]
sort=[]
for w in words:
    sort.append("".join(sorted(w)))


# print(sort)    

for i in range(len(sort)):
    for j in range(i+1,len(sort)):
        if sort[i]==sort[j]:
            print(words[i],words[j])



    # or


    words=["listen","act","post","earth","silent","cat","stop","heart"]

# {listen:silent, act:cat ,post:stop}

anagram={}
for word in words:
    sorted_word="".join(sorted(word))
    if sorted_word not in anagram:
        anagram[sorted_word]=[word]

    else:
        anagram[sorted_word].append(word)
print(anagram)    