# Word (Codeforces 131A)
s = input()

if s.isupper():
    print(s.lower())
elif len(s) > 1 and s[0].islower() and s[1:].isupper():
    print(s[0].upper() + s[1:].lower())
else:
    print(s)
