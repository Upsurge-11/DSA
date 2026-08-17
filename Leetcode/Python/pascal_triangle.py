def main():
  numRows = int(input())
  print(generate(numRows))

def generate(numRows: int) -> list[list[int]]:
  if numRows == 0:
    return []
  triangle = [[1]]
  for i in range(1, numRows):
    row = [1] * (i + 1)
    for j in range(1, i):
      row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
    triangle.append(row)
  return triangle

if __name__ == '__main__':
  main()