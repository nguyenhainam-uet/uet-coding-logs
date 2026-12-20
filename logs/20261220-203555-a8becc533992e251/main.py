n = int(input())
arr = list(map(int, input().split()))

positions = []
for i in range(n):
    if arr[i] == 7:
        positions.append(i)

if positions:
    positions.sort(reverse=True)
    print(*(positions))
else:
    print("Not found")