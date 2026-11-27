import sys

input = sys.stdin.buffer.readline

t = int(input())

for _ in range(t):
    n, k, p = map(int, input().split())
    a = sorted(map(int, input().split()))

    ans = sum(a)

    for i in range(0, n-k+1, k):
        cost = sum(a[i:i+k])

        if cost >= p:
            break

        ans += p - cost

    print(ans)