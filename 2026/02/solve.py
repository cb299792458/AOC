input = [l[:-1] for l in open('input.txt','r').readlines()]
input = input[0]

colors = 'roygbv'

def solve(instructions):
    index = 0
    for c in instructions:
        index += 1
        while colors[index % len(colors)] != c:
            index += 1

    print(index)

solve(input)

backwards = 'rvbgyo'
input = [c for c in input]
input.sort(key=lambda c: backwards.index(c))

solve(''.join(input))