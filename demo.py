import streamlit as st
import random
import copy
from nonogram_utils import generate_solution, extract_clues, save_clues_format
from solver import solve_puzzle, are_2d_arrays_equal,parse_pynogram_file
from utils import print_puzzle




st.set_page_config(page_title="Nonogram Game", layout="centered")




# Sidebar: chọn kích thước puzzle
with st.sidebar:
   st.header("⚙️ Tùy chỉnh Puzzle")
   rows = st.number_input("Số dòng", min_value=5, max_value=15, value=5, step=1)
   cols = st.number_input("Số cột", min_value=5, max_value=15, value=5, step=1)








# Tạo puzzle mới
if st.button("🎲 Tạo puzzle (mới)"):
   debug_puzzle = "29705"
   grid = generate_solution(rows, cols)
   row_clues, col_clues = extract_clues(grid)
   save_clues_format(row_clues, col_clues, puzzle_id="29705")
   
   column_clues, row_clues = parse_pynogram_file(f"data/puzzles/{debug_puzzle}.txt")






   solution_state = solve_puzzle(row_clues, column_clues)
   player_grid = [["X"] * cols for _ in range(rows)]




   st.session_state.update({
       "player_grid": player_grid,
       "solution_state": solution_state,
       "row_clues": row_clues,
       "col_clues": column_clues,
       "height": rows,
       "width": cols,
       "win": False,
       "start": True
   })
   st.rerun()




# Nếu chưa tạo puzzle thì dừng
if "start" not in st.session_state or not st.session_state.start:
   st.info("Nhập tên file puzzle rồi bấm **Tải puzzle từ file** để bắt đầu.")
   st.stop()




# Lấy dữ liệu từ session
height = st.session_state.height
width = st.session_state.width
row_clues = st.session_state.row_clues
col_clues = st.session_state.col_clues
player_grid = st.session_state.player_grid
solution_state = st.session_state.solution_state




st.title("🧩 Nonogram Game")
st.write("👉 Nhấn vào ô để tô. Đúng → ⬛, Sai → cảnh báo. Có thể dùng 💡 Gợi ý.")




# Hiển thị gợi ý cột
max_col_clue_len = max(len(c) for c in col_clues)
col_clues_display = []
for clue in col_clues:
   padded = [" "] * (max_col_clue_len - len(clue)) + [str(x) for x in clue]
   col_clues_display.append(padded)




for i in range(max_col_clue_len):
   row_cols = st.columns([1] + [1] * width)
   row_cols[0].write(" ")
   for c in range(width):
       row_cols[c + 1].markdown(
           f"<div style='text-align:center'>{col_clues_display[c][i]}</div>",
           unsafe_allow_html=True
       )




# Hiển thị grid và gợi ý hàng
for r in range(height):
   cols_ui = st.columns([1] + [1] * width)
   clue_str = " ".join(map(str, row_clues[r])) if row_clues[r] else "0"
   cols_ui[0].markdown(f"<div style='text-align:right'>{clue_str}</div>", unsafe_allow_html=True)




   for c in range(width):
       cell_value = player_grid[r][c]
       button_label = "⬜" if cell_value == "X" else "⬛"




       if cols_ui[c + 1].button(button_label, key=f"{r}-{c}"):
           if st.session_state.win:
               st.info("🎉 Bạn đã thắng — không thể thao tác thêm.")
               continue




           if col_clues[c] == [0]:
               st.warning(f"❌ Cột {c + 1} không có ô đen! Không được tô.")
               continue




           if player_grid[r][c] == "O":
               st.info("Ô này đã được tô rồi.")
               continue




           cell_solution = solution_state[r][c]




           if cell_solution == "O":
               player_grid[r][c] = "O"
               st.rerun()




           elif cell_solution == " ":
               temp_grid = copy.deepcopy(solution_state)
               temp_grid[r][c] = "O"
               try:
                   new_solution = solve_puzzle(row_clues, col_clues, temp_grid)
                   st.session_state.solution_state = new_solution
                   player_grid[r][c] = "O"
                   st.rerun()
               except AssertionError:
                   st.warning(f"❌ Sai rồi! Không được để ô đen!")




           else:
               st.warning(f"❌ Sai rồi! Không được để ô đen!")




# ✅ Kiểm tra thắng sau khi render
if not st.session_state.win and are_2d_arrays_equal(player_grid, solution_state):
   st.session_state.win = True




# ✅ Hiển thị chúc mừng ngay dưới Nonogram
if st.session_state.win:
   st.success("🎉 Chúc mừng! Bạn đã giải xong Nonogram 🎉")
   st.write("Lưới hoàn chỉnh:")
   for rr in range(height):
       row_str = "".join("⬛" if solution_state[rr][cc] == "O" else "⬜" for cc in range(width))
       st.write(row_str)








# Gợi ý
if st.button("💡 Gợi ý"):
  candidates = [
      (r, c)
      for r in range(height)
      for c in range(width)
      if solution_state[r][c] == "O" and player_grid[r][c] == "X"
  ]
  candidate = [
      (r, c)
      for r in range(height)
      for c in range(width)
      if solution_state[r][c] == " " and player_grid[r][c] == "X"
  ]
  if candidates:
      r, c = random.choice(candidates)
      player_grid[r][c] = "O"
      st.rerun()
  elif candidate:
      r, c = random.choice(candidate)
      temp_grid = copy.deepcopy(solution_state)
      temp_grid[r][c] = "O"
      new_solution = solve_puzzle(row_clues, col_clues, temp_grid)
      st.session_state.solution_state = new_solution
      player_grid[r][c] = "O"
      st.rerun()
  else:
      st.success("🎉 Bạn đã tô hết các ô đúng rồi!")












# # Hiển thị trạng thái người chơi
# st.write("Trạng thái của bạn (⬛ = tô đen, ⬜ = chưa tô):")
# for row in player_grid:
#    st.write("".join("⬛" if cell == "O" else "⬜" for cell in row))




# # Hiển thị trạng thái solution
# st.write("Trạng thái của kết quả (⬛ = tô đen, ⬜ = chưa tô):")
# for row in solution_state:
#    st.write("".join("⬛" if cell == "O" else "⬜" for cell in row))









