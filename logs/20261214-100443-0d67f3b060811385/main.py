name=input().strip()
sinh_nhat=input().strip()
curent_year=int(input().strip())
birth_year=int(sinh_nhat.split('-')[-1])
age=curent_year - birth_year
if age<0:
  print(f"Calculated age is negative ({age})!")
else:
  result={
    'name':name,
    'age':age
  }
  print(result)