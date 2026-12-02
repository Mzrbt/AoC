with open('input.txt', 'r') as f:
    line = list(f.readline())

pattern = ['r', 'o', 'y', 'g', 'b', 'v']
ind = 0
dist = 0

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