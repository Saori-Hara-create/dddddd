# Danh sách để duyệt · 05/12/2026

## Quyết định mới nhất · Phase 2.0.1

1. **joke-engineering — đã cài, đã xác nhận discovery ở scope repo.** Dùng chọn lọc khi sửa gag. [Kết quả đối chứng EP001 và EP002](JOKE_ENGINEERING_TEST.md).
2. **shorts-export-qa — giữ trong kế hoạch custom.** Chưa tạo. Bước kích hoạt hợp lý là có một bản xuất mới cần kiểm theo brief.
3. **storyboard-shot-design — đầu mối tham khảo.** Chỉ cân nhắc thẩm định sâu nếu lặp lại lỗi chuyển beat sang cảnh. Hiện chưa đề nghị cài.

Nếu sau này chọn React/Remotion, ưu tiên remotion-markup trước, bổ sung remotion-captions khi có bài toán SRT/timing. [Bản đồ](REMOTION_SKILL_MAP.md). Danh sách 2.0 bên dưới là lịch sử trước khi chủ dự án duyệt joke-engineering.

**Đề nghị duyệt đúng một skill bên ngoài cho vòng kế tiếp: joke-engineering.** Nó bổ sung khả năng chẩn đoán hook/punchline mà pipeline hình và âm không giải quyết. Cả thư mục ứng viên chỉ có một SKILL.md, không cần API key, package hoặc kết nối tài khoản. Có thể thử trên một kịch bản tiếng Anh do chủ dự án chọn, kể cả gag bằng chữ, gaming hoặc tình huống đời thường. Nên đánh giá bằng việc người đọc hiểu setup/cú kết, không dùng số chẩn đoán của skill để dự báo lượt xem. [Bản mã đã kiểm](https://github.com/jwynia/agent-skills/blob/e02ec7e226a6e4f8419fd3b88a1d8e472d421b32/skills/creative/humor/joke-engineering/SKILL.md)

| Tier | Skill / trạng thái | Quyết định |
|---|---|---|
| S · Cần ngay | Không có skill ngoài nào là điều kiện bắt buộc. skill-installer và skill-creator đã tích hợp. | Chỉ dùng helper cài sau phê duyệt, không cài lại hai công cụ hệ thống. |
| A · Prototype | **1. joke-engineering** · ứng viên cài. **2. shorts-export-qa** · custom đề xuất. | Với mục 1, thử một gag hiện có. Mục 2 chỉ viết khi cần kiểm export tiếp theo, chưa có gói để cài. |
| B · Sản xuất | **3. remotion-captions** · có điều kiện. | Chỉ đánh giá áp dụng nếu duyệt một phép thử Remotion riêng và cần sửa caption thường xuyên. |
| C · Mở rộng | remotion-multimedia và design-kpis. | Một mục cho kiểm media trong browser; một mục cho hoạch định chỉ số khi đã có dữ liệu. Đều trùng một phần năng lực hiện có. |
| Rejected · Bản hiện tại | youtube-competitor-analyzer; speech. | Skill đầu hướng dẫn lấy key từ bộ nhớ/chat; skill sau gửi thoại qua API có tính phí. |

Ba mục đánh số là thứ tự ưu tiên, chỉ mục 1 được trình cài ngay. Nguồn kích hoạt sau phê duyệt là đúng thư mục và SHA đã ghi trong [danh mục](SKILL_DISCOVERY.md). Việc duyệt một skill độc lập không bao hàm cài plugin Remotion, kết nối vidIQ, thay pipeline, quyết định niche hoặc xuất bản. Chi phí bổ sung của đợt audit là 0 VNĐ.

[Kiểm kê](SKILL_INVENTORY.md) · [So sánh theo từng skill](SKILL_COMPARISON.md) · [Bảo mật](SKILL_SECURITY_REVIEW.md) · [Kế hoạch custom](CUSTOM_SKILL_PLAN.md) · [Đánh giá Remotion](REMOTION_EVALUATION.md)
