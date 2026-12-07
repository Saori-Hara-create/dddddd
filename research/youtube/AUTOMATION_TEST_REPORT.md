# Kiểm thử · 06/12/2026

Phase 4.3: 18/18 test offline đạt, chạy suite tools.youtube.test_management bằng Python trong venv có Google SDK. Các ca mới kiểm request thiếu private, grant hết hạn/thu hồi và lỗi tạm thời, sai tài khoản OAuth upload, mất kết nối rồi đổi episode cùng hash, giờ quá khứ/thiếu offset và thiếu phê duyệt slot. Xem [phạm vi kiểm thử](PUBLISHER_READINESS_REPORT.md).

Phase 4.2 chạy lại 12 test local thành công sau sửa đường xác thực. Ngày 07/12, ba truy vấn Analytics thành công trên đúng kênh, cùng trả no_rows. Kiểm thử live chỉ bao gồm thao tác đọc và refresh. Kết quả live được theo dõi riêng trong [báo cáo kết nối](LIVE_CONNECTION_REPORT.md).

Kiểm offline trên Windows với py.exe 3.14. Dữ liệu giả trong thư mục tạm. Môi trường Python riêng ở TEMP cài được các bản pin trực tiếp từ PyPI và pip check thành công. Lần thử ban đầu phát hiện xung đột google-auth/oauthlib, đã sửa pin và chạy lại. SDK tạo được request videos.insert và bốn dạng reports.query với AnonymousCredentials trong lúc socket.connect bị khóa. Đây là kiểm cú pháp SDK, không kiểm quyền hay tính hợp lệ ở máy chủ.

| Thứ tự | Tình huống | Quan sát |
|---:|---|---|
| 1 | Mock auth | CLI route đúng profile; mock mine khớp ID, scope Analytics chỉ đọc. |
| 2 | Mock upload | Insert yêu cầu private; sổ nhận đúng ID sau phản hồi xác nhận. |
| 3 | Metadata | Kiểu audience sai hoặc đổi tiêu đề sau duyệt đều chặn trước insert. |
| 4 | Upload trùng | Phát lại cùng master và episode bị ràng buộc unique chặn; chỉ một insert. |
| 5 | Sai kênh | ID từ channels.list khác cấu hình thì không ghi. |
| 6 | Dry-run schedule | Trả slot dự kiến và mode, không lấy credential. |
| 7 | Analytics | Ghép header với giá trị, xử lý no_rows, retention thiếu video bị từ chối. |
| 8 | Lỗi API | Lỗi giả khi upload giữ upload_uncertain, lần gọi lại không ghi thêm. |
| 9 | Retry | Timeout cùng resumable session thử lại; chưa có URI thì dừng. |
| 10 | Secret | Nhận diện token giả và tên đường dẫn private, chấp nhận config mẫu. |
| 11 | Schedule | Chặn ASSISTED, paused, STOP, vượt cap và video public. Slot đã gửi giữ trạng thái, không gửi hai lần. |
| 12 | Phản hồi thiếu privacy | Lưu video ID với verify_privacy để chủ dự án đối soát, không chấp nhận schedule. |

Ba skill qua quick_validate; đọc thử độc lập ba tình huống thiếu Channel ID, Analytics rỗng và yêu cầu branding trước khi tạo kênh. Các quyết định lần lượt là chỉ tạo lịch nháp, ghi thiếu dữ liệu, và chuẩn bị hình mẫu chờ duyệt. Chưa kiểm tự định tuyến skill trong chat mới.

Đã quét 34 tệp bàn giao trên working tree bằng bộ nhận diện tên tệp/secret, kết quả 0 cảnh báo. Kiểm Git ignore cho config thật, token và thư mục private đều khớp. Kiểm kích thước PNG thực tế 800 × 800 và 2560 × 1440, các liên kết Markdown local của đợt bàn giao phân giải được. CLI status trả ASSISTED, paused và sổ trống. Dry-run schedule khi thiếu Channel ID chỉ tạo bản xem kế hoạch.

Phạm vi chưa thử gồm Google consent và refresh/revoke thật, upload/processing/schedule thật, Analytics/Reporting thật, handle khả dụng, tính tương thích của mọi tổ hợp metric phía server, khôi phục thủ công sau sự cố thật và việc Windows chạy task nền. Chưa lập lịch tác vụ. Cần chủ dự án chọn niche/tên/brand, cho phép live auth, chọn Channel ID, sau đó xác nhận một master Private trước thử tích hợp.
