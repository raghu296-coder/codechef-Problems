# cook your dish here
T = int(input())

for _ in range(T):
    N = int(input())
    A = list(map(int, input().split()))

    mn = min(A)
    ans = 0

    for x in A:
        ans += min(x, 2 * mn)

    print(ans)