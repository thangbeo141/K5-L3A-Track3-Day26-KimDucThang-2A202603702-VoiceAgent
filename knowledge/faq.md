# Cẩm nang dữ liệu Python

Hỏi đáp tiếng Việt cho người mới học Python 3.12. Phạm vi gồm các thao tác thông dụng với list, tuple, dict và set. Các câu giải thích và ví dụ được viết cho trợ lý đọc thành tiếng.

Nguồn tham khảo

- [Python Tutorial — Data Structures](https://docs.python.org/3.12/tutorial/datastructures.html)
- [Python Standard Library — Built-in Types](https://docs.python.org/3.12/library/stdtypes.html)
- [Python Standard Library — sorted](https://docs.python.org/3.12/library/functions.html#sorted)

## Thêm phần tử vào cuối list bằng append hay extend?

Append đặt một đối tượng vào cuối list. Extend duyệt đối tượng truyền vào và thêm từng phần tử của nó. Ví dụ, thêm list gồm hai số bằng append tạo một phần tử là list con, còn extend thêm hai số riêng.

## Chèn giá trị vào giữa danh sách bằng insert thế nào?

Dùng phương thức insert của list với vị trí chèn và giá trị cần thêm. Chỉ số không chèn ở đầu. Nếu cần thêm vào cuối list, dùng append.

## Xóa phần tử bằng remove hay pop?

Remove xóa lần xuất hiện đầu tiên của một giá trị và báo ValueError nếu giá trị vắng mặt. Với list, pop lấy ra và trả về phần tử ở chỉ số được chọn. Nếu bỏ chỉ số thì pop lấy phần tử cuối.

## Chỉ số âm (negative index) lấy phần tử từ cuối list thế nào?

List đánh chỉ số từ không, tính từ đầu danh sách. Chỉ số âm một trỏ đến phần tử cuối, âm hai trỏ đến phần tử ngay trước đó. Khi không có phần tử tại chỉ số đó, truy cập trực tiếp báo IndexError.

## Cắt một đoạn list bằng slicing hoạt động thế nào?

Slicing dùng chỉ số bắt đầu, chỉ số dừng và tùy chọn bước nhảy. Giá trị ở chỉ số dừng nằm ngoài kết quả. Ví dụ, lát cắt từ một đến ba lấy hai phần tử ở chỉ số một và hai.

## Sắp xếp bằng sort hay sorted?

Phương thức sort sắp xếp ngay trên list gốc và trả về None. Hàm sorted nhận một iterable và tạo list mới đã sắp xếp. Cả hai nhận reverse bằng True để xếp theo thứ tự giảm dần.

## Sao chép nông list lồng nhau có tác dụng gì?

Phương thức copy tạo list ngoài mới và giữ tham chiếu đến những phần tử trong list cũ. Nếu một phần tử là list con, thay đổi trực tiếp list con đó có thể thấy từ cả hai list ngoài.

## Tạo list mới bằng list comprehension thế nào?

List comprehension dùng một biểu thức và một vòng for trong ngoặc vuông, có thể có thêm điều kiện if để lọc. Ví dụ, duyệt mỗi số trong list cũ và đưa bình phương của các số dương vào list mới.

## Tạo tuple chỉ có một phần tử thế nào?

Đặt dấu phẩy sau giá trị, ví dụ số ba theo sau bởi dấu phẩy trong ngoặc tròn. Nếu viết số ba trong ngoặc tròn mà thiếu dấu phẩy, kết quả vẫn là một số nguyên.

## Tuple bất biến có chứa được list con không?

Tuple bất biến nghĩa là các vị trí của nó giữ nguyên phần tử đã gán lúc tạo. Tuple có thể chứa list. Bạn có thể sửa nội dung của list ấy, còn việc gán lại một vị trí trong tuple sẽ báo TypeError.

## Unpacking tuple vào nhiều biến là gì?

Đặt nhiều biến ở vế trái phép gán để nhận từng phần tử theo thứ tự. Nếu không có biến đánh dấu bằng dấu sao, số biến phải bằng số phần tử. Ví dụ, gán một cặp tọa độ cho hai biến x và y.

## Lấy giá trị dict bằng get khi thiếu khóa thế nào?

Dict get trả về giá trị của khóa nếu có. Nếu khóa vắng mặt, nó trả về giá trị mặc định do bạn truyền vào, hoặc None khi bạn bỏ qua giá trị mặc định. Truy cập trực tiếp bằng ngoặc vuông với khóa vắng mặt báo KeyError.

## Duyệt cặp key và value của dict bằng items thế nào?

Gọi phương thức items của dict rồi dùng hai biến trong vòng for để nhận lần lượt khóa và giá trị. Một vòng for duyệt trực tiếp dict nhận lần lượt các khóa.

## Kiểm tra khóa trong dict bằng in thế nào?

Biểu thức với in trên dict kiểm tra sự tồn tại của khóa. Muốn tìm một giá trị, dùng in trên kết quả của phương thức values.

## Loại phần tử trùng bằng set có giữ thứ tự không?

Chuyển một danh sách sang set sẽ gom các phần tử trùng thành một phần tử. Set không bảo đảm thứ tự ban đầu. Nếu cần vừa bỏ trùng vừa giữ thứ tự xuất hiện của các phần tử hashable, có thể tạo dict bằng dict.fromkeys rồi lấy các khóa thành list.

## Tìm giao của hai set bằng intersection thế nào?

Dùng phương thức intersection hoặc toán tử và thương mại để lấy các phần tử có mặt trong cả hai set. Ví dụ, set gồm một và hai giao với set gồm hai và ba cho kết quả là set chỉ có số hai.

## Tìm hiệu của hai set bằng difference thế nào?

Hiệu A trừ B chứa các phần tử thuộc A nhưng không thuộc B. Dùng phương thức difference của A với đối số B, hoặc dùng dấu trừ giữa hai set. Đổi chỗ A và B thường cho kết quả khác.

## Tạo set rỗng bằng set() hay cặp ngoặc nhọn?

Gọi set không đối số để tạo tập hợp rỗng. Dùng cặp ngoặc nhọn không có nội dung sẽ tạo một dict rỗng. Cặp ngoặc nhọn có các phần tử phân cách bằng dấu phẩy có thể biểu diễn một set.
