shirts = [
  { "id": 1, "title": "Classic White Shirt", "brand": "Allen Solly", "price": 1499, "sizes": ["S", "M", "L", "XL"] },
  { "id": 2, "title": "Slim Fit Denim Shirt", "brand": "Levi's", "price": 2299, "sizes": ["M", "L", "XL"] },
  { "id": 3, "title": "Casual Checked Shirt", "brand": "U.S. Polo Assn.", "price": 1799, "sizes": ["S", "M", "L"] },
  { "id": 4, "title": "Formal Blue Shirt", "brand": "Van Heusen", "price": 1999, "sizes": ["M", "L", "XL", "XXL"] },
  { "id": 5, "title": "Printed Cotton Shirt", "brand": "Flying Machine", "price": 1299, "sizes": ["S", "M", "L"] },
  { "id": 6, "title": "Black Party Shirt", "brand": "Peter England", "price": 1599, "sizes": ["M", "L", "XL"] },
  { "id": 7, "title": "Linen Striped Shirt", "brand": "Raymond", "price": 2499, "sizes": ["S", "M", "L", "XL"] },
  { "id": 8, "title": "Half Sleeve Polo Shirt", "brand": "Tommy Hilfiger", "price": 2699, "sizes": ["M", "L"] },
  { "id": 9, "title": "Checked Flannel Shirt", "brand": "H&M", "price": 1399, "sizes": ["S", "M", "L", "XL"] },
  { "id": 10, "title": "Casual Printed Shirt", "brand": "Zara", "price": 1899, "sizes": ["S", "M","L","XL"]} 
] 

# display all shirt title
all_title=[s.get("title") for s in shirts ]
# print(all_title)

# display all shirt sizes
all_sizes= {size for s in shirts for size in s.get("sizes")}
# print(all_sizes)

# display shirts whose price > 1500
shirt_gt=[gt.get("title") for gt in shirts if gt.get("price")>1500]
# print(shirt_gt)

# display shirts available in Size S
small_shirts=[s.get("title") for s in shirts if "S" in s.get("sizes")]
# print(small_shirts)

# display brands where price gt 1500 and size not available in XL
brands=[b.get("brand") for b in shirts if b.get("price")>1500 and  "XL" not in b.get("sizes")]
# print(brands)

# display costly shirt
all_prices=max([b.get("price") for b in shirts])
# print(all_prices)
costliest=[s.get("title") for s in shirts if s.get("price")==all_prices]
# print(costliest)

# display size along with count of shirt
shirt_sizes=[avsize for s in shirts for avsize in s.get("sizes")]
# print(shirt_sizes)

num_size={s:shirt_sizes.count(s) for s in shirt_sizes}
print(num_size)