with open("day-3/input.txt", "r") as f:
    data = f.read().split("\n")

# get trees pos
pos_tree = []
for i, row in enumerate(data):
    pos_tree.append([])
    for j, pos in enumerate(list(row)):
        if pos == "#":
            pos_tree[i].append(j)

# find potential squares, stored by rows
# store :
#    - x coord (pot_squares[0])
#    - square length (pot_squares[1])
pot_squares = []
for i, row in enumerate(pos_tree):
    pot_squares.append([])
    for j, pos in enumerate(row[:-1]):
        for npos in row[j+1:]:
            length = npos - pos
            pot_squares[i].append((pos, length))

# checks if potential square exists
# a potential square exists if (+ length) rows after we find the same potentiel square
count = 0
for i,row in enumerate(pot_squares[:-1]):
    for pot in row:
        if (i+pot[1] < len(data)) and pot in pot_squares[i+pot[1]]:
            count += 1

print(count)