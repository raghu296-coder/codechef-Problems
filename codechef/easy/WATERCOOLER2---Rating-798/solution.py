# cook your dish here
for _ in range(int(input())):
    c,b=map(int,input().split())
    if(c>=b):
        print(0)
    else:
        print(b//c)