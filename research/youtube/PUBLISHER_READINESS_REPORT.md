# Phase 4.3 · Publisher readiness

Ngày kiểm tra 07/12/2026. Project mildly-ominous, kênh UC8AM-vFcgi7SMIQ_15Q2eMg. Chi phí bổ sung 0 VNĐ. External/Testing, ASSISTED, paused và giới hạn phát 0/ngày.

| Hạng mục | Bằng chứng và giới hạn |
|---|---|
| Live chỉ đọc | Phase 4.2 đã kiểm ID, refresh, statistics, uploads playlist và ba truy vấn Analytics. Trạng thái OAuth upload nằm ở [báo cáo live](LIVE_CONNECTION_REPORT.md). |
| Quyền tối thiểu | Upload dùng youtube.upload cho videos.insert và youtube.readonly cho channels.list(mine=true) trên cùng grant. Chỉ lưu grant sau khi đúng ID. Không xin youtube.force-ssl cho profile này. |
| Upload offline | Manifest duyệt cả SHA-256 và metadata. Registry khóa episode và digest theo kênh trước khi gửi. Kiểm private tường minh và cấm publishAt tại insert. Kiểm private trong phản hồi trước khi đánh dấu uploaded_private. |
| Mất kết nối | SDK ghim phiên bản dùng PUT rỗng để hỏi offset/trạng thái sau lỗi truyền chunk, sau đó tiếp tục cùng session. Backoff tối đa ba retry trong phiên. Nếu không xác nhận kết quả, registry giữ khóa. Sau restart hoặc kết quả mơ hồ, đối chiếu video ID, master, privacy và processing trong Studio trước khi xử lý sổ. Không tự insert lần hai. |
| Lịch | videos.update cần scope phù hợp như youtube.force-ssl. Kiểm quyền ghi, fingerprint lần upload, registry private, kết quả processing, video ID, kênh, chủ duyệt đúng slot, hạn mức theo ngày UTC và ETag. Đầu vào ISO 8601 có offset, quy UTC, cách hiện tại trên 5 phút. Gửi private cùng publishAt. Mốc quá khứ có thể public ngay. Chỉ lên lịch video chưa từng phát hành; registry chỉ biết lịch sử trong module. Chủ kênh phải đối chiếu sửa đổi ngoài Studio khi duyệt slot; Google kiểm tra điều kiện cuối cùng. |
| Chưa thử thật | Upload bytes, lỗi mạng giữa upload, processing video, quota khi ghi, public và schedule. Không có grant schedule. Kiểm thử mock không chứng minh Google sẽ chấp nhận một release cụ thể. |

## Vận hành định kỳ

- **Python local** có thể làm mới grant, kiểm channel-info, đọc processing của ID đã biết, thu Analytics và báo tình trạng registry. Hàng chờ hiện là manifest cùng sổ giao dịch; chưa triển khai worker chạy nền.
- **Windows Task Scheduler** có thể chạy Python của venv theo lịch với cùng tài khoản Windows để dùng Vault. Máy phải hoạt động và có mạng. Kiểm tra danh sách task theo tên dự án chưa thấy tác vụ. Chưa đăng ký lịch hoặc đo uptime.
- **Codex Automations** phù hợp khi cần tổng hợp, soạn hoặc đánh giá bằng AI. Chưa tạo lịch hay xác minh khả năng truy cập Vault khi không có phiên người dùng. Không dùng làm điều kiện để job Python chạy.
- **YouTube native scheduling** thực thi lịch đã được máy chủ chấp nhận dù máy local tắt. Dừng CLI không hủy lịch phía YouTube. Phase này chưa gửi lịch.

[Trạng thái video và publishAt](https://developers.google.com/youtube/v3/docs/videos#status.publishAt) · [videos.update và scopes](https://developers.google.com/youtube/v3/docs/videos/update) · [Quy tắc duyệt nội bộ](../../channel/PUBLISHING_RULES.md)
