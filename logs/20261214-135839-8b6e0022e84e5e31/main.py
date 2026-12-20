def bubble_sort(arr):
  n=len(arr)
  for i in range(n):
    for j in range(0,n-i-1):
      if arr[j]>arr[j+1]:
        arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr=list(map(int,input().split()))
print(*bubble_sort(arr))

def selection_sort(arr):
  n=len(arr)
  for i in range(n):
    min=i
    for j in range(i+1,n):
      if arr[j]<arr[min]:
        min=j
    arr[i],arr[min]=arr[min],arr[i]
  return arr
arr=list(map(int,input().split()))
print(*selection_sort(arr))
  