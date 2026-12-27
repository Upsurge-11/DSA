def main():
  timer = int(input())
  print(trafficSignal(timer))

def trafficSignal(timer: int) -> str:
  if timer == 0:
    return "Green"
  if timer == 30:
    return "Orange"
  if timer > 30 and timer <= 90:
    return "Red"
  return "Invalid"

if __name__ == '__main__':
  main()