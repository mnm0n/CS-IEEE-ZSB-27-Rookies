# Determine whether one of three numbers is the sum of the other two
a, b, c = map(int, input().split())

if a == b + c or b == a + c or c == a + b:
    print("YES")
else:
    print("NO")
