 # Count Number Frequencies
def calculate_frequency (numbers=int)-> dict:
  freq={}
  for x in numbers:
    freq[x]= freq.get(x,0) + 1
  return (freq)

if __name__=="__main__":
  numbers = [2, 1, 2, 3, 2]
  freq = calculate_frequency(numbers)
  print(freq)