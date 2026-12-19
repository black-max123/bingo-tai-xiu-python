🎲 Game Bingo & Tài Xỉu (Python)

Một trò chơi mini chạy trên giao diện dòng lệnh (CLI) viết bằng ngôn ngữ Python, cho phép người chơi đặt cược dựa trên kết quả quay ngẫu nhiên 3 con số từ 0 đến 9.

✨ Tính năng chính

Người chơi bắt đầu bằng việc nhập số tiền vốn ban đầu (lớn hơn 0) và có thể lựa chọn các chế độ chơi sau:

Bingo 1 số:

Chọn 1 con số bất kỳ từ 0 đến 9.

Thắng: Số bạn chọn xuất hiện ít nhất 1 lần trong 3 số kết quả.

Thưởng: Nhận gấp 2 lần tiền cược.

Hai số trùng:

Chọn 1 con số bất kỳ từ 0 đến 9.

Thắng: Số bạn chọn xuất hiện đúng 2 lần trong 3 số kết quả.

Thưởng: Nhận gấp 3 lần tiền cược.

Tài / Xỉu / Hòa:

Dự đoán kết quả dựa trên tổng 3 số quay được:

Xỉu: Tổng từ 0 đến 8

Hòa: Tổng từ 9 đến 18

Tài: Tổng từ 19 đến 27

Thắng: Thưởng thêm 50% tiền cược.

Kiểm tra số dư: Xem số tiền hiện tại bất cứ lúc nào.

Thoát game: Dừng trò chơi và hiển thị tổng số dư cuối cùng.

🚀 Cách cài đặt và chạy game

Yêu cầu

Đã cài đặt Python 3.x trên máy tính.

Không cần cài đặt thêm thư viện bên ngoài (chương trình chỉ sử dụng thư viện chuẩn random).

Hướng dẫn chạy

Tải mã nguồn về máy:

git clone https://github.com/black-max123/bingo-tai-xiu-python.git
cd bingo-tai-xiu-python


Chạy chương trình:

python main.py


📂 Cấu trúc dự án

bingo-tai-xiu-python/
├── main.py      # Mã nguồn chính của trò chơi
└── README.md    # Tài liệu hướng dẫn
