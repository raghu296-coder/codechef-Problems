T = int(input())

for _ in range(T):
    g, r, time = map(int, input().split())

    cycle = g + r
    x = time % cycle

    if x < g:
        print("GREEN")
    else:
        print("RED")