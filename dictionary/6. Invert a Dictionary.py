# 6. Invert a Dictionary
# Input: letters = {"a": 1, "b": 2}
# Output: {1: "a", 2: "b"}

def inverting_dict(score: dict[str,int]) -> dict[int,str]:
  for key in letters:
    a = {v:k for k,v in letters.items()}  
  return a

if __name__=="__main__":
  letters = {"a": 1, "b": 2}
  inverted_dict = inverting_dict(letters)
  print(inverted_dict)
  