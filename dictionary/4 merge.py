def merging_scores(first: dict[str,int], second: dict[str,int])-> dict[str,int]:
  merge = first.copy()
  for name ,scores in second.items():
      if name in merge :
        merge[name] += scores  #use +=scores (to add and update),  use =score (update ) 
      else:
        merge[name]= scores
  return merge

if __name__=="__main__":
  first = {"A": 2, "B": 3}
  second = {"A": 4, "C": 5}
  merge = merging_scores(first , second)
  print(merge)
