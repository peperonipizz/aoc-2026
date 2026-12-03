with open("day-3/input.txt", "r") as f:
    data = f.read().split("\n")

# get trees pos
pos_tree = []
for i, row in enumerate(data):
    for j, pos in enumerate(list(row)):
        if pos == "#":
            pos_tree.append((i,j))

# find potential squares
count = 0
for i, pos_pot in enumerate(pos_tree):
    print(f"{pos_pot =}")
    pot_squares = []
    for pos_oth in pos_tree[i+1:]:
        length = (pos_oth[0] - pos_pot[0], pos_oth[1] - pos_pot[1])
        if 0 in length or length[0] == length[1]:     # keep only potential squares
            pot_squares.append(length)
    print(pot_squares)
    for length in pot_squares:
        if length[0] == 0:
            if (length[1], 0) in pot_squares and (length[1], length[1]) in pot_squares:
                count+= 1
            
print(count)