def uses_only(word: str, available: str) -> bool:
    word=word.lower()
    available=available.lower()
    for char in word:
      if char not in available:
        return False
    return True

def uses_all(word: str, required: str) -> bool:
    word=word.lower()
    required=required.lower()
    for char in required:
      if char not in word:
        return False
    return True

def check_word(word, available, required):
  if len(word)<4:
    return False
  if not uses_all(word, required):
    return False
  if not uses_only(word, available):
    return False
  return True

def word_score(word, available):
  word=word.lower()
  if len(word)==4:
    score=1
  else:
    score=len(word)
  if uses_all(word, required):
    score+=7
  return score
available=input().strip()
required=input().strip()
word=input().strip()
if check_word(word, available, required):
  diem=word_score(word, available)
  print(f"{word}")
  print(f"{diem}")
else:
  print(f"{word}")
  print(f"{diem}")