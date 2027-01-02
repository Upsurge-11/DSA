def main():
  s = input()
  print(secondHighest(s))

def secondHighest(s: str) -> int:
  digits = set()
  for c in s:
    if  c.isdigit():
      digits.add(int(c))
  if len(digits) < 2:
    return -1
  return sorted(list(digits))[-2]

if __name__ == '__main__':
  main()