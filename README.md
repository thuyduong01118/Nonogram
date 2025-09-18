Chương 1: Giới thiệu
  - Tổng quan bài toán
      Nonogram là trò chơi giải đố logic dựa trên việc tô màu các ô trong lưới.
      Độ phức tạp tăng theo kích thước bàn chơi → dễ gây bế tắc cho người chơi.
  - Mục tiêu đề tài
      Xây dựng một AI hỗ trợ người chơi Nonogram bằng cách đưa ra gợi ý thông minh.
      AI hoạt động như người hướng dẫn, không giải hộ hoàn toàn.
  - Giải pháp
      Sử dụng Constraint Satisfaction Problem (CSP) để suy luận các ô chắc chắn.
      Thay vì đoán mò → AI dựa trên logic để đưa ra nước đi hợp lý nhất.
  - Ý nghĩa
      Người chơi: Dễ tiếp cận hơn, giữ được sự thú vị.
      AI: Ứng dụng thực tế trong game logic.
      Cá nhân: Cơ hội áp dụng kiến thức AI và rèn luyện tư duy logic.
    
Chương 2: Các nghiên cứu liên quan
  * Cờ vua (Chess)
    Deep Blue (1997) đánh bại Garry Kasparov.
    Dựa vào sức mạnh tính toán, không phải tư duy như con người.
  * Sudoku
    Bài toán logic tương tự Nonogram.
    AI giải bằng CSP: mỗi hàng/cột phải có đủ số từ 1–9.
  * Game dò mìn (Minesweeper)
    Suy luận từ các con số để xác định ô an toàn hoặc chứa mìn.
    Tương tự Nonogram, dựa hoàn toàn vào logic.
    
Chương 3: Phương pháp đề xuất
  - Cơ sở lý thuyết
      Xem Nonogram là CSP:
      Biến (Variables): Mỗi ô trên lưới.
      Miền giá trị (Domains): Tô (X) hoặc để trống ( ).
      Ràng buộc (Constraints): Clues hàng/cột.
  - Quy trình hoạt động
      Khởi tạo lưới → tạo ngẫu nhiên lời giải.
      Trích xuất gợi ý (clues) từ lời giải.
      Giao diện người chơi → nhập tọa độ, hệ thống kiểm tra đúng/sai.
      Lưu và tải puzzle → hỗ trợ nhiều bộ dữ liệu.
      Gợi ý thông minh (Hint) → chỉ ra 1 ô chắc chắn đúng.
      Kiểm tra kết quả → thông báo chiến thắng.
  - Điểm khác biệt
      Không giải hết puzzle → chỉ đưa gợi ý.
      Dựa vào suy luận thay vì vét cạn brute-force.
    
Chương 4: Kết quả và thực nghiệm
    - Tạo dữ liệu
        generate_solution: Tạo lời giải gốc.
        extract_clues: Sinh ra manh mối hàng/cột.
    - Đảm bảo tính giải được
        Tính logic ngược: Đi từ lời giải → clues.
        Tính nhất quán: Dữ liệu luôn hợp lệ.
    - Quản lý dữ liệu
        Puzzle được lưu trong thư mục data/puzzles.
        Định dạng: columns = [...] và rows = [...].
4.1 So sánh định lượng
  Tiêu chí	Thủ công (Người chơi)	AI hỗ trợ
  Tốc độ xử lý	Chậm, phụ thuộc con người	Rất nhanh (ms)
  Sai sót	Dễ nhầm lẫn	Gần như 0
  Số bước đi	Nhiều, thử và sai	Ít hơn, hiệu quả
  Giải puzzle lớn	Rất khó	Dễ dàng
  Tài nguyên	Tư duy, kiên nhẫn	Tính toán, máy tính
4.2 So sánh định tính
  Tiêu chí	Thủ công	AI hỗ trợ
  Trải nghiệm	Hồi hộp, dễ nản	Hỗ trợ, ít căng thẳng
  Thử thách	Rất cao	Vừa phải
  Học hỏi	Tự mò, thử-sai	Có hướng dẫn, giải thích
  Thỏa mãn	Rất lớn khi thành công	Có, nhưng ít hơn
  Tương tác	Chỉ với puzzle	Có AI đồng hành
  
Chương 5: Hướng dẫn chơi
    Khởi chạy giao diện trên trình duyệt.
    Chọn số dòng/cột trong Sidebar.
    Nhấn "Tạo puzzle (mới)" để sinh ngẫu nhiên clues.
Cách chơi:
    Click vào ô để tô.
    Đúng → ô chuyển thành ⬛.
    Sai → cảnh báo, không tô.
    Sử dụng gợi ý: Nhấn "💡 Gợi ý" để tô 1 ô đúng.
    Điều kiện thắng: Khi toàn bộ lưới được tô đúng → hiện thông báo chúc mừng.
    
Chương 6: Kết luận
    Hệ thống AI đã hỗ trợ người chơi Nonogram hiệu quả.
    Sử dụng CSP và logic suy luận → đưa ra gợi ý chính xác từng bước.
    Giữ được niềm vui giải đố mà vẫn giảm bớt nản lòng.
    Chứng minh AI có thể đồng hành cùng con người, không chỉ giải thay.
