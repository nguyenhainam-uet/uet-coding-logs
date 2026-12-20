def count_occurences(arr:list,x:int)->int:
  dem=0 
  for i in arr:
    if i==x:
      dem+=1
  return dem

    