def fib():
    a = int(input())
    if a < 1:
        return
    f = [1, 1]
    while f[-1] <= a:
        f.append(f[-1] + f[-2])
    f.pop()
    print(f[-1], len(f))
fib()


 
  