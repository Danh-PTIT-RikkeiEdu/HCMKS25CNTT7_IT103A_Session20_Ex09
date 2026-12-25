# Phân tích và thiết kế: sổ tour Vietravel

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch tour | Không cần nhập | Các dòng ngày, mã tour, số chỗ còn | Không có |
| 2. Thêm tour | Ngày, mã tour, số chỗ (chuỗi) | Đã thêm mã tour | Báo lỗi theo thứ tự: sai mã, trùng mã, sai ngày, sai số chỗ |
| 3. Đặt chỗ | Mã tour, số chỗ cần đặt (chuỗi) | Đặt xong, tour còn k chỗ | Sai mã/chỗ, Không có tour, Tour chỉ còn k chỗ |
| 4. Tìm tour gần nhất còn đủ chỗ | Từ ngày, số chỗ cần (chuỗi) | Tour gần nhất kèm mã, ngày, số chỗ còn | Không có tour phù hợp (kể cả khi bỏ qua tour 0 chỗ ở đầu) |
| 5. Đếm tour trong khoảng ngày | Từ ngày, đến ngày (chuỗi) | Có k tour | Khoảng ngày không hợp lệ khi từ ngày > đến ngày |
| 6. Đo bản cũ và bản mới | Không cần nhập | Bảng n, ms bản cũ, ms bản mới | Không có |
| 7. Thoát | Số 7 (chuỗi) | Tạm biệt! | Ngoài 1-7 báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7. |

## 2. Luồng chương trình

1. Tạo đối tượng TourBook từ dữ liệu mẫu 6 tour.
2. Lặp hiển thị menu và dùng match case xử lý lựa chọn 1 đến 7.
3. Gọi phương thức của TourBook; nếu có ValueError thì in Lỗi kèm thông báo rồi quay lại menu.
4. Chọn 7 để in Tạm biệt! và kết thúc.

## 3. Bản cũ: số bước từng thao tác

- add: duyệt kiểm tra trùng mã O(n), rồi sort() lại danh sách tốn O(n log n).
- book: duyệt tuần tự từ đầu để tìm mã tour, tốn O(n).
- next_tour: duyệt từ đầu danh sách tìm tour đầu tiên đủ ngày và đủ chỗ, tốn O(n).
- count_between: duyệt toàn bộ danh sách để đếm, tốn O(n).
- listing: chép toàn bộ danh sách, tốn O(n).

## 4. Bản mới: cấu trúc lưu, giải thuật, Big-O

- Cấu trúc lưu: từ điển seats lưu mã -> số chỗ còn (tra nhanh O(1)), kết hợp list schedule lưu các cặp (ngày, mã) luôn giữ tăng dần.
- Giải thuật và Big-O:
  - book: kiểm tra trong seats -> O(1).
  - add: kiểm tra trùng bằng seats O(1), chèn vào schedule bằng insort -> O(n).
  - count_between: tìm hai biên bằng bisect_left(a, "") và bisect_right(b, "~") rồi lấy hiệu -> O(log n).
  - next_tour: nhảy thẳng tới ngày cần tìm bằng bisect_left rồi duyệt tiếp đến khi gặp tour đủ chỗ -> O(log n + k). Trong trường hợp nhiều tour liên tiếp từ ngày d bị hết chỗ hoặc ít chỗ hơn nhu cầu, vòng lặp vẫn phải đi qua các tour đó để tìm tour hợp lệ đầu tiên nên kết quả vẫn chính xác hoàn toàn.
  - listing: duyệt schedule tạo bản sao -> O(n).

## 5. Vì sao cùng kết quả, cùng lỗi

- Các phương thức của TourBook giữ đúng thứ tự gọi hàm kiểm tra như SlowTourBook (ví dụ add kiểm tra mã và trùng mã trước rồi mới kiểm tra ngày và số chỗ; book kiểm tra mã và số chỗ trước rồi mới báo không có tour).
- Danh sách schedule xếp theo cặp (ngày, mã) giống hệt cách SlowTourBook sắp xếp nên các tour cùng ngày luôn ra đúng thứ tự mã nhỏ trước.

## 6. Số đo

Python 3.15.2, MSI GF65

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 2500 | 86.6 | 1.7 |
| 5000 | 188.8 | 1.8 |
| 10000 | 620.0 | 2.2 |

## 7. Nghiên cứu mở rộng: danh sách chia khối (nguồn đã đọc)

- Khi chèn bằng insort vào một list dài, thao tác dịch chuyển các phần tử phía sau vẫn tốn O(n). Ý tưởng chia danh sách thành nhiều khối nhỏ (như SortedList trong thư viện sortedcontainers) giữ mỗi khối ngắn vừa phải: chèn chỉ phải dịch chuyển trong khối nhỏ đó nên nhanh hơn nhiều (O(can bac hai cua n) hoặc O(log n)), nếu khối quá đầy thì tách đôi.
- Kết quả chạy nghien_cuu.py với 50000 phần tử ngẫu nhiên:
  - insort trên 1 list: 357.9 ms
  - danh sách chia khối (SimpleBlockList): 42.8 ms

Nguồn đã đọc:
1. Google AI
