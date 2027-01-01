def main():
  edges = [list(map(int, input().split())) for _ in range(int(input()))]
  print(findCenter(edges))

def findCenter(edges: list[list[int]]) -> int:
  degree = {}
  for edge in edges:
    degree[edge[0]] = degree.get(edge[0], 0) + 1
    degree[edge[1]] = degree.get(edge[1], 0) + 1
  for node, deg in degree.items():
    if deg == len(edges):
      return node
  return -1

if __name__ == '__main__':
  main()