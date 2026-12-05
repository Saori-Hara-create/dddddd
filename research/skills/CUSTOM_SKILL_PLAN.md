# Một custom skill đáng cân nhắc

**Quyết định 2.0.1:** chỉ giữ shorts-export-qa, chưa tạo. Trigger là yêu cầu kiểm file Shorts đã xuất so với brief, không tự chạy khi đang viết joke hoặc nghiên cứu niche. Phạm vi quyền mặc định chỉ đọc đúng file được giao và đọc metadata/giải mã local; chỉ ghi báo cáo vào nơi được yêu cầu. Lợi ích so với prompt từng lần là giữ cùng phép đo, quy tắc cho tập cố ý im lặng và ba mức đạt/lỗi/chưa kiểm. Nhờ vậy hai lần encode có thể so với nhau mà không phụ thuộc vào cách diễn đạt prompt. Nhu cầu bổ sung cho shot design, mix và trend hiện chưa đủ để tạo thêm custom skill.

**Tên đề xuất: shorts-export-qa.** Chỉ tạo bằng skill-creator khi chủ dự án muốn kiểm lần xuất kế tiếp. Hai prototype đã có cùng định dạng và từng phải kiểm lại file sau encode, nên đây là việc đã xuất hiện thực tế. Bản kế hoạch chưa tạo thư mục skill hoặc script.

| Thành phần | Thiết kế |
|---|---|
| Nhiệm vụ | Kiểm bản MP4 riêng tư so với brief đã duyệt, đưa kết luận đạt/lỗi/chưa đo và timecode cần xem. Dùng cho animation, chữ, giao diện game tự vẽ, cảnh quay gốc hoặc kể bằng âm. |
| Đầu vào | Một đường dẫn export, độ dài mục tiêu, thoại/caption tiếng Anh nếu có, cue cần kiểm nếu tác giả cung cấp. Ghi rõ khi gag chủ đích im lặng hoặc thời lượng thay đổi. |
| Đầu ra | Một bảng kiểm trong chat gồm giá trị đo, mong đợi, sai lệch, timestamp và bước sửa nhỏ nhất. Chỉ lưu báo cáo khi được giao đường dẫn. |
| Quy trình | Tìm binary local đã dùng. Kiểm stream và giải mã sang null. Đối chiếu tỉ lệ dọc 9:16, 15–60 giây, fps/codec theo brief, lỗi giải mã và track âm. Xem các khung mở, reveal và kết, đối chiếu phụ đề, dấu câu và vùng dễ bị UI che; nghe đoạn cần kiểm khi có phương tiện. |
| Tiêu chí QA | Hai file tham chiếu có 480/624 frame tại 24 fps theo biên bản trước. Xác định được nhầm ngang/dọc hoặc lệch thời lượng từ metadata; thiếu cue/không nghe được phải ghi chưa kiểm. Không đánh trượt gag im lặng chỉ vì thiếu thoại. Giữ nguyên file nguồn, không upload hoặc render lại. |
| Giới hạn và bảo trì | Thành tích lượt xem, quyền pháp lý và mức độ gây cười nằm ngoài đầu ra kỹ thuật. Bắt đầu với một SKILL.md và mẫu bảng ngắn. Chỉ thêm helper nếu lặp thao tác đo gây sai lệch thực tế. |

Theo skill-creator, mô tả trigger hẹp như “kiểm tra bản xuất Shorts đã có theo brief”. Kiểm thử sau khi được duyệt bằng một ca đạt, một ca metadata sai và một ca thiếu bằng chứng; tách kiểm cấu trúc skill khỏi kiểm hành vi. Chưa cần tạo skill riêng cho mọi niche, prompt nhân vật, SEO hay mỗi hiệu ứng âm thanh.
