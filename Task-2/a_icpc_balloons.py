# ICPC Balloons
t = int(input())

for _ in range(t):
    n = int(input())
    s = input()

    solved = set()
    balloons = 0

    for problem in s:
        if problem not in solved:
            balloons += 2
            solved.add(problem)
        else:
            balloons += 1

    print(balloons)
