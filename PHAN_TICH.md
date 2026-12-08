# phân tích và thiết kế giá cổ phiếu ssi
## 1 input / output
| chức năng | dữ liệu nhập | kết quả hợp lệ | thông báo trong các bẫy |
| 1 thêm giá mới | chuỗi số nguyên từ 1000 đến 10000000 | đã thêm phiên và tổng số phiên | bẫy 5 nhập ngoài khoảng hoặc sai kiểu thì báo lỗi giá phải là số nguyên từ 1000 đến 10000000 |
| 2 xem k phiên gần nhất | chuỗi số nguyên dương k | in k giá gần nhất và giá trung bình làm tròn xuống | bẫy 3 k lớn hơn số phiên thì lấy hết còn list rỗng thì báo chưa có dữ liệu bẫy 5 k nhỏ hơn hoặc bằng 0 hay sai kiểu thì báo lỗi số phiên phải là số nguyên dương |
| 3 mua bán tốt nhất | dùng list giá hiện có | in mua phiên a bán phiên b lãi tiền mỗi cổ phiếu | bẫy 1 giá giảm dần thì báo không có cách mua bán nào có lãi bẫy 2 cùng lãi thì chọn bán sớm rồi mua sớm bẫy 3 dưới 2 phiên thì báo không có lãi bẫy 4 500000 phiên chạy dưới 1 giây |
| 4 đo hiệu năng | dùng sẵn bộ kích thước 50000 100000 200000 | in bảng gồm n và thời gian ms và getsizeof byte | chạy mượt với 200000 phiên chỉ mất vài mili giây |
| 5 thoát và nhập menu | chuỗi lựa chọn từ 1 đến 5 | chọn 5 thì in câu tạm biệt và dừng chương trình | bẫy 5 nhập sai lựa chọn thì báo lựa chọn không hợp lệ vui lòng nhập số từ 1 đến 5 |
## 2 luồng chương trình
khởi tạo list giá mẫu 10 phiên của fpt rồi lặp vô hạn để in menu và đọc lựa chọn từ người dùng nếu chọn 1 thì nhập giá mới và gọi hàm thêm giá nếu sai thì in thông báo lỗi nếu chọn 2 thì nhập số phiên k kiểm tra số nguyên dương rồi lấy k phiên gần nhất cùng trung bình làm tròn xuống nếu chọn 3 thì gọi hàm tìm giao dịch tốt nhất nếu có lãi thì in phiên mua bán và tiền lãi ngược lại báo không có lãi nếu chọn 4 thì gọi hàm đo hiệu năng rồi in bảng kết quả nếu chọn 5 thì in lời chào và thoát vòng lặp còn nhập khác 1 đến 5 thì báo không hợp lệ rồi quay lại menu
## 3 thử mọi cặp và một lượt duyệt
| cách | số phép so sánh | big-o | ước tính 500000 phiên |
| thử mọi cặp | khoảng n nhân n trừ 1 chia 2 | thời gian o(n^2) bộ nhớ phụ o(1) | khoảng 125 tỷ cặp nên python chạy mất nhiều giờ |
| một lượt | n trừ 1 bước mỗi bước tối đa 2 phép so sánh | thời gian o(n) bộ nhớ phụ o(1) | khoảng 38 ms tức dưới 1 giây rất nhiều |
chạy tay trên 10 phiên mẫu
| phiên | giá | phiên thấp nhất đến đây | lãi tốt nhất |
| 1 | 97500 | phiên 1 (97500) | chưa có |
| 2 | 98200 | phiên 1 (97500) | 700 (mua 1 bán 2) |
| 3 | 96800 | phiên 3 (96800) | 700 (mua 1 bán 2) |
| 4 | 95400 | phiên 4 (95400) | 700 (mua 1 bán 2) |
| 5 | 99100 | phiên 4 (95400) | 3700 (mua 4 bán 5) |
| 6 | 101300 | phiên 4 (95400) | 5900 (mua 4 bán 6) |
| 7 | 100200 | phiên 4 (95400) | 5900 (mua 4 bán 6) |
| 8 | 102800 | phiên 4 (95400) | 7400 (mua 4 bán 8) |
| 9 | 101900 | phiên 4 (95400) | 7400 (mua 4 bán 8) |
| 10 | 103500 | phiên 4 (95400) | 8100 (mua 4 bán 10) |
## 4 số đo trên máy của bạn
phiên bản python 314 trên windows 11
| n | best_trade (ms) | getsizeof (byte) |
| 50000 | khoảng 3 ms | 444376 |
| 100000 | khoảng 6 ms (tăng gấp đôi) | 800984 |
| 200000 | khoảng 15 ms (tăng hơn gấp đôi) | 1624056 |
khi n tăng gấp đôi thì thời gian chạy tăng khoảng 2 lần rưỡi theo đúng độ phức tạp tuyến tính còn getsizeof tăng khoảng 2 lần theo số phần tử tuy nhiên hàm getsizeof của list chỉ đo kích thước mảng con trỏ bên trong list chứ không tính bộ nhớ của các đối tượng số nguyên int nằm riêng trên vùng nhớ heap
