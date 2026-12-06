def hamming_distance(x: int, y: int) -> int:
    distance=0
    for _ in range(31):
      if x%2!=y%2:
        distance+=1
      x//=2
      y//=2
    return distance

x, y = map(int, input().split())
print(hamming_distance(x, y))