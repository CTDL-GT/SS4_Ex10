PHÂN TÍCH BÀI 10 – ĐỊNH DẠNG SỐ TIỀN TRÊN BIÊN LAI MOMO
1. Phân tích Input/Output
1.1. Hàm format_money(amount)
- Input: amount là số nguyên (int), có thể là số dương, số 0 hoặc số âm.
- Output: chuỗi (str) biểu diễn số tiền, dùng dấu chấm để ngăn cách từng nhóm ba chữ số tính từ phải sang.
- Trường hợp thường:
  - 1234567 → "1.234.567"
  - 45000 → "45.000"
- Bẫy 1 – Số dưới 1.000: 0 → "0", 7 → "7", 950 → "950".
- Bẫy 2 – Số 0 ở đầu nhóm: 1005 → "1.005"; 1000005 → "1.000.005". Các nhóm phía sau nhóm đầu luôn có đủ ba chữ số.
- Bẫy 3 – Số âm: -1500000 → "-1.500.000"; -999 → "-999". Dấu âm được xử lý trước khi tách nhóm.
- Bẫy 4 – Số rất lớn: 2500000000 → "2.500.000.000".
1.2. Hàm receipt_line(name, amount)
- Input:
  - name: chuỗi (str) chứa tên người nhận.
  - amount: số nguyên (int) là số tiền.
- Output: chuỗi (str) theo mẫu Chuyển tiền cho <tên>: <số tiền>đ.
- Tên có khoảng trắng thừa ở đầu/cuối hoặc nhiều dấu cách giữa các từ sẽ được chuẩn hóa bằng " ".join(name.split()).
- Nếu tên rỗng hoặc chỉ chứa khoảng trắng, dùng "Không rõ người nhận".
- Ví dụ:
  - receipt_line("  Nguyễn   Văn An  ", 1005000) → "Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"
  - receipt_line("   ", 20000) → "Chuyển tiền cho Không rõ người nhận: 20.000đ"
2. Ba câu hỏi kiểm tra đệ quy (Lesson 01)
Áp dụng cho hàm format_money:
1. Trường hợp cơ sở là gì?
   - Nếu amount < 0, đổi dấu và thêm "-" trước kết quả định dạng số dương.
   - Với số không âm nhỏ hơn 1000, trả về str(amount) vì số đó chưa cần dấu phân cách.
2. Phần ghép từ kết quả nhỏ hơn ra sao?
   - Tách first_part = amount // 1000 và last_part = amount % 1000.
   - Định dạng đệ quy first_part, sau đó nối dấu chấm và last_part đã được bổ sung số 0 bên trái để đủ ba chữ số.
3. Mỗi lần gọi tiến về trường hợp cơ sở thế nào?
   - Mỗi lần gọi tiếp theo dùng amount // 1000, tức bỏ đi ba chữ số cuối.
   - Với số nguyên dương, giá trị giảm nhanh và số chữ số giảm khoảng ba chữ số sau mỗi lời gọi, nên cuối cùng nhỏ hơn 1000.
Hàm receipt_line không dùng đệ quy; nó gọi format_money để định dạng số tiền.
3. Chạy tay format_money(1005000)
Lời gọi	amount	Phần đầu amount // 1000	Ba chữ số cuối amount % 1000	Kết quả khi quay lui
1	1005000	1005	000	Chờ kết quả phần đầu
2	1005	1	005	Chờ kết quả phần đầu
3	1	–	–	"1"


Quá trình quay lui:
1. format_money(1) trả về "1" vì 1 < 1000.
2. Với 1005: phần cuối là 5. Nếu nối trực tiếp str(5), ta được "1.5"; nhưng phải đệm thành "005", nên kết quả là "1.005".
3. Với 1005000: phần cuối là 0. Nếu nối trực tiếp str(0), ta được "1.005.0"; phải đệm thành "000", nên kết quả đúng là "1.005.000".
Bước gây lỗi cách viết nhanh: không bổ sung đủ số 0 bên trái cho từng nhóm cuối. Nhóm 5 bị viết thành "5" thay vì "005" và nhóm 0 bị viết thành "0" thay vì "000", dẫn đến kết quả sai kiểu "1.5.0".
4. Xử lý số âm ở đâu?
Xử lý số âm trước khi thực hiện đệ quy:
if amount < 0:
    return "-" + format_money(-amount)
Lý do: dấu âm chỉ cần xuất hiện một lần ở đầu chuỗi. Sau khi đổi sang trị tuyệt đối, phần đệ quy chỉ xử lý số không âm nên logic chia nhóm đơn giản, không có nguy cơ đặt dấu chấm giữa dấu - và chữ số. Không nên xử lý dấu âm trong từng bước ghép vì có thể làm dấu âm bị lặp hoặc nằm sai vị trí.
5. Số lời gọi đệ quy và RecursionError
Với số tiền dương có d chữ số, mỗi lời gọi bỏ đi tối đa ba chữ số cuối. Số lời gọi tính cả lời gọi cuối cùng ở trường hợp cơ sở là:

ceil(d / 3).

Ví dụ 1005000 có 7 chữ số nên có 3 lời gọi: 1005000 → 1005 → 1.

Với số tiền thông thường, độ sâu đệ quy rất nhỏ. Tuy nhiên, một số nguyên có số chữ số cực kỳ lớn vẫn có thể vượt giới hạn độ sâu đệ quy của Python và gây RecursionError. Trong phạm vi số tiền thực tế (đến hàng tỷ hoặc lớn hơn ở mức thông thường), không đáng lo.
6. Có thể dùng str(amount) rồi chèn dấu chấm không?
Có. Ta có thể chuyển số thành chuỗi rồi duyệt từ phải sang trái, cứ đủ ba chữ số thì chèn dấu chấm.
- Ưu điểm: không cần đệ quy, tránh giới hạn độ sâu đệ quy; cách xử lý chuỗi trực quan.
- Nhược điểm: phải quản lý vòng lặp, vị trí chèn dấu chấm và dấu âm; cách này không đáp ứng yêu cầu bắt buộc của bài là format_money phải viết bằng đệ quy.
7. Bộ dữ liệu thử
Bảng dưới đây ghi kết quả mong đợi được tính tay. Kết quả chạy thật được đối chiếu bằng cách chạy python dinh_dang_tien.py và các lệnh kiểm tra trong kiem_tra_tu_tao.py.
Input amount	Mong đợi	Kết quả chạy thật
0	"0"	"0"
950	"950"	"950"
1000	"1.000"	"1.000"
1005	"1.005"	"1.005"
45000	"45.000"	"45.000"
1234567	"1.234.567"	"1.234.567"
1000005	"1.000.005"	"1.000.005"
2500000000	"2.500.000.000"	"2.500.000.000"
-1500000	"-1.500.000"	"-1.500.000"


Kiểm tra biên lai:
Tên đầu vào	Số tiền	Kết quả mong đợi
"  Nguyễn   Văn An  "	1005000	Chuyển tiền cho Nguyễn Văn An: 1.005.000đ
"   "	20000	Chuyển tiền cho Không rõ người nhận: 20.000đ


8. Độ phức tạp
Gọi d là số chữ số của số tiền và n là giá trị tuyệt đối của số tiền:
- Mỗi lần đệ quy bỏ đi ba chữ số, do đó có khoảng d / 3 lời gọi. Mỗi bước thực hiện một lượng thao tác cố định, nên thời gian là O(d).
- Vì d xấp xỉ log10(n) + 1, có thể viết độ phức tạp theo giá trị số tiền là O(log n) với n >= 1.
- Hai cách ghi đều đúng vì số chữ số của một số tăng theo logarit của giá trị số đó.
- Bộ nhớ ngăn xếp đệ quy là O(d), tương đương O(log n).
9. Kết luận
Giải pháp tách số tiền thành phần đầu (amount // 1000) và nhóm cuối (amount % 1000), định dạng phần đầu bằng đệ quy, đồng thời bổ sung số 0 để nhóm cuối luôn đủ ba chữ số. Số âm được xử lý trước khi đệ quy. Hàm biên lai chuẩn hóa tên và thay tên trống bằng "Không rõ người nhận".