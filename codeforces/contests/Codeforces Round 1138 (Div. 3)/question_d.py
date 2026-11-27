import sys

input = sys.stdin.buffer.readline
t = int(input())

for _ in range(t):
    n = int(input())

    x = list(map(int, input().split()))
    y = list(map(int, input().split()))

    ans = 0

    for i in range(n - 1, -1, -1):

        a = x[i] - y[i] + ans
        b = -ans

        ans = max(a, b)

    if ans > 0:
        print("Sunny")
    elif ans < 0:
        print("Aubrey")
    else:
        print("Draw")
