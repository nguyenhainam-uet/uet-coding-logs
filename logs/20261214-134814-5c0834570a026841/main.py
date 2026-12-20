def count_occurences(arr:list,x:int)->int:
  arr=list(map(int,input().split()))
  dem=0
  result=[]
  for i in (len(arr)):
    if i in result:
      dem+=1
  print(dem)
    