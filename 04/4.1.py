from collections import Counter
import itertools

with open("input.txt", "r") as input_file:
    barcodes = [l.strip() for l in input_file.readlines()]

# roygbv
colors = ["r", "o", "y", "g", "b", "v"]

def check_barcode(gen, target):
    i = 0
    for c in target:
        if c != "?" and gen[i] != c:
            return False
        i += 1
        i %= len(gen)
    return True

print(check_barcode("vr", barcodes[1]))

lengths = []
for index, barcode in enumerate(barcodes):
    counter = Counter(barcode)
    l = 1
    while True:
        combs = itertools.combinations_with_replacement(colors, l)
        found = False
        # print(l)

        for comb in combs:
            perms = itertools.permutations(comb)
            for perm in perms:
                if check_barcode(perm, barcode):
                    print(l, index)
                    lengths.append(l)
                    found = True
                    break
            if found:
                break
        if found:
            break

        l += 1
                
print(lengths)
print(sum(lengths))