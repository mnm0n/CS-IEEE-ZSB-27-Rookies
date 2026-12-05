# Number of Digits in Base K
N, K = map(int, input().split())

digits = 0
while N > 0:
    digits += 1
    N //= K

print(digits)
