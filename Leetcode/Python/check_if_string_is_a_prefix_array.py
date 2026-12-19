def main():
  s = input()
  words = list(map(str, input().split()))
  print(isPrefixString(s, words))

def isPrefixString(s: str, words: list[str]) -> bool:
  check = ""
  for word in words:
    check += word
    if check == s:
      return True
    if check != s[:len(check)]:
      return False
  return False

if __name__ == '__main__':
  main()