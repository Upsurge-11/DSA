def main():
  nums = list(map(int, input().split()))
  print(longestSubarray(nums))

def longestSubarray(nums: list[int]) -> int:
  n = len(nums)
  if n == 0:
    return 0
  suffix = [0] * n
  prefix = [0] * n
  for i in range(n):
    if i == 0:
      prefix[i] = 1
    else:
      prefix[i] = prefix[i - 1] + 1 if nums[i] >= nums[i - 1] else 1
  for i in range(n - 1, -1, -1):
    if i == n - 1:
      suffix[i] = 1
    else:
      suffix[i] = suffix[i + 1] + 1 if nums[i] <= nums[i + 1] else 1
  ans = max(max(prefix), max(suffix))
  for i in range(n):
    if i > 0:
      ans = max(ans, prefix[i - 1] + 1)
    if i < n - 1:
      ans = max(ans, suffix[i + 1] + 1)
    if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
      ans = max(ans, prefix[i - 1] + suffix[i + 1] + 1)
  return ans

if __name__ == '__main__':
  main()