from collections import Counter

def main():
  s = input()
  k = int(input())
  print(minDeletion(s, k))

def minDeletion(s: str, k: int) -> int:
  freq = Counter(s)
  if len(freq) <= k:
    return 0
  deletions = sorted(freq.values())
  return sum(deletions[:len(freq) - k])

if __name__ == '__main__':
  main()