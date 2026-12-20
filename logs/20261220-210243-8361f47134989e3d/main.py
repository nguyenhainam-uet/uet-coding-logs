s=""
while True:
  try:
    s+=input()+" "
  except EOFError:
    break
parts=s.split()
num_str=parts[0]
k=int(parts[1])
rem=len(num_str)-k
stack=[]
for ch in num_str:
  while stack and rem>0 and stack[-1]<ch:
    stack.pop()
    rem-=1
  stack.append(ch)
print("".join(stack[:k]))