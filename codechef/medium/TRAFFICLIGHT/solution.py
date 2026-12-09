g, r, t = map(int, input().split())

cycle = g + r
x = t % cycle

if x < g:
    print("GREEN")
else:
    print("RED")