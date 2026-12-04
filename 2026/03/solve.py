input = [l[:-1] for l in open('input.txt','r').readlines()]
trees = [[c == '#' for c in line] for line in input]
(R, C) = (len(trees), len(trees[0]))

squares = 0

# # part 1
# for (r1, row) in enumerate(trees):
#     for c1 in range(C):
#         if not trees[r1][c1]:
#             continue
#         for c2 in range(c1 + 1, C):
#             if not trees[r1][c2]:
#                 continue
#             r2 = r1 + c2 - c1
#             if r2 >= R:
#                 continue
#             if trees[r2][c1] and trees[r2][c2]:
#                 squares += 1
# print(squares)

# part 2
def has_tree(r, c):
    if r < 0 or c < 0 or r >= R or c >= C:
        return False
    return trees[r][c]

tree_coordinates = []
for r in range(R):
    for c in range(C):
        if trees[r][c]:
            tree_coordinates.append((r, c))
T = len(tree_coordinates)

for i in range(T):
    for j in range(i + 1, T):
        ((r1, c1), (r2, c2)) = (tree_coordinates[i], tree_coordinates[j])
        (dr, dc) = (r2 - r1, c2 - c1)
        (r3, c3) = (r1 + dc, c1 - dr)
        (r4, c4) = (r2 + dc, c2 - dr)
        if has_tree(r3, c3) and has_tree(r4, c4):
            squares += 1

# hack because each square is counted twice
print(squares // 2)