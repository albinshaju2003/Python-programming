from copy import copy

sharma=["white","black","green"]

varma=copy(sharma)
# shallow copy creates a new object but does not copy the nested objects
varma[0]="orange"
print(sharma)
print(varma)