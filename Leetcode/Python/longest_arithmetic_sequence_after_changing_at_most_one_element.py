def main():
  nums = list(map(int, input().split()))
  print(longestArithmetic(nums))

def longestArithmetic(nums: list[int]) -> int:
  n = len(nums)
  if n <= 2:
    return n
  prefix = [0] * n
  suffix = [0] * n
  prefix[0] = 1
  for i in range(1, n):
    if i >= 2 and (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]):
      prefix[i] = prefix[i - 1] + 1
    else:
      prefix[i] = 2
  suffix[n - 1] = 1
  for i in range(n - 2, -1, -1):
    if i + 2 < n and (nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]):
      suffix[i] = suffix[i + 1] + 1
    else:
      suffix[i] = 2
  ans = min(n, max(prefix) + 1)
  for i in range(1, n-1):
    gap = nums[i + 1] - nums[i - 1]
    if gap % 2 != 0:
      continue
    d = gap // 2
    left = 0
    right = 0
    if i>= 2 and nums[i - 1] - nums[i - 2] == d:
      left = prefix[i - 1]
    else:
      left = 1
    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
      right = suffix[i + 1]
    else:
      right = 1
    ans = max(ans, left + right + 1)
  return ans

if __name__ == '__main__':
  main()