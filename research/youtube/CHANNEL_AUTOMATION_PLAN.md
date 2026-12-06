# Vận hành và lịch

| Cách chạy | Ai thực thi | Điều kiện và điểm dừng |
|---|---|---|
| Trong chat | Codex thực hiện đề bài hiện tại, dùng skill theo công đoạn | Kết thúc khi bàn giao. Không mặc định chạy sau khi đóng chat. |
| Windows Task Scheduler | Task chạy CLI bằng đúng tài khoản Windows có Vault, đường dẫn tuyệt đối tới Python, working directory repo | Máy hoạt động và có mạng cho lệnh API; có thể chạy báo cáo ngoài Git. Chưa đăng ký task. Không mặc định Task Scheduler có quyền gọi AI. |
| Hàng đợi local | Config duyệt trước + SQLite giữ chỗ từng release và slot | Chạy bằng CLI từng job. Chưa có daemon/worker nền. Trạng thái uncertain giữ chỗ đến khi đối chiếu. |
| Codex Automations | Job agent theo lịch nếu môi trường/tài khoản hỗ trợ | Phải xác minh quyền, giới hạn sử dụng và khả năng chạy khi máy tắt trước khi dựa vào. Chưa yêu cầu tạo lịch thật. |
| Native scheduled publishing | Máy chủ YouTube công khai sau khi đã nhận publishAt | Máy cá nhân có thể tắt; dừng task local không hủy lịch đã chuyển lên YouTube. Chủ dự án kiểm/xóa lịch trong Studio khi cần. |

**Triển khai theo cổng.** Phase 4 tiếp tục → duyệt thương hiệu và một kênh → auth chỉ đọc → kiểm Channel ID → duyệt một master + fingerprint → cho phép SEMI_AUTONOMOUS và upload Private thử → kiểm status, processing và Studio → chỉ lên lịch khi có phê duyệt cụ thể. AUTONOMOUS cần ủy quyền rõ cho batch, ngày UTC, hạn mức và điểm dừng. Cấu hình không tự nâng quyền. Chưa đăng ký lịch, đổi mode hay public trong vòng mock.

**Điều hành ngày chạy.** Dùng status để liệt kê ID, trạng thái và slot local. So với Studio trước batch, trừ cả lịch thủ công khỏi số suất dự án. pause/emergency-stop tạo STOP cục bộ, kiểm giữa các chunk và trước schedule. resume gỡ cờ local, vẫn tôn trọng paused và mode trong config. Với request đang bay, chờ kết quả/đối soát; với lịch đã nhận, hủy trong Studio khi được phép. [Quy tắc phát hành](../../channel/PUBLISHING_RULES.md) · [Chiến lược phản hồi](../../channel/CONTENT_STRATEGY.md)
