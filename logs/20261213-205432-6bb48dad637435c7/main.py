import json
def process_scores(data): 
    if not data:
      return(0.0, [])
    total_score=sum(score for name, score in data)
    avg_score=round(total_score/len(data),2)
    above_avg_students=sorted([name for name, score in data if score>=avg_score])
   
    return f"({avg_score}, {json.dumps(above_avg_students)})"

data = eval(input())
print(process_scores(data))