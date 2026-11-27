# cook your dish here
for _ in range(int(input())):
    x, y = map(int, input().split())
    # Using (y - 1) // x correctly handles the strictly less condition
    print((y - 1) // x)