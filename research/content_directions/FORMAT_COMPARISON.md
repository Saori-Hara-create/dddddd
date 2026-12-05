# 18 format cho một người sản xuất

Đây là lựa chọn sản xuất theo từng ý tưởng. Giờ là ước tính end-to-end cho cảnh gốc 15–30 giây, gồm viết, tạo asset, dựng, kiểm quyền, sửa một lượt và QA. Chi bổ sung 0 VNĐ khi dùng máy, điện thoại sẵn có hoặc asset tự vẽ. Camera điện thoại là điều kiện của các hàng quay thật; có thể chụp tĩnh theo từng tư thế. [Các công cụ đã kiểm](../../production/TOOLS.md) · [Giới hạn benchmark](../skills/REMOTION_BENCHMARK.md)

| Hướng · format | Cấu trúc và nhịp dựng | Công nghệ hợp nhất cho thử nghiệm | Giờ và phần việc tốn nhất |
|---|---|---|---|
| A · Quầy hàng phi lý | Đặt vé sai ngay đầu, thử luật một lần, trả hậu quả bằng vật thật | Python/Pillow tạo layer giấy, FFmpeg đặt âm chuông | 3–5; thiết kế đạo cụ đọc được |
| A · Tĩnh vật casting | Một góc máy, động tác nhỏ, đổi đối tượng được chọn | Camera sẵn có + FFmpeg ghép stop motion | 2–3; giữ ánh sáng và vị trí |
| A · Biển chỉ dẫn biết cãi | Hệ thống biển đường tự dẫn người dùng tới chỗ vô lý | Remotion local, SVG gốc và interpolation cho chữ chạy | 2–4; timing để đọc trước khi biển đổi |
| B · Poll hư cấu | Câu hỏi → tỉ lệ đổi → lộ người bỏ phiếu | Remotion, component poll riêng, không dùng UI nền tảng | 2–3; đồng bộ lượt vote và nhịp nhận ra |
| B · Bảng meme giấy gốc | Hai thẻ hình; đổi nghĩa thẻ đầu bằng lần lật sau | Camera / Pillow cho ảnh gốc, FFmpeg cắt cứng | 2–3; tìm cặp hình đủ tự giải thích |
| B · Âm thanh thành meme | Một âm đời thường thành điệp khúc, kết bằng khoảng lặng | WAV tự thu hoặc tổng hợp Python, waveform và chữ bằng FFmpeg | 3–5; mix đủ nghe trên loa nhỏ |
| C · Nhà ma mô hình | Góc máy thấp, tiếng gõ, lật vị trí của con ma | Camera với đạo cụ giấy + FFmpeg; overlay mắt bằng Pillow nếu cần | 3–5; ánh sáng và khoảng giữ trước câu chốt |
| C · Nhật ký tổng đài ma | Người trực cố xử lý cuộc gọi bằng biểu mẫu hỗ trợ | Remotion cho title card và bộ đếm cuộc gọi; WAV gốc | 2–4; hai giọng đọc phân biệt được |
| C · Bóng tay đổi vai | Bóng đe dọa tiến gần rồi lộ việc nhà đang làm | Đèn bàn, tay và giấy, FFmpeg cắt theo foley | 2–4; silhouette rõ và dễ hiểu khi im tiếng |
| D · Game UI tự thiết kế | Người chơi tuân luật, kết quả lại phá giao diện | Remotion để đổi trạng thái UI và sửa timing từng frame | 2–4; cho người ngoài game hiểu affordance |
| D · Pixel NPC | Một NPC xử lý bất tiện sau khi người chơi rời màn hình | Pillow dựng sprite 3 pose, Python đặt keyframe, FFmpeg | 3–5; vẽ sprite rõ ở kích thước nhỏ |
| D · Nhật ký chơi tự quay | Cắt đúng quyết định sai và hậu quả; lời bình gắn hành động | Chức năng ghi màn hình có sẵn nếu dùng được, FFmpeg cắt. Chỉ chọn game cho phép thương mại, lưu điều khoản, tắt nhạc cấp phép riêng | 3–6; lấy take và kiểm quyền. Nếu chưa có game đủ quyền, chọn UI gốc |
| E · Cận tay tại quầy | Một vật, một câu hỏi quen, một bằng chứng buồn cười | Camera cố định và FFmpeg; phiếu, logo cửa hàng đều tự tạo | 1,5–3; timing đạo cụ và chữ cuối |
| E · Fake chat gia đình | Lời nhắn thực dụng bị hiểu quá sát nghĩa; ảnh trả lời tiết lộ hậu quả | Remotion cho bubble hư cấu và ảnh tự chụp | 2–4; cắt chữ thừa, giữ tiếng Anh tự nhiên |
| E · Hai đôi giày POV | Cùng né nhau, tăng một nhịp, gặp lại ở cửa | Camera từ đầu gối trở xuống hoặc ảnh chụp theo tư thế, FFmpeg | 2–4; dàn không gian và continuity |
| F · Camera trực đêm | Gieo quy tắc, hiện sai lệch, lật vị trí người quan sát | Pillow + Python + FFmpeg, cùng ảnh nền cho camera và monitor | 3–5; logic góc nhìn và manh mối cuối |
| F · Phụ đề đi trước tiếng động | Chữ báo động xuất hiện, âm đến trễ, dòng cuối đổi người bị nhắm | Remotion cho timestamp chữ, foley tự thu | 2–3; canh âm chính xác mà vẫn hiểu khi tắt tiếng |
| F · Truyện âm thanh một phòng | Đoán khoảng cách qua ba tiếng, hình cuối xác nhận hướng âm sai | WAV gốc, Python phối và FFmpeg ghép ảnh tĩnh minh họa do tác giả vẽ | 3–5; mono vẫn phải nhận ra tiến trình |

AI có thể đề xuất cách nén thoại, tạo nháp bố cục hoặc kiểm tiếng Anh. Người làm tự quyết nhịp, biến cố và cú kết từng tập. Tranh AI là tùy chọn khi có quyền khai thác và quota sẵn có; mọi format trên đều có đường làm bằng tay. Python là pipeline hiện hành. Chọn Remotion trong một hàng chỉ định công nghệ hợp cho format khi chủ dự án duyệt.
