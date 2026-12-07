# Lộ trình YouTube Shorts

**Phase 4.3** hoàn tất kiểm tra offline publisher, ưu tiên sản xuất nội dung sau xác minh grant upload. Lịch phát và quyền ghi cho từng video cần phê duyệt riêng.

**Phase 4.2** đã hoàn tất tích hợp chỉ đọc trên kênh thật. Báo cáo retention theo video chờ có nội dung được chủ dự án duyệt xuất bản. Giữ nguyên hạn mức xuất bản 0.

**Phase 4.1** đã tạo kênh Mildly Ominous. Đã thiết lập nhận diện và mặc định tải lên trong [Studio](channel/CHANNEL_SETUP_REPORT.md). EP004 chờ brief sản xuất.

**Mốc hiện tại · Phase 4, 05/12/2026.** Đã áp dụng quy trình nghiên cứu theo từng video vào [Gaming Comedy POC EP003](production/episodes/EP003/SELECTED_CONCEPT.md). Chủ dự án xem [bản dựng riêng](exports/EP003_gaming_poc.mp4) và có thể chọn hướng thử tiếp từ [Phase 3](research/content_directions/TOP_3_RECOMMENDATIONS.md).

| Giai đoạn | Công việc | Kết quả |
|---|---|---|
| 1 · Định vị và khảo sát | Đối chiếu kênh Shorts hài, hoạt hình, gaming và horror comedy. Xác định cách thử trong giới hạn 0 VNĐ. | Hoàn thành vòng nghiên cứu ngày 04/12/2026. Có [bằng chứng và quy trình](research/SHORTS_RESEARCH.md), [5 format và 30 ý tưởng](research/SHORTS_FORMATS_IDEAS.md). |
| 2 · Prototype Production — đang duyệt bản thử | Dùng một thiết kế tạm cho gag tin nhắn #25 và horror comedy #20. | Đã xuất riêng tư [EP001](exports/EP001_prototype.mp4) và [EP002](exports/EP002_prototype.mp4), có kịch bản, storyboard, âm, prompt và timeline. |
| 2b · Duyệt bản thử EP001/002 | Xem trên điện thoại có và không âm thanh. Đánh giá dáng Kit/Hem, thời điểm đọc được dấu chấm ở EP001, kích thước nhân viên trong ảnh ở EP002 và nhịp giọng máy. | Chủ dự án chọn phong cách hoặc yêu cầu chỉnh trước khi mở rộng số tập. |
| 3 · Chọn hướng nội dung | So sánh sáu niche độc lập, đối chiếu mẫu Shorts cùng tuổi và đề xuất ba bài thử. | Đã bàn giao. Chủ dự án chọn ba prototype trước khi sản xuất. |
| 4 · Sản xuất theo tín hiệu mới | Dùng trend-humor-research, kiểm quyền và lưu quyết định theo từng tập. | EP003 đã render và kiểm kỹ thuật. |
| 4 · Quản lý kênh song song | Từ QA qua metadata, Private, phê duyệt lịch và phản hồi Analytics. | [CLI và kiểm thử mock](research/youtube/AUTOMATION_TEST_REPORT.md) đã sẵn sàng. Chờ duyệt niche/tên/brand, Channel ID và live auth. Mốc kế tiếp sau đó là thử duy nhất một master Private được xác nhận. |
| Sau khi xuất bản · Đánh giá sau khi chủ dự án quyết định đăng | So sánh các tập cùng tuổi ở ngày thứ 7, xem lại ngày 28. Xét tỷ lệ ở lại, % xem trung bình, điểm rơi trước punchline và giờ sản xuất. | Giữ format có kết quả lặp lại và đủ nhẹ để làm tiếp. Ít lượt phân phối thì kéo dài mẫu. |
| 5 · Tối ưu | Cân nhắc Python/FFmpeg cho phụ đề, cân âm, xuất bản nháp và kiểm định dạng khi đã nhận diện nút thắt. | Đo chênh lệch thời gian và nghe/xem kiểm tra tập đã dựng. |

Khảo sát [năm niche video dài](research/MARKET_RESEARCH.md) thuộc giai đoạn trước. Các mức chi và bảng xếp hạng của khảo sát đó chỉ áp dụng cho giả định video ngang tám phút.

## Phase 5 · Duyệt EP004
- [x] Nghiên cứu trực tiếp, chọn một pitch mỗi hướng A/B/C, dựng và rà bản local hướng A.
- [ ] Chủ dự án xem EP004, đánh giá nhịp cuối, khả năng hiểu khi tắt âm và chất âm loa điện thoại.
- [ ] Sau phê duyệt riêng, chọn thử B1, C1 hoặc thử upload Private. Giữ các hướng còn lại ở dạng ứng viên.

## Phase 5.1 · Duyệt ba hướng độc lập
- [x] Dựng và QA EP005 (horror comedy) và EP006 (relatable humor). EP004 là bản đối chứng.
- [x] Hoàn thành [bảng so sánh biên tập](production/CONTENT_DIRECTION_COMPARISON.md) và cập nhật hai thư viện.
- [ ] Chủ dự án xem ba bản và chọn hướng phát triển. Giữ ASSISTED, paused = true, daily_publish_limit = 0.
