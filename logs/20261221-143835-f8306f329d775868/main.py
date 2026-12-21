data = input().split()
for i in range(len(data)):
    data[i] = int(data[i])
n = len(data)
for i in range(n):
    for j in range(0, n - i - 1):
        a = data[j]
        b = data[j + 1]
        unit_a = a % 10
        unit_b = b % 10
        if unit_a > unit_b or (unit_a == unit_b and a > b):
            data[j], data[j + 1] = data[j + 1], data[j]
result = []
for x in data:
    result.append(str(x))
print(" ".join(result))
    
  