# cook your dish here
T = int(input())

for _ in range(T):
    N = int(input())
    A = list(map(int, input().split()))

    ans = 0
    minimum = float('inf')

    for price in A:
        minimum = min(minimum, price)
        ans += minimum

    print(ans)