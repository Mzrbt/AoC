with open('input.txt', 'r') as f:
    init_line = list(f.readline())

pattern = ['r', 'o', 'y', 'g', 'b', 'v']
ind = 0
dist = 0

dico = {}
for elt in init_line:
    dico[elt] = dico.get(elt, 0) + 1

line = []
for i in range(6):
    if pattern[(6 - i) % 6] in dico.keys():
        for j in range(dico[pattern[(6 - i) % 6]]):
            line.append(pattern[(6 - i) % 6])

print(line)

for l in line:
    i = pattern.index(l) - ind
    if i <= 0:
        dist += i + 6
        if i < 0:
            ind += i
    else:
        dist += i
        ind = pattern.index(l)

print(dist)
