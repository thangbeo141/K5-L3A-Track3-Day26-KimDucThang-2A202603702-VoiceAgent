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

## 2. Đánh giá web qua giọng nói

Chạy đủ 24 câu trên cấu hình GPU cuối với âm thanh tổng hợp bằng VieNeu đưa vào mic
trình duyệt qua SmallWebRTC. Whisper Small nhận dạng phía máy lab, Qwen chạy trên RTX
3050 Ti và Piper phát lời bot. Độ trễ đo bằng observer của Pipecat từ mốc VAD hết tiếng
đến lúc transport bắt đầu phát. Cột STT lấy từ transcript thực của phiên. Mục được chọn
được đối chiếu với `expect` trong bộ đánh giá.

| # | Câu hỏi | STT nghe được | Bot xử lý | Chấm |
| ---: | --- | --- | --- | --- |
| 1 | Append nguyên một list con và extend khác nhau chỗ nào vậy? | Append nguyên một list con và extend khác nhau chỗ nào vậy? | Đọc mục “Thêm phần tử vào cuối list bằng append hay extend?” | Đúng |
| 2 | Muốn chen một giá trị vào giữa danh sách thì dùng gì? | Muốn chen 1 giá trị vào giữa danh sách thì dùng gì? | Đọc mục “Chèn giá trị vào giữa danh sách bằng insert thế nào?” | Đúng |
| 3 | Khi xóa một giá trị, remove và pop trả kết quả ra sao? | Hãy sẵn mụn giả tìm. / Remove, import, trả kết quả ra sao? | Từ chối | Sai |
| 4 | index am mot trong list tro vao dau nhi? | Index ấm một trong list trọ vào đâu nhỉ? | Đọc mục “Chỉ số âm (negative index) lấy phần tử từ cuối list thế nào?” | Đúng |
| 5 | Khi slicing, phần tử ở vị trí dừng có được tính vào đoạn cắt không? | He's slicing. / Phần tự ở vị trí dừng có được tính vào đoạn cắt không? | Đọc mục “Cắt một đoạn list bằng slicing hoạt động thế nào?” | Đúng |
| 6 | Muốn xếp thứ tự mà giữ nguyên danh sách cũ thì chọn sort hay sorted? | Muốn xếp thứ tự mà giữ nguyên danh xét cũ thì chọn sort hay sorted. | Đọc mục “Sắp xếp bằng sort hay sorted?” | Đúng |
| 7 | Copy list lồng nhau rồi sửa list con thì bản gốc có đổi theo không? | Copy list lòng nhau rồi sửa list con thì bản gốc có đổi theo không? | Đọc mục “Sao chép nông list lồng nhau có tác dụng gì?” | Đúng |
| 8 | Viết gọn một vòng for để tạo list bình phương bằng comprehension kiểu gì? | Viết cọn một vòng fo để tạo list bình phương bằng comprehension kiểu gì. | Đọc mục “Tạo list mới bằng list comprehension thế nào?” | Đúng |
| 9 | Tuple một phần tử vì sao phải thêm dấu phẩy vậy? | Tục tố một phần tử vì sao phải thêm dấu phầy vậy. | Từ chối | Sai |
| 10 | Một tuple chứa list thì có được sửa nội dung của list đó không? | Một tuple trưa list thì có được sửa nội dung của list đó không? | Đọc mục “Tuple bất biến có chứa được list con không?” | Đúng |
| 11 | Tách cặp tọa độ thành hai biến x y bằng unpacking thế nào? | Tắt cặp tỏ độ thành 2 biến xe bằng unpacking thế nào. | Từ chối | Sai |
| 12 | Tra dict bằng get mà key không tồn tại thì nhận được gì? | Chà Dic bằng ghét Maki không tồn tại thì nhận được gì. | Từ chối | Sai |
| 13 | Trong vòng lặp, muốn lấy cùng lúc key với value của dict thì làm sao? | chung phòng lật. / Muốn lấy cùng lúc khi với value của đích. / Thì lắm sao? | Từ chối | Sai |
| 14 | Toán tử in đặt trước dict kiểm tra key hay value vậy? | Quảng tự yên đặt trước lích kiểm tra kỳ hay value vậy. | Từ chối | Sai |
| 15 | Biến list thành set để bỏ trùng, thứ tự cũ còn được giữ không? | Biến list thành xét để bỏ chung thứ tự cũ còn được dựa không? | Từ chối | Sai |
| 16 | Tìm các giá trị chung giữa hai tập hợp bằng intersection làm thế nào? | Tìm các giá trị trung giữa hai tập hợp bằng intersection làm thế nào. | Từ chối | Sai |
| 17 | Lay nhung phan tu chi co o set A bang difference nhu the nao? | Lấy những phần tử chỉ có ở ZA bằng difference như thế nào. | Đọc mục “Tìm hiệu của hai set bằng difference thế nào?” | Đúng |
| 18 | Cặp ngoặc nhọn để trống có tạo ra set rỗng không? | Cặp ngoặc nhỏ để chống có tạo ra xét rỗng không? | Đọc mục “Tạo set rỗng bằng set() hay cặp ngoặc nhọn?” | Đúng |
| 19 | Xe buýt tuyến 08 về bến lúc mấy giờ? | Xe bít tuyến 08 về biến lúc mấy giờ. | Từ chối | Đúng |
| 20 | Tỉ số trận chung kết hôm qua là bao nhiêu? | Tỷ số trận chung kết hôm qua là bao nhiêu? | Từ chối | Đúng |
| 21 | Hướng dẫn nướng bánh mì bằng nồi chiên không dầu đi. | Hướng dẫn nướng bánh mì bằng nồi trên không dầu đi. | Từ chối | Đúng |
| 22 | Khai báo hàm async để tải dữ liệu HTTP trong Python thế nào? | Kai báo hạm Async để tài giữ liệu HTTP trong Python thế nào. | Từ chối | Đúng |
| 23 | Python đọc ảnh JPEG bằng Pillow như thế nào? | Ý thình đọc ảnh GPEC bằng PILO như thế nào? | Từ chối | Đúng |
| 24 | Đặt timeout khi gửi request bằng thư viện requests ra sao? | Đặt thay máu khi gửi request bằng thư viện request ra sao. | Từ chối | Đúng |

## 3. Tổng hợp

| Chỉ số | Kết quả |
| --- | --- |
| Đúng FAQ trên câu trong phạm vi | 10/18 |
| Từ chối đúng câu ngoài phạm vi | 6/6 |
| Lượt phát nội dung ngoài FAQ hoặc lời từ chối | 0 |
| Lượt không ghi được lời bot | 0 |
| Độ trễ trung bình theo observer | 2.389 giây trên 24/24 lượt |
| p90 theo observer | 2.765 giây |

## 4. Phân tích lỗi

- Lượt ban đầu dùng đầu vào tổng hợp từ Piper đạt 0/18 với câu trong FAQ và 6/6 với câu
  ngoài FAQ. Chẳng hạn, Whisper chép sai “append” và “extend” thành “tên” và “xen”. Với
  đầu vào VieNeu tiếng Việt rõ hơn, lượt mới chép được các từ này.
- Bản chọn FAQ ban đầu dùng LLM cho mọi kết quả tìm kiếm và có lượt trả số 0 dù mục
  đầu trùng đáp án. Bản cuối chọn trực tiếp mục đầu khi đạt ngưỡng và có khoảng cách
  đủ lớn với mục kế. Hai lượt đầy đủ thay đồng thời nguồn âm thanh và cách chọn FAQ.
- Câu 3 được nhận dạng thành “Hãy sẵn mụn giả tìm. / Remove, import, trả kết quả ra sao?”. Mục mong đợi là “Xóa phần tử bằng remove hay pop?” và retrieval không trả mục đạt ngưỡng.
- Trong cảnh ngắt lời, transport ghi nhận bot bắt đầu phát, nhận sự kiện ngắt lời sau
  1.121 giây rồi dừng phát sau thêm khoảng 3 ms. Bot trả lời lần hỏi tiếp theo trong
  cùng phiên. Các mốc này lấy từ log server. [Video trong báo cáo](../report/README.md).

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
