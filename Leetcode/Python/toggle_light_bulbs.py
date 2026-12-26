def main():
  bulbs = list(map(int, input().split()))
  print(toggleLightBulbs(bulbs))

def toggleLightBulbs(bulbs: list[int]) -> list[int]:
  light = [0] * 100
  for i in range(len(bulbs)):
    light[bulbs[i] - 1] = 1 - light[bulbs[i] - 1]
  return [i + 1 for i in range(len(light)) if light[i] == 1]

if __name__ == '__main__':
  main()