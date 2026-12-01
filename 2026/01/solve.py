from collections import Counter

input = [l[:-1] for l in open('input.txt','r').readlines()]
counts = Counter()

for line in input:
    counts[line] += 1

counts = list(counts.items())
counts.sort(key=lambda t: t[1])

res = 1
# for (num, _) in counts[-3:]:
#     res *= int(num)
for (num, _) in counts[:3]:
    res *= int(num)
print(res)