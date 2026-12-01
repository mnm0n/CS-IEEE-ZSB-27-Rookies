# Pascal's Triangle (AtCoder ABC254 B)
N = int(input())
previous_row = []

for i in range(N):
    row = []

    for j in range(i + 1):
        if j == 0 or j == i:
            row.append(1)
        else:
            row.append(previous_row[j - 1] + previous_row[j])

    print(*row)
    previous_row = row
