items=["apple","avacado","beetroot","brinjal","carrot","cucumber"]

item_dict={}

for word in items:
    first_char=word[0]

    if first_char not in item_dict:
        item_dict[first_char]=[word]

    else:
        item_dict[first_char].append(i)   





# movies={lokah:2025, kanthara:2025, hridayapooorvam:2025:golam:2024}