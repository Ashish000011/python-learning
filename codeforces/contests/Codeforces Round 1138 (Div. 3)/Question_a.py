
import sys

def solution():
    input = sys.stdin.buffer.readline

    t = int(input())

    for _ in range(t):
        l, a, b = map(int, input().split())

        strawberry = []
        blueberry = []

       
        pos = 0

        while pos not in strawberry:
            strawberry.append(pos)
            pos = (pos + a) % l

        
        pos1 = 0

        while pos1 not in blueberry:
            blueberry.append(pos1)
            pos1 = (pos1+ b) % l

       
        res = 0

        for i in strawberry:
            if i in blueberry:
                res += 1

        print(res)

solution()


# another way cause a madhumakkhi recommended this shi~~~

import sys
from math import gcd

it = iter(map(int, sys.stdin.buffer.read().split()))
t = next(it)

for _ in range(t):
    l, a, b = next(it), next(it), next(it)
    x, y = gcd(l, a), gcd(l, b)
    print(l * gcd(x, y) // (x * y))