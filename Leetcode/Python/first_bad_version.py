def main():
  n = int(input())
  print(firstBadVersion(n))

def isBadVersion(version: int) -> bool:
  # This is a placeholder for the actual implementation.
  # In a real scenario, this function would check if the version is bad.
  pass

def firstBadVersion(n: int) -> int:
  if isBadVersion(n):
    left, right = 1, n
    while left < right:
      mid = left + (right - left) // 2
      if isBadVersion(mid):
        right = mid
      else:
        left = mid + 1
    return left
  return -1

if __name__ == '__main__':
  main()