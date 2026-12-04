from collections import defaultdict
input = [l[:-1] for l in open('input.txt','r').readlines()]

def fewest_instructions(line):
    for res in range(1, len(line) + 1):
        colors = defaultdict(set)
        for (i, color) in enumerate(line):
            if color == '?':
                continue
            colors[i % res].add(color)

        if all([len(s) == 1 for s in colors.values()]):
            return res
    raise Exception('couldnt find it')

total = 0
for line in input:
    total += fewest_instructions(line)
print(total)

input = ''.join(input)
print(fewest_instructions(input))