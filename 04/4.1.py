def compare_barcodes(bar1, bar2):
    for i in range(min(len(bar1), len(bar2))):
        if not (bar1[i] == bar2[i] or bar1[i] == "?" or bar2[i] == "?"):
            return False
    return True

def find_length(barcode):
    for l in range(1, len(barcode) + 1):
        splt = [""] * (len(barcode) // l + 1)
        for i in range(len(barcode)):
            splt[i // l] += barcode[i]

        good = True
        for bar1 in splt:
            for bar2 in splt:
                if not compare_barcodes(bar1, bar2):
                    good = False
                    break
            if not good:
                break

        if good:
            return l

with open("input.txt", "r") as input_file:
    barcodes = [l.strip() for l in input_file.readlines()]

lengths = []
for barcode in barcodes:
    leng = find_length(barcode)
    lengths.append(leng)

print(sum(lengths))
