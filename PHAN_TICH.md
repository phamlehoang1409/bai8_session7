Phân tích và thiết kế: sơ đồ ghế CGV

1. Input và Output của từng chức năng
Chức năng 1: Xem sơ đồ ghế
Đầu vào là ma trận hall.
Hợp lệ: vẽ toàn bộ các hàng từ A trở đi, dòng màn hình và dòng Còn trống số ghế trên tổng ghế.

Chức năng 2: Đặt ghế
Đầu vào là chuỗi tên ghế như C5 hoặc a5.
Hợp lệ: chuẩn hóa thành chữ hoa, đánh dấu X vào ô tương ứng và in Đã đặt ghế tên ghế.
Bẫy: sai dạng như 5B, CC5, rỗng báo Lỗi: Ghế không hợp lệ; ngoài kích thước phòng như F1, A11, A0 báo Lỗi: Ghế ngoài phòng chiếu; ghế đã đặt báo Lỗi: Ghế tên ghế đã có người đặt.

Chức năng 3: Hủy ghế
Đầu vào là chuỗi tên ghế.
Hợp lệ: đổi ô từ X về dấu chấm và in Đã hủy ghế tên ghế.
Bẫy: sai dạng hoặc ngoài phòng báo lỗi tương tự chức năng đặt ghế; ghế đang trống báo Lỗi: Ghế tên ghế chưa được đặt.

Chức năng 4: Tìm ghế ngồi cùng nhau
Đầu vào là số người k nguyên từ 1 đến 10.
Hợp lệ: in Gợi ý: ghế đầu đến ghế cuối cho khối k ghế trống đầu tiên theo hàng A trước và từ trái sang phải.
Bẫy: k ngoài 1 đến 10 hoặc không phải số nguyên báo Lỗi: Số người phải là số nguyên từ 1 đến 10; không đủ ghế liền nhau in Không còn đủ ghế liền nhau.

Menu chính: Chọn chức năng từ 1 đến 5
Hợp lệ: từ 1 đến 4 thực hiện chức năng tương ứng, 5 in Chúc quý khách xem phim vui vẻ! rồi thoát.
Bẫy: lựa chọn sai in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại.

2. Luồng chương trình
Bước 1: Tạo sơ đồ phòng chiếu mẫu bằng make_sample_hall.
Bước 2: Lặp vô hạn, gọi show_menu và đọc lựa chọn từ bàn phím.
Bước 3: Rẽ nhánh theo lựa chọn 1, 2, 3, 4 hoặc thoát ở 5; nếu có ValueError thì in Lỗi kèm thông báo và lặp lại.

3. Sơ đồ tham chiếu và kiểm chứng bằng is
Với cách tạo cũ dùng phép nhân list bên ngoài cho 2 hàng 3 ghế: cả hai phần tử hàng 0 và hàng 1 trong hall cùng trỏ vào chung một đối tượng list gồm 3 dấu chấm. Khi kiểm tra hall hàng 0 is hall hàng 1 cho kết quả True, nên đặt ghế ở hàng A làm hàng B cũng đổi theo.
Với cách tạo đúng dùng vòng lặp tạo một list mới cho từng hàng: hall hàng 0 trỏ tới một list riêng và hall hàng 1 trỏ tới một list khác. Khi kiểm tra hall hàng 0 is hall hàng 1 cho kết quả False, nên đặt ghế ở một hàng không làm ảnh hưởng các hàng khác.

4. Công thức chỉ số và Big-O theo R hàng và C ghế
Công thức đổi C5 thành chỉ số: chỉ số hàng bằng mã ASCII của ký tự hàng trừ mã ASCII của A, chỉ số ghế bằng số nguyên sau chữ cái trừ 1. Với C5: hàng là 67 trừ 65 bằng 2, ghế là 5 trừ 1 bằng 4.
Đặt ghế và hủy ghế: Big-O là O 1 vì truy cập trực tiếp phần tử hall theo chỉ số hàng và cột.
Đếm ghế trống: Big-O là O R nhân C vì phải duyệt qua toàn bộ R nhân C ô ghế.
Tìm khối k ghế liền nhau: Big-O là O R nhân C vì duyệt qua mỗi hàng đúng một lượt từ trái sang phải để đếm chuỗi trống liên tiếp.
