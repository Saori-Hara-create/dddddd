# Quyết định tích hợp công cụ · Phase 2.2 · 05/12/2026

| Công cụ | Quyết định đề xuất | Bằng chứng làm thay đổi quyết định |
|---|---|---|
| Last30days 4.9.0 | Giữ web research làm cách lấy mẫu hiện tại. Chưa cài skill vào .agents/skills. Engine có thể tìm metadata YouTube ẩn danh để tham khảo video cũ. | 0/10 URL YouTube đúng kỳ; Reddit public lỗi DNS cục bộ. Wizard có nhánh tự cài CLI và runtime có đường tải binary. Chỉ xét lại khi có đường chạy ghim đủ thành phần và chứng minh lấy được mẫu đúng kỳ. [Audit](LAST30DAYS_AUDIT.md) · [Ba phép thử](LAST30DAYS_TEST.md) · [Tín hiệu thị trường](LAST30DAYS_TREND_REPORT.md) |
| Remotion 4.0.548 | Giữ dự án POC riêng để chủ dự án duyệt. Python tiếp tục là pipeline chính. | Render local thành công; chi phí bổ sung 0 VNĐ. Cùng cảnh Python xuất nhanh hơn. Giá trị đáng thử về sau là chỉnh bố cục chữ, scrub và dùng lại component khi có nhiều biến thể. [Thẩm định](REMOTION_TECHNICAL_AUDIT.md) · [Benchmark](REMOTION_BENCHMARK.md) · [Video](../../exports/REMOTION_POC.mp4) |

Mốc tiếp theo sau khi chủ dự án xem video và báo cáo là chọn một trong sáu hướng độc lập: Absurd Comedy, Internet Humor & Meme, Horror Comedy, Gaming Comedy, Relatable Comedy hoặc Micro Horror. Dấu chấm và nhân vật trong EP001 phục vụ đối chứng kỹ thuật. Đợt này không đánh giá retention, không đăng video và không chuyển pipeline.
