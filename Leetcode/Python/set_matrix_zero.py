def main():
  matrix = [list(map(int, input().split())) for _ in range(int(input()))]
  print("Original Matrix:")
  for row in matrix:
    print(row)
  setZeroes(matrix)
  print("Matrix after setting zeroes:")
  for row in matrix:
    print(row)

def setZeroes(matrix: list[list[int]]) -> None:
  if not matrix: return
  m, n = len(matrix), len(matrix[0])
  zero_in_first_column = False
  zero_in_first_row = False
  
  for c in range(n):
    if matrix[0][c] == 0:
      zero_in_first_row = True
      break
  for r in range(m):
    if matrix[r][0] == 0:
      zero_in_first_column = True
      break
  for r in range(1, m):
    for c in range(1, n):
      if matrix[r][c] == 0:
        matrix[r][0] = 0
        matrix[0][c] = 0
  for r in range(1, m):
    if matrix[r][0] == 0:
      for c in range(1, n):
        matrix[r][c] = 0
  for c in range(1, n):
    if matrix[0][c] == 0:
      for r in range(1, m):
        matrix[r][c] = 0
  
  if zero_in_first_row:
    for c in range(n):
      matrix[0][c] = 0
  if zero_in_first_column:
    for r in range(m):
      matrix[r][0] = 0

if __name__ == '__main__':
  main()