def check_square(lu_row, lu_col, ru_row_offset, ru_col_offset):
    row_offset = ru_row_offset
    col_offset = ru_col_offset
    row = lu_row
    col = lu_col
    for _ in range(4):
        row += row_offset
        col += col_offset
        if row < 0 or row >= len(tree_map) or col < 0 or col >= len(tree_map[row]) or tree_map[row][col] != "#":
            return False
        row_offset, col_offset = col_offset, -row_offset

    return True

with open("input.txt", "r") as input_file:
    tree_map = [[c for c in l.strip()] for l in input_file.readlines()]

# i - row index
# j - column index
l = len(tree_map)
squares = 0
for i in range(l):
    for j in range(l):
        if tree_map[i][j] == "#":
            for n in range(i, l):
                for m in range(j + 1, l):
                    if tree_map[n][m] == "#":
                        row_offset = n - i
                        col_offset = m - j
                        if check_square(i, j, row_offset, col_offset):
                            squares += 1

print(squares)
