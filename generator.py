import random

matrix = [[0] * 9 for i in range(9)]


def get_candidates(x, y):
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    sr, sc = (y // 3) * 3, (x // 3) * 3
    subgrid = []
    for i in range(sr, sr + 3):
        for j in range(sc, sc + 3):
            subgrid.append(matrix[i][j])

    res = []
    for num in arr:
        if (
            num not in matrix[y]
            and num not in [matrix[i][x] for i in range(9)]
            and num not in subgrid
        ):
            res.append(num)
    return res


def generate():
    for y in range(9):
        for x in range(9):
            if matrix[y][x] == 0:
                candidates = get_candidates(x, y)
                random.shuffle(candidates)

                for num in candidates:
                    matrix[y][x] = num
                    if generate():
                        return True
                    matrix[y][x] = 0
                return False
    return True


solutions_count = 0


def count_solutions():
    global solutions_count
    for y in range(9):
        for x in range(9):
            if matrix[y][x] == 0:
                candidates = get_candidates(x, y)
                for num in candidates:
                    matrix[y][x] = num
                    count_solutions()
                    if solutions_count > 1:
                        matrix[y][x] = 0
                        return
                    matrix[y][x] = 0
                return
    solutions_count += 1


def make_puzzle(empty_cells):
    global solutions_count
    removed = 0
    cells = []
    for y in range(9):
        for x in range(9):
            cells.append((x, y))
    random.shuffle(cells)

    for x, y in cells:
        if removed >= empty_cells:
            break

        backup = matrix[y][x]
        matrix[y][x] = 0

        solutions_count = 0
        count_solutions()

        if solutions_count == 1:
            removed += 1
        else:
            matrix[y][x] = backup


generate()

print(
    """
==================================================
  Welcome to Sudoku! Choose your difficulty level:
==================================================
  1 - The Easiest (Beginner)
  2 - Easy
  3 - Middle
  4 - Hard
  5 - Expert
  6 - Extremal
==================================================
"""
)

diff = int(input("\nEnter the number of difficulty level: "))
print("\n==================================================\n")

if diff == 1:
    given_cells = random.randint(43, 47)
elif diff == 2:
    given_cells = random.randint(37, 42)
elif diff == 3:
    given_cells = random.randint(30, 36)
elif diff == 4:
    given_cells = random.randint(25, 29)
elif diff == 5:
    given_cells = random.randint(20, 24)
else:
    given_cells = random.randint(17, 19)
level = 81 - given_cells

make_puzzle(level)

for row in matrix:
    print(*row)
