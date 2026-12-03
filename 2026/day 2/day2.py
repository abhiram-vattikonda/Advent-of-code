from collections import Counter


with open('inp2.txt', 'r') as f:
    prog = f.readline()

key = {0 : 'r', 1: 'o', 2 : 'y', 3 : 'g', 4 : 'b', 5 : 'v'}

# Part 1
currkey = 0
plen = len(prog)
currp = 0

while (currp < plen):

    currkey += 1
    while(key[currkey % 6] != prog[currp]):
        currkey += 1

    currp += 1

print("Part 1: ", currkey)


# Part 2
c = Counter(prog)
# print(c)
currkey = 0
currp = 0
while (currp < plen):
    # print(currkey)
    if(c[key[currkey % 6]] != 0):
        c[key[currkey % 6]] -= 1
        currkey += 6
        currp += 1
        continue

    for i in range(1, 6):
        if (c[key[(currkey - i) % 6]] != 0):
            c[key[(currkey - i) % 6]] -= 1
            currkey += (6 - i)
            currp += 1
            break

    


print("Part 2: ", currkey)