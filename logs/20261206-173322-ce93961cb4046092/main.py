def is_isomorphic(a: str, b: str) -> bool:
    return len(set(zip(a, b)))==len(set(a))==len(set(b))

a, b = input().split()
print(is_isomorphic(a, b))