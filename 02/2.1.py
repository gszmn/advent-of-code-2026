colors_dist = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

with open("input.txt", "r") as input_file:
    program = [colors_dist[c] for c in input_file.read().strip()]

curr_col = 0
total_dist = 0

for target_col in program:
    if target_col == curr_col:
        total_dist += 6
    else:
        total_dist += (target_col - curr_col + 6) % 6
        # total_dist += (curr_col + len(colors_dist) - c) % len(colors_dist)
    curr_col = target_col

print(total_dist)
