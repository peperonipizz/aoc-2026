with open("day-2/input.txt", "r") as f:
    data = list(f.read().strip())

# initial pos "r"
data = ["r"] + data
ref_pos = ["r", "o", "y", "g", "b", "v"]

distance = 0
for cwp, nwp in zip(data[:-1], data[1:]):
    if cwp == nwp:
        step = len(ref_pos)
    else:
        icurr = ref_pos.index(cwp)
        inext = ref_pos.index(nwp)
        step = (inext - icurr) % len(ref_pos)
    distance += step

print(distance)
