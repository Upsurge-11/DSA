def main():
  lights = list(map(int, input().split()))
  print(minLights(lights))

def minLights(lights: list[int]) -> int:
  n = len(lights)
  ans = 0
  enlighted = [False] * n
  coverage_changes = [0] * (n + 1)
  for i in range(n):
    if lights[i] == 0:
      continue
    left = max(0, i - lights[i])
    right = min(n - 1, i + lights[i])
    coverage_changes[left] += 1
    coverage_changes[right + 1] -= 1
  current_coverage = 0
  for i in range(n):
    current_coverage += coverage_changes[i]
    enlighted[i] = current_coverage > 0
  # for i in range(n):
  #   if lights[i] == 0:
  #     continue
  #   left = max(0, i - lights[i])
  #   right = min(n - 1, i + lights[i])
  #   for j in range(left, right + 1):
  #     enlighted[j] = True
  for i in range(n):
    if not enlighted[i]:
      ans += 1
      if i + 1 < n:
        enlighted[i + 1] = True
        enlighted[i] = True
        if i + 2 < n:
          enlighted[i + 2] = True
      else:
        enlighted[i] = True
  return ans

if __name__ == '__main__':
  main()