from collections import Counter

with open('inp1.txt', 'r') as f:
    lines = f.readlines()

lines = [int(x) for x in lines]

l = Counter(lines)
mul1 = mul2 = 1
k = len(l)

# print(l)
for i, (n, c) in enumerate(l.most_common()):
    if i <= 2:
        mul1 *= n
    if i >= k - 3:
        mul2 *= n

print(mul1)
print(mul2)
