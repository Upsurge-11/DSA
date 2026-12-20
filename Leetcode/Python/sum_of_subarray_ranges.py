def main():
  nums = list(map(int, input().split()))
  print(subArrayRanges(nums))

# def subArrayRanges(nums: list[int]) -> int:
#   ans = 0
#   n = len(nums)
#   for i in range(n):
#     min_val = nums[i]
#     max_val = nums[i]
#     for j in range(i, n):
#       min_val = min(min_val, nums[j])
#       max_val = max(max_val, nums[j])
#       ans += max_val - min_val
#   return ans

def subArrayRanges(nums: list[int]) -> int:
  ans = 0
  n = len(nums)
  stack = []
  for right in range(n + 1):
    while stack and (right == n or nums[stack[-1]] >= nums[right]):
      mid = stack.pop()
      left = stack[-1] if stack else -1
      ans -= nums[mid] * (mid - left) * (right - mid)
    stack.append(right)
  
  stack.clear()
  for right in range(n + 1):
    while stack and (right == n or nums[stack[-1]] <= nums[right]):
      mid = stack.pop()
      left = stack[-1] if stack else -1
      ans += nums[mid] * (mid - left) * (right - mid)
    stack.append(right)
  
  return ans

if __name__ == '__main__':
  main()