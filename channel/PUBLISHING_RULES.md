# Quyền phát hành

| Mode | Upload | Lịch |
|---|---|---|
| ASSISTED (mặc định) | Codex chuẩn bị tệp và metadata; chủ dự án upload | Nháp local |
| SEMI_AUTONOMOUS | Upload Private trong phạm vi release đã duyệt | Chủ dự án duyệt riêng video và giờ UTC trước mỗi lịch |
| AUTONOMOUS | Batch release được duyệt rõ | Chạy các video/slot trong batch đã cấp, đến hạn mức UTC/ngày |

Chỉ chủ dự án cho phép đổi mode. Config mẫu paused, daily limit 0. Bộ điều khiển này dùng allowlist theo fingerprint cho upload và video ID + giờ cho schedule ở cả hai mode ghi. Người dùng có thể duyệt trước cả danh sách. Kiểm các video ngoài CLI trong Studio khi phân bổ số suất còn lại.

Trước upload, kiểm đúng Channel ID, master QA, hình/thoại/SFX/footage có quyền, originality, metadata tiếng Anh, không hứa sai hook hoặc spam hashtag, tiêu chuẩn cộng đồng, khả năng phù hợp quảng cáo, đối tượng trẻ em, khai báo thay đổi/tổng hợp khi cần. Đọc bản cuối có âm và khi tắt tiếng. So trùng nội dung bằng mắt và bằng hash. Đối chiếu danh mục category có thể gán ở khu vực. Với AI, xem cảnh thực tế giả có thể khiến người xem hiểu nhầm; ghi quyết định từng tập. [Disclosure](https://support.google.com/youtube/answer/14328491) · [Made for kids](https://support.google.com/youtube/answer/9528076) · [Advertiser-friendly](https://support.google.com/youtube/answer/6162278) · [Community Guidelines](https://www.youtube.com/howyoutubeworks/policies/community-guidelines/)

Đọc processing, quyền riêng tư và kết quả kiểm tra bản quyền/kiếm tiền trong Studio trước schedule. Chủ dự án phải duyệt các thay đổi ngoài batch. Bản private từng public không đủ điều kiện cho publishAt. CLI chỉ lập lịch tương lai cho ID đã tự ghi sổ. Dừng khẩn cấp chặn lượt ghi tiếp theo; chủ dự án rà và hủy từng lịch đã giao cho YouTube qua Studio. Không thao túng tương tác, đối đáp bình luận giả, đổi quyền sở hữu, truy cập thanh toán hoặc xóa/sửa video công khai.
