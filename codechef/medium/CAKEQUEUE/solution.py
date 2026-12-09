# cook your dish here
T = int(input())

for _ in range(T):
    N = int(input())
    A = list(map(int, input().split()))

    customers = []

    for i in range(N):
        customers.append((A[i], i + 1))

    customers.sort()

    for cakes, idx in customers:
        print(idx, end=" ")
    print()