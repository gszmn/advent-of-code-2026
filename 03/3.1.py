with open("input.txt", "r") as input_file:
    tree_map = [[c for c in l.strip()] for l in input_file.readlines()]

# i - row index
# j - column index
# k - square size
l = len(tree_map)
squares = 0
for i in range(l):
    for j in range(l):
        for k in range(1, min(l - i, l - j)):
            lu = tree_map[i][j]
            ru = tree_map[i][j+k]
            ll = tree_map[i+k][j]
            rl = tree_map[i+k][j+k]

            if all((lu == "#", ru == "#", ll == "#", rl == "#")):
                squares += 1

print(squares)
