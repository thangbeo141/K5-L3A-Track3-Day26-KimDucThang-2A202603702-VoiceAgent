# Kiến trúc Trợ lý Dữ liệu Python

## 1. Luồng xử lý

Trợ lý phục vụ người mới học Python 3.12. Phạm vi tài liệu gồm các thao tác cơ bản với
`list`, `tuple`, `dict` và `set`, chẳng hạn chèn phần tử, cắt danh sách, tra khóa
và lấy giao của hai tập hợp.

```mermaid
flowchart LR
    A[Mic trình duyệt] --> B[WebRTC]
    B --> C[STT tiếng Việt]
    C --> D[User aggregator và VAD]
    D --> E[LLM]
    E <-->|search_knowledge| F[FAQ Markdown]
    E --> G[TTS tiếng Việt]
    G --> H[WebRTC và loa]
    D --> I[Transcript JSONL]
    H --> J[Assistant aggregator]
    J --> I
```

User aggregator dùng Silero VAD để xác định đoạn có giọng nói và phối hợp với cơ chế xác
định hết lượt của Pipecat. Assistant aggregator lưu phần lời của bot sau transport. Mỗi
kết nối có một transcript riêng trong `logs/`.

## 2. Cấu hình ban đầu

| Thành phần | Provider hoặc model | Giá trị | Lý do |
| --- | --- | --- | --- |
| STT | OpenAI `gpt-4o-transcribe` | Ngôn ngữ `vi` | Đầu vào tiếng Việt thường xen tên phương thức tiếng Anh. |
| LLM | OpenAI `gpt-4.1-mini` | Temperature `0.3`, tối đa `300` token | Hỗ trợ gọi hàm và đủ chỗ diễn đạt một ví dụ ngắn. |
| TTS | OpenAI `gpt-realtime-2.1-mini` | Giọng `marin`, tốc độ `1.0` | Phát âm tiếng Việt và các tên phương thức Python. |
| VAD | Silero | Im lặng `0.2` giây, confidence `0.7`, cho phép ngắt lời | Mốc so sánh cho thí nghiệm về độ trễ và ngập ngừng. |
| Retrieval | `knowledge/faq.md` | 18 mục, `KB_TOP_K=3`, `KB_MIN_SCORE=0.2` | Điểm n-gram có IDF, khớp tiêu đề được ưu tiên. |

Các nguồn Python chính thức được dẫn ở đầu [FAQ](knowledge/faq.md). Tên, vai trò, lời chào
và hướng dẫn phát âm nằm trong [cấu hình mẫu](.env.example).

### Cấu hình cục bộ trên máy lab

Whisper Small dùng CPU với lượng tử hóa int8. Qwen3-1.7B Q4_K_M chạy qua llama.cpp trên
RTX 3050 Ti 4 GB bằng Vulkan. Piper dùng giọng `vi_VN-vais1000-medium` trên CPU.
Với `LLM_SELECT_FAQ=true`, pipeline gọi `search_knowledge` trên câu STT. Mục đầu đủ
0.22 điểm và hơn mục kế ít nhất 0.08 điểm được đọc trực tiếp. Với các kết quả còn lại,
LLM chọn số thứ tự trong các mục tìm được. Bot phát nguyên văn đáp án đã chọn hoặc báo
thiếu thông tin nếu tìm kiếm rỗng, LLM chọn 0 hoặc trả một số nằm ngoài danh sách.

## 3. Cách bám tài liệu

Prompt yêu cầu gọi `search_knowledge` trước khi trả lời câu hỏi kiến thức. Tool tìm trong
FAQ sau khi chuẩn hóa chữ thường và bỏ dấu tiếng Việt. Với `found=false` hoặc khi kết quả
chỉ trùng từ khóa mà thiếu thông tin để trả lời, bot thông báo chưa có thông tin trong tài
liệu. Với câu chào hoặc cảm ơn, bot có thể phản hồi trực tiếp. Câu trả lời dùng tối đa ba
câu ngắn theo mặc định.

Transcript chứa văn bản STT, lời bot và cờ `interrupted` khi phù hợp. Giữ transcript đầy
đủ trong `logs/` trên máy. Trích đoạn đưa vào báo cáo cần bỏ thông tin cá nhân.

## 4. Thí nghiệm tuning

Mỗi cấu hình chạy một phiên Chrome SmallWebRTC mới với cùng năm câu số **1, 5, 12, 15
và 19** trong [bộ đánh giá](eval/questions.json). Phát cùng các tệp âm thanh câu hỏi vào
luồng mic của trình duyệt. Câu hỏi do Piper tổng hợp, phát liên tục theo từng câu. Dùng
Windows, Python 3.12.10, Pipecat 1.18.0 và Qwen trên RTX 3050 Ti. WebRTC và API LLM kết nối
qua loopback của máy lab. Mỗi biến thể thay đúng một tham số.
Bảng tuning ghi kết quả của bản thử trước khi chỉnh ngưỡng chọn đáp án FAQ.

Độ trễ đo từ cuối âm thanh đầu vào đến tiếng đầu của bot trong Web Audio. Một lượt bị cắt lời
khi bot bắt đầu phát tiếng trước khi tệp câu hỏi phát xong. Một lượt đúng khi bot đọc
đáp án tương ứng trong FAQ hoặc từ chối câu ngoài phạm vi. Mỗi cấu hình có đủ năm số đo.

| Cấu hình | Thay đổi từ baseline | Latency TB (s) | Lượt bị cắt lời | Đúng / 5 | Quan sát |
| --- | --- | ---: | ---: | ---: | --- |
| Baseline cục bộ | `VAD_STOP_SECS=0.2`, `TTS_SPEED=1.0` | 3.061 | 0 | 1 | Từ chối đúng câu 19. |
| VAD 0.6 | `VAD_STOP_SECS=0.6` | 3.519 | 0 | 1 | Thêm 0.458 giây trung bình. |
| VAD 1.0 | `VAD_STOP_SECS=1.0` | 3.847 | 0 | 1 | Thêm 0.786 giây trung bình. |
| TTS nhanh | `TTS_SPEED=1.25` | 2.793 | 0 | 1 | Trung bình thấp nhất trong năm lượt, giữ cùng số câu đúng. |

Giữ VAD 0.2 giây vì hai mức VAD cao hơn đều chậm hơn và số lượt cắt lời như nhau. Đánh
giá 24 câu ở tốc độ đọc mặc định 1.0 để ưu tiên giọng đọc dễ theo dõi. Chênh lệch giữa
hai tốc độ TTS chỉ được quan sát trên năm lượt và chưa đủ để kết luận hiệu quả chung.
Các lượt từ chối nhầm chủ yếu xuất hiện sau khi STT nghe sai từ trong câu hỏi tổng hợp.

## 5. Xử lý sự cố

| Tình huống | Hành vi | Bằng chứng hiện có |
| --- | --- | --- |
| Ngoài phạm vi | Lịch sự thông báo chưa có thông tin trong tài liệu. | 6/6 câu ngoài phạm vi được từ chối đúng trong lượt đánh giá ban đầu. |
| STT nghe sai hoặc câu mơ hồ | Prompt yêu cầu hỏi lại ngắn gọn. | Chờ thử bằng giọng nói. |
| Người dùng ngắt lời bot | `ALLOW_INTERRUPTIONS=true` cho phép người dùng mở lượt mới khi bot đang nói. | Đã thử qua WebRTC. Transport báo ngừng phát khoảng 3 ms sau sự kiện ngắt lời trong phiên demo. |
| API key lỗi, hết quota hoặc mất kết nối | `voice-agent check --online` kiểm tra key và phân biệt lỗi kết nối, 401/403 và 429. Khi dịch vụ lỗi lúc đang chạy, đọc terminal để chẩn đoán. | Kiểm thử cấu hình thực hiện offline. |
| Người dùng im lặng | Bot chờ lượt mới. | Chờ thử trên WebRTC. |

## 6. Chạy lại

Trên Windows với Python 3.12, cài môi trường và sao chép cấu hình theo [README](README.md).
Chạy `voice-agent check --online`, `voice-agent eval` và `voice-agent run`. Dùng Chrome
hoặc Edge mở `http://localhost:7860/client`. Khi thay tham số tuning, khởi động lại agent
và kết nối lại trình duyệt. Ghi phiên bản `pipecat-ai`, máy, trình duyệt, micro và mạng
cùng kết quả đo.
