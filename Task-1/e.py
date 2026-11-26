# Is the given character present in "codeforces"?
t = int(input())
s = "codeforces"

for _ in range(t):
    ch = input().strip()
    print("YES" if ch in s else "NO")
