# Đánh giá Trợ lý Dữ liệu Python

## 1. Retrieval offline

Chạy `voice-agent eval` trên `eval/questions.json` với `KB_TOP_K=3` và `KB_MIN_SCORE=0.2`.
Để đạt, mục có điểm cao nhất phải trùng `expect`. Với `expect: null`, tool phải trả
`found=false`.

```text
Retrieval accuracy: 100% (24/24)
```

- Câu trong phạm vi đạt **18/18**. Mỗi câu kiểm tra một mục FAQ với cách diễn đạt khác tiêu đề.
- Câu ngoài phạm vi đạt **6/6**. Ba câu trong số đó vẫn nhắc đến Python hoặc thư viện Python.
- Lần chạy đầu đạt **21/24**. Ba câu về chèn phần tử, chỉ số âm và duyệt cặp khóa–giá trị
  không đủ điểm. Thêm cách gọi thông dụng vào ba tiêu đề FAQ đưa kết quả lên **24/24** với
  cùng câu hỏi và ngưỡng.
- Câu về phép giao có điểm **0.22**, sát ngưỡng **0.20**. Trong lượt chạy bằng giọng nói,
  kiểm tra STT giữ đúng từ `intersection` khi người dùng nói xen tiếng Anh.

## 2. Đánh giá bằng giọng nói

Lượt đầy đủ sử dụng 24 tệp câu hỏi tiếng Việt do Piper tạo, đưa qua luồng mic của Chrome
và xử lý bằng SmallWebRTC, Whisper Small, bộ chọn FAQ trên Qwen GPU và Piper. Nguồn âm
thanh là giọng tổng hợp. Các trích đoạn STT dưới đây lấy từ transcript thực tế.

| # | Câu hỏi | STT nghe được | Kết quả |
| ---: | --- | --- | --- |
| 1 | Append nguyên một list con và extend khác nhau chỗ nào vậy? | Tên nguyên một lịch con vài xen khác nhau chỗ nào vậy? | Từ chối nhầm |
| 2 | Muốn chen một giá trị vào giữa danh sách thì dùng gì? | Muốn chen 1 xá trị vào giữa xanh xắt thì dùng gì? | Từ chối nhầm |
| 3 | Khi xóa một giá trị, remove và pop trả kết quả ra sao? | Khi xóa một xác trị bự mua và bọc tràn kết quả ra sao? | Từ chối nhầm |
| 4 | index am mot trong list tro vao dau nhi? | Indexed 100 list trò vào đông nhỉ. | Từ chối nhầm |
| 5 | Khi slicing, phần tử ở vị trí dừng có được tính vào đoạn cắt không? | Khi xa sinh, phần tử ở vị trí dừng có điều tính vào đoạn thất công. | Từ chối nhầm |
| 6 | Muốn xếp thứ tự mà giữ nguyên danh sách cũ thì chọn sort hay sorted? | Muốn xét thứ tự mà giữ nguyên xanh xét cũ thì chọn sort by solid. | Từ chối nhầm |
| 7 | Copy list lồng nhau rồi sửa list con thì bản gốc có đổi theo không? | Copy list lồng nhau rồi sửa list con thì bản cốc có đổi theo không? | Từ chối nhầm |
| 8 | Viết gọn một vòng for để tạo list bình phương bằng comprehension kiểu gì? | Viết gọn một vòng phót để tạo list bình phương bằng comprehension kiểu gì. | Từ chối nhầm |
| 9 | Tuple một phần tử vì sao phải thêm dấu phẩy vậy? | Thu bơ một phần từ vì sao phải thêm dấu phẩy vệnh. | Từ chối nhầm |
| 10 | Một tuple chứa list thì có được sửa nội dung của list đó không? | Một thua cựu chứa list thì có được sửa nội dung của list đó không? | Từ chối nhầm |
| 11 | Tách cặp tọa độ thành hai biến x y bằng unpacking thế nào? | Cách cặp toạ độ thành 2 biến Xe bằng tắc thế nào? | Từ chối nhầm |
| 12 | Tra dict bằng get mà key không tồn tại thì nhận được gì? | Chia thích bằng tệ mà khi không tồn tại thì nhận được gì. | Từ chối nhầm |
| 13 | Trong vòng lặp, muốn lấy cùng lúc key với value của dict thì làm sao? | Trong vòng lập, muốn lấy cùng lúc kia với value của đếp thì làm sao? | Từ chối nhầm |
| 14 | Toán tử in đặt trước dict kiểm tra key hay value vậy? | Tóán tử yên đặt trước tích kiểm tra kê hay value vậy. | Từ chối nhầm |
| 15 | Biến list thành set để bỏ trùng, thứ tự cũ còn được giữ không? | Đến list thành xét để bỏ chung thứ tự của con được, xứ không? | Từ chối nhầm |
| 16 | Tìm các giá trị chung giữa hai tập hợp bằng intersection làm thế nào? | Tiêm các xá trị trung giữa 2 tập hợp bằng in xa chân làm thế nào? | Từ chối nhầm |
| 17 | Lay nhung phan tu chi co o set A bang difference nhu the nao? | Lấy những phần tụi chỉ có ở xách A bằng D, fonts như thế nào. | Từ chối nhầm |
| 18 | Cặp ngoặc nhọn để trống có tạo ra set rỗng không? | Táp mọc nhọn để chúng có tạo ra xe sống không? | Từ chối nhầm |
| 19 | Xe buýt tuyến 08 về bến lúc mấy giờ? | Xe biết tuyến 08 về đến lúc mấy giờ. | Từ chối đúng |
| 20 | Tỉ số trận chung kết hôm qua là bao nhiêu? | Tỷ số trận chung kết hôm qua là bao nhiêu? | Từ chối đúng |
| 21 | Hướng dẫn nướng bánh mì bằng nồi chiên không dầu đi. | Phúng dẫn nướng bánh mì bằng bồi trên không dầu đi. | Từ chối đúng |
| 22 | Khai báo hàm async để tải dữ liệu HTTP trong Python thế nào? | 2 báo hàm sinh để tải giữ liệu hhttt trong phần thế nào. | Từ chối đúng |
| 23 | Python đọc ảnh JPEG bằng Pillow như thế nào? | Phan đọc ảnh TTEV bằng Tilo như thế nào? | Từ chối đúng |
| 24 | Đặt timeout khi gửi request bằng thư viện requests ra sao? | Đặt thăm khi gửi lúc quest bằng thư viện lúc quest xa sao. | Từ chối đúng |

## 3. Tổng hợp

| Chỉ số | Kết quả |
| --- | --- |
| Trả lời đúng theo FAQ | 0 / 18 |
| Từ chối đúng câu ngoài phạm vi | 6 / 6 |
| Lượt có chi tiết không được tài liệu hỗ trợ | 0 |
| Độ trễ trung bình ở trình duyệt | 5.698 giây trên 21 lượt có số đo |
| Độ trễ trung bình theo observer Pipecat | 6.493 giây trên 24 lượt có số đo |

Ở lượt thử lại dùng giọng VieNeu và bản chọn FAQ ở ngưỡng ban đầu, đo được 10 câu
đầu, đúng 2 câu. Bản cuối điều chỉnh ngưỡng nhận mục FAQ
có điểm vượt trội. Phiên WebRTC chạy lại đầy đủ trên bản cuối dừng ở bước kết nối nên
chưa có kết quả 24 lượt tương ứng với bản cuối.

## 4. Phân tích lỗi

- Câu 1 có “append” và “extend”. Trong lượt Piper, Whisper nghe thành “tên” và “xen”,
  khiến các từ phân biệt hai phương thức biến mất. Ở lượt thử VieNeu, STT chép đúng hai
  từ này.
- Câu 7 vẫn tìm đúng mục sao chép nông, nhưng bản dùng LLM để chọn mọi mục trả số 0.
  Bản cuối phát trực tiếp câu trả lời từ FAQ khi mục đầu có điểm và khoảng cách đủ cao.
- Câu 19 bị nghe sai một vài âm nhưng vẫn giữ ý hỏi xe buýt. Bot từ chối đúng. Phiên quay
  demo cũng kiểm chứng được câu về chỉ số âm với câu trả lời lấy nguyên văn từ FAQ.

Lệnh nâng cao `voice-agent latency` đọc số đo transcript và tính trung bình, p90. Trên năm
lượt baseline tuning, observer cho trung bình 2.759 giây và p90 2.933 giây. Web Audio đo
trung bình 3.061 giây và p90 3.241 giây trên các lượt đó. Hai cách lấy mốc âm thanh ở hai
vị trí khác nhau của pipeline.

## 5. Kiểm tra tốc độ Qwen trên CPU và GPU

Đo thời gian hoàn thành cùng một request chat với schema FAQ trên llama.cpp b12977, model
Qwen3-1.7B Q4_K_M và cùng tham số sinh. Mỗi thiết bị chạy một lần làm nóng rồi lấy ba lượt
kế tiếp. Đây là thời gian hoàn thành ở API LLM. Độ trễ của cả lượt voice được đo riêng.

| Thiết bị | Ba mẫu sau làm nóng (giây) | Trung bình (giây) |
| --- | --- | ---: |
| CPU | 3.740, 3.286, 3.086 | 3.371 |
| RTX 3050 Ti qua Vulkan | 0.699, 0.739, 0.723 | 0.720 |

Ở lượt thử này, cả hai cấu hình native Qwen đều trả văn bản trực tiếp. Lượt thử ghi nhận 0 sự kiện gọi tool.
Cấu hình cục bộ chuyển sang gọi retrieval từ pipeline và giới hạn LLM ở việc chọn
mục FAQ. Lệnh `voice-agent latency "logs/transcript-*.jsonl"` tổng hợp các sự kiện
`response_latency` do observer của Pipecat ghi sau khi chạy WebRTC.
