









with open('inp6.txt', 'r') as f:
    lines = [line.strip() for line in f]
maxpole = max(
    max(int(x) for x in pole.split('-')[1].split(','))
    for pole in lines
)

maxpole = max(maxpole, max(int(pole.split('-')[0]) for pole in lines))

connections : dict[int,list] = {i: [] for i in range(1, maxpole + 1)}

connectivity = {i: 0 for i in range(1, maxpole + 1)}

for pole in lines:
    a, b = pole.split('-')
    a = int(a)
    for nd in b.split(','):
        nd =  int(nd)
        connections[a].append(nd)
        connections[nd].append(a)
        connectivity[a] = 1 + connectivity.get(a, 0)
        connectivity[nd] = 1 + connectivity.get(nd, 0)


connections2 = {k: v.copy() for k, v in connections.items()}
# print(connections)
# print(connectivity)
print(maxpole)

i = 0

while sum(connectivity.values()) > 8:
    curr = i % maxpole + 1
    if 0 < connectivity[curr] < 3:
        ccs = connections[curr]
        for c in ccs:
            connections[c].remove(curr)
            connectivity[c] -= 1
            
        connectivity[curr] = 0

    i += 1

print()
mid = max(connectivity, key=connectivity.get)
print("Part 1: ", mid)


# Part 2
# print(connections2)

min_dist_from = {k: {i: -1 for i in range(1, maxpole + 1)} for k in range(1, 4)}

for i in range(1, 4):
    stack = [(i, 0, -1)]
    min_dist_from[i][i] = 0

    while len(stack):
        item, dist, parent = stack.pop()
        min_dist_from[i][item] = dist

        for n in connections2[item]:
            if n != parent and (dist + 1 < min_dist_from[i][n] or min_dist_from[i][n] == -1):
                stack.append((n, dist + 1, item))


print(min_dist_from[1][2], min_dist_from[2][3], min_dist_from[1][3]) 
id = mid
dists_from_id = {a : min_dist_from[a][id] for a in min_dist_from}
print(dists_from_id)

locations = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
possible_locations = {1: [], 2: [], 3: []}

for i in possible_locations:
    h = dists_from_id[i]
    v = 0

    while h >= 0:
        possible_locations[i].append((locations[i][0] + h, locations[i][1] + v))
        possible_locations[i].append((locations[i][0] - h, locations[i][1] + v))
        possible_locations[i].append((locations[i][0] + h, locations[i][1] - v))
        possible_locations[i].append((locations[i][0] - h, locations[i][1] - v))
        h -= 1
        v += 1

# print(possible_locations)

print(set(possible_locations[3]) & set(possible_locations[1]) & set(possible_locations[2]))


