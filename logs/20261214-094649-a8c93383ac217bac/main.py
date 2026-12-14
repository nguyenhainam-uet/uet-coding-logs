def sum_scores_by_course(records):
    total_scores={}
    for course, score in records:
      total_scores[course]=total_scores.get(course,0)+score
    return total_scores