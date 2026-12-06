def swap(a, b) -> (int, int):
    x,y=y,x
    return x,y

x, y = map(int, input().split())
x, y = swap(x, y)
print(x, y)