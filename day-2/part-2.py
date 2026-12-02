with open("day-2/input.txt", "r") as f:
    data = list(f.read().strip())

ref_pos = ["r", "o", "y", "g", "b", "v"]

# sorting data
order = ["r"] + ref_pos[1:][::-1]
data.sort(key=lambda x: order.index(x))

# initial pos "r"
data = ["r"] + data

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
