with open('input.txt', 'r') as f:
    lines = f.readlines()

dico = {}
res = []

for elt in lines:
    dico[int(elt)] = dico.get(int(elt), 0) + 1

for i in range(3):
    key_max = max(dico, key=dico.get)
    res.append(key_max)
    del dico[key_max]

print(res[0] * res[1] * res[2])