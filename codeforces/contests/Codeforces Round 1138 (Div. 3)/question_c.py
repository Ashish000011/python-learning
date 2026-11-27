
import sys

input = sys.stdin.buffer.readline
t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()

    possible = False

    if n % 2 == 0:
        for i in range(n - 1):
            if s[i] == s[i + 1]:
                possible = True
                break

    print("YES" if possible else "NO")
