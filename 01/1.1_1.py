from collections import Counter
import math
print(list(math.prod(sorted(counts, key=lambda x: counts[x], reverse=True)[:3]) for counts in [Counter([int(l) for l in open("input.txt", "r").readlines()])])[0])

test = {}
test2 = {i: test2[i] + 1 for i in range(5) if i in test2}

# for n in input_data:
#     counts_dict.setdefault(n, 0)
#     counts_dict[n] += 1

# print(counts_dict)
# max_v = sorted(counts_dict, key=lambda x: counts_dict[x], reverse=True)[:3]

# prod = 1
# for v in max_v:
#     prod *= v


# print(prod)

