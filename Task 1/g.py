# Minimum moves between the two 'o' cells in a grid
h, w = map(int, input().split())
positions = []

for r in range(h):
    row = input().strip()
    for c in range(w):
        if row[c] == "o":
            positions.append((r, c))

(r1, c1), (r2, c2) = positions
print(abs(r1 - r2) + abs(c1 - c2))
