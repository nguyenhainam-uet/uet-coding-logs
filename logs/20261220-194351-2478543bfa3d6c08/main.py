def times(arr):
  max_count=0
  result=None
  for i in arr:
    count=arr.count(i)
    if count>max_count:
      max_count=count
      result=i
  print(f"{result} xuat hien nhieu nhat, som nhat, {max_count} lan")
arr=list(map(int,input().split()))
times(arr)
  