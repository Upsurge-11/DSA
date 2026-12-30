def main():
  arr = list(map(str, input().split()))
  k = int(input())
  print(kthDistinct(arr, k))

def kthDistinct(arr: list[str], k: int) -> str:
  distinct_strings = {}
  for string in arr:
    distinct_strings[string] = distinct_strings.get(string, 0) + 1
  for string, count in distinct_strings.items():
    if count == 1:
      k -= 1
      if k == 0:
        return string
  return ""

if __name__ == '__main__':
  main()