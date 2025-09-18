

import random
from pathlib import Path


def generate_solution(rows, cols, max_groups=3, max_block_size=3):
   grid = []


   for _ in range(rows):
       row = [" "] * cols
       num_groups = random.randint(1, max_groups)
       positions = []


       # Tạo các nhóm ô đen
       for _ in range(num_groups):
           size = random.randint(1, max_block_size)
           start = random.randint(0, cols - size)
           positions.append((start, size))


       # Tránh chồng lấn nhóm
       positions.sort()
       last_end = -1
       for start, size in positions:
           if start > last_end:
               for i in range(size):
                   if start + i < cols:
                       row[start + i] = "X"
               last_end = start + size


       grid.append(row)


   return grid




def get_clues(line):
   clues = []
   count = 0
   for cell in line:
       if cell == "X":
           count += 1
       elif count > 0:
           clues.append(count)
           count = 0
   if count > 0:
       clues.append(count)
   return clues if clues else [0]




def extract_clues(grid):
   row_clues = [get_clues(row) for row in grid]
   col_clues = [get_clues([grid[r][c] for r in range(len(grid))]) for c in range(len(grid[0]))]
   return row_clues, col_clues


def save_clues_format(row_clues, col_clues, puzzle_id="29705"):
   # xác định thư mục puzzles nằm cùng cấp với script
   script_dir = Path(__file__).parent
   puzzles_dir = script_dir / "data" / "puzzles"
   puzzles_dir.mkdir(parents=True, exist_ok=True)


   filename = puzzles_dir / f"{puzzle_id}.txt"
   with open(filename, "w", encoding="utf-8") as f:
       f.write("columns =\n")
       for clues in col_clues:
           f.write(" ".join(map(str, clues)) + "\n")


       f.write("\nrows =\n")
       for clues in row_clues:
           f.write(" ".join(map(str, clues)) + "\n")


   print(f"✅ Puzzle đã lưu vào {filename}")






if __name__ == "__main__":
   grid = generate_solution(5, 5)
   row_clues, col_clues = extract_clues(grid)
   save_clues_format(row_clues, col_clues, puzzle_id="29705")


   print("Column clues:", col_clues)
   print("Row clues:", row_clues)





