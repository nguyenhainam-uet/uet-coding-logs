a,b=list(map(float,input().split()))
if a==0 and b!=0:
   print("Vo nghiem")
elif a==0 and b==0:
   print("Vo so nghiem")
else:
   x=-b/a
print(f"{x:.2f}")