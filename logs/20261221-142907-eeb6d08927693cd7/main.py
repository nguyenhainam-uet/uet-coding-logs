import sys
def solve():
    try:
        n = int(sys.stdin.read().strip())
    except:
        return
    if n % 4 == 2:
        print("NO")
    else:
        print("YES")
if __name__ == '__main__':
    solve()
