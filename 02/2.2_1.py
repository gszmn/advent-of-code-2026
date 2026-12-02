colors_dist = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
colors_dist_rev = {colors_dist[k]: k for k in colors_dist}

with open("input.txt", "r") as input_file:
    orig_program = [colors_dist[c] for c in input_file.read().strip()]

program_copy = orig_program.copy()
new_program = []

curr_col = 0
total_dist = 0

while len(program_copy) > 0:
    if curr_col in program_copy:
        col_to_add = curr_col
    else:
        col_to_add = curr_col
        while col_to_add not in program_copy:
            col_to_add = (col_to_add + 5) % 6
    new_program.append(col_to_add)
    program_copy.remove(col_to_add)
    if curr_col == col_to_add:
        total_dist += 6
    else:
        total_dist += (col_to_add - curr_col + 6) % 6
    curr_col = col_to_add

print(total_dist)
print("".join([colors_dist_rev[c] for c in new_program]))
