def main():
  n = int(input())
  print(bulbSwitch(n))

def bulbSwitch(n: int) -> int:
  return int(n ** 0.5)

if __name__ == '__main__':
  main()