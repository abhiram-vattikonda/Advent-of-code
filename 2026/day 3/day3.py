
with open('inp3.txt', 'r') as f:
    lines = f.readlines()

n = len(lines)
sqs1 = 0
sqs2 = 0


for p, row in enumerate(lines):
    for i, l in enumerate(row):
        if l == '#':
            # print(p, i)
            for addlen in range(1, n):
                
                hdiff = addlen
                vdiff = 0

                
                # while (hdiff >= vdiff):
                while (hdiff != 0):
                    # print(p, i, addlen, hdiff, vdiff)
                    if (p + vdiff + hdiff < n and i + hdiff < n and i - vdiff >= 0 and
                        lines[p + vdiff][i + hdiff] == '#' and 
                        lines[p + hdiff][i - vdiff] == '#' and 
                        lines[p + vdiff + hdiff][i + hdiff - vdiff] == '#'):
                        # print("R: ", p, i, p + vdiff, i + hdiff, p + hdiff, i - vdiff)
                        if hdiff == 0 or vdiff == 0:
                            sqs1 += 1
                        sqs2 += 1

                    hdiff -= 1
                    vdiff += 1

                vdiff = addlen - 1
                hdiff = 1



print("Part 1: ", sqs1)

print("Part 2: ", sqs2)


