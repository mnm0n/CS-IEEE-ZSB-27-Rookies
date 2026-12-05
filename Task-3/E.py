# Repeated Digits: Lexicographically Smaller String
a, b = input().split()

s1 = a * int(b)
s2 = b * int(a)

print(min(s1, s2))
