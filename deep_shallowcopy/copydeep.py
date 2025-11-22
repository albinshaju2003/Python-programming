from copy import copy,deepcopy

basith=[["biriyani"],["cucumber"],["orange"],["pizza","burger"]]

renjith=deepcopy(basith)

# deepcopy creates new object and recursively copies all inner objects

basith[3][0]="pastha"

print(basith)
print(renjith)