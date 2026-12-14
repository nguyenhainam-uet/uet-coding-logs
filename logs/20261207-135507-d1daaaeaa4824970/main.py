def uses_only(word:str, available:str)->bool:
  word=word.lower()
  available=available.lower()
  for char in word:
    if char not in available:
      return False
  return True

def uses_all(word:str, required:str)->bool:
  word=word.lower()
  required=required.lower()
  for char in required:
    if char not in word:
      return False
  return True

def check_word(word, available, required):
  if len(word)<4:
    return False
  if not in uses_only(word, available):
    return False
  if not in uses_all(word, required):
    return False
  return True

def word_score(word, available, required):
  if not in check_word(word, available, required):
    return 0
  if len(word)==4:
    score=1
  else:
    score=len(word)
  if uses_all(word, available):
    score+=7
  return score 

available=input().strip()
required=input().strip()
n=int(input().strip())

total_score=0
for _ in range(n):
  word=input().strip()
  score=word_score(word, available, required)
  total_score+=score
  print(f"{word} {score}")
print(f"Total: {total_score}")