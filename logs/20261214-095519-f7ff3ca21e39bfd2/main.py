n=int(input())
total_scores={}
    

for i in range(n):
  course= input().split()
  total_scores[course[0]]=total_scores.get(course[0],0)+ int(course[1])


for name in total_scores:
  print(name, total_scores[name])
