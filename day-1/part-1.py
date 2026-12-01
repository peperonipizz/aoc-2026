with open("day-1/input.txt", "r") as f:
    data = f.read().strip().split("\n")

counter = {k : 0 for k in data}

for k in data:
    counter[k] = data.count(k)

sorted_counter = sorted(counter.items(), key = lambda item: item[1],reverse=True )

result = 1
for i in range(3):
    result *= int(sorted_counter[i][0])

print(result)