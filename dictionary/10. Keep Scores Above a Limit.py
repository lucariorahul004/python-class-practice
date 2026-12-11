
def get_scores(scores:dict, limit: int) -> dict:
  
  passing = {}
  for key,value in scores.items():
      if value >= limit:
          passing[key] = value
  return passing

if __name__=="__main__":
  scores = {"A": 40, "B": 70, "C": 60}
  limit = 60
  result = get_scores(scores, limit)
  print(result)
  
