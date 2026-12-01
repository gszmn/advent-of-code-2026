counts_dict = dict()
with open("input.txt", "r") as input_file:
    input_data = [int(l) for l in input_file.readlines()]

for n in input_data:
    counts_dict.setdefault(n, 0)
    counts_dict[n] += 1

print(counts_dict)
max_v = sorted(counts_dict, key=lambda x: counts_dict[x], reverse=True)[:3]

prod = 1
for v in max_v:
    prod *= v


print(prod)

