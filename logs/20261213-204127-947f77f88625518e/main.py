def process_scores(data): 
    if not data:
      return(0.0, [])
    total_point=sum(score for name, name in data)
    avg_point=round(total_point/len(data),2)
    above_avg_students=sorted([name for name, score in data if score>avg_point])
  
    return(avg_point, above_avg_students)

data = eval(input())
print(process_scores(data))