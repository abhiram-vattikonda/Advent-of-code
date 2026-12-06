
def find(i, line, min_req_per_b):
    sum = 0
    lp = 0
    ins = line[:min_req_per_b[i]]
    inslen = min_req_per_b[i]
    currins = 0

    if inslen == 0:
        sum = 1
        return sum

    while (lp < len(line)):
        if line[lp] == '?':
            lp += 1
            currins += 1
            continue

        if ins[currins % inslen] != '?' and line[lp] != ins[currins % inslen]:
            lp = 0
            ins = line[: inslen+1]
            inslen += 1
            currins = 0

        elif ins[currins % inslen] == '?' and line[lp] != '?':
            ch = list(ins)
            ch[currins % inslen] = line[lp]
            ins = "".join(ch)
            
            lp += 1
            currins += 1

        else:
            lp += 1
            currins += 1


    # print("line: ", line, ", count: ", inslen)
    sum = inslen
    return sum



with open('inp4.txt', 'r') as f:
    lines = [line.strip() for line in f]


min_req_per_b = [len({z for z in x if z != '?'}) for x in lines]

# print(min_req_per_b)

sum = 0

for i, line in enumerate(lines):

    sum += find(i, line, min_req_per_b)

print("Part 1: ", sum)


lines = "".join(lines)
sum = 0
min_req = [len({z for z in lines if z != '?'})]

# print(lines)
sum = find(0, lines, min_req)

print("Part 2: ", sum)