# 5. Find the Highest Score
# Input: scores = {"Asha": 80, "Ravi": 92, "Mina": 85}
# Output: "Ravi"

def find_highest(scores: dict[str,int]) -> str:
  top = next(iter(scores))
  for name in scores :
    if scores[name] > scores[top]:
      top = name
  return top

if __name__=="__main__":
  scores = {"Asha": 80, "Ravi": 92, "Mina": 85}
  highest = find_highest(scores)
  print("topper:-",highest)