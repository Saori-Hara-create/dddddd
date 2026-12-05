# Ba prototype đề xuất để chủ dự án chọn

| Ưu tiên | Prototype và kịch bản hoàn chỉnh | Câu hỏi cần trả lời trước khi làm cả series |
|---:|---|---|
| 1 | E1 · [Do You Want the Receipt?](SAMPLE_SCRIPTS.md#e1--do-you-want-the-receipt--17-s) | Một bàn tay và mẩu giấy có làm khán giả nhận ra chuyện của mình mà không cần thấy mặt? |
| 2 | D1 · [Your Inventory Is Full](SAMPLE_SCRIPTS.md#d1--your-inventory-is-full--18-s) | Luật inventory có tự giải thích được với cả người không quen RPG? |
| 3 | A1 · [Please Take a Number](SAMPLE_SCRIPTS.md#a1--please-take-a-number--22-s) | Hai tấm vé có đủ để người xem hiểu tại sao một khách nhận bánh, người kia nhận bột? |

**E1 · Hài đời thường.** Một cảnh quay thật từ trên bàn, cắt vào tay, nền xám và cuộn giấy trắng để giữ chữ cuối rõ. Chuẩn bị một viên pin, hộp carton giả máy in, giấy nối dài, phiếu cuối tự in/vẽ, hai tay áo, tiếng beep và tiếng kéo giấy tự làm. Công nghệ đề xuất là quay bằng camera có sẵn, ghép và cân tiếng bằng FFmpeg. Dự toán 1,5–3 giờ: 15–25 phút viết/đọc thử, 25–50 phút làm đạo cụ và quay, 35–70 phút dựng, 15–35 phút sửa/QA. Bản thử đạt mục tiêu nếu người xem kể lại được chính xác máy in đã in gì, đọc được dòng cuối trên điện thoại và hiểu ngay cả khi tắt tiếng. Nếu phải giải thích phần cuối, chỉnh cận cảnh và khoảng giữ trước khi thêm thoại.

**D1 · Hài luật game.** Quay màn hình một game hư cấu bằng composition, phong cách UI hai màu, một màu nhấn cho chìa khóa. Asset gồm nền cửa, khóa, key, túi 16 ô, con trỏ, thùng rác, hai hộp lỗi, ba âm tự tổng hợp. Remotion POC là công nghệ ứng viên thích hợp cho ba trạng thái UI; có thể dựng bằng Pillow/FFmpeg nếu chủ dự án chọn giữ toàn bộ prototype trên Python. Dự toán 2–4 giờ: 20–35 phút viết, 40–75 phút vẽ, 45–85 phút timing, 15–45 phút sửa/QA. Mời một người ít chơi game diễn giải vì sao các ô biến mất; kiểm khi tắt âm và khi thu nhỏ. Nếu họ tưởng video lỗi phát, giữ hình chiếc túi và nhãn “16 slots” lâu hơn.

**A1 · Hài phi lý.** Quầy bánh bằng giấy cắt, máy cố định, màu riêng cho hai tấm vé. Asset gồm quầy, vé YESTERDAY/TOMORROW, chuông, tay áo khác nhau, bột, cục bột nhào, ổ bánh cắt lát và tiếng sột soạt. Python/Pillow xếp layer, FFmpeg ghép tiếng. Dự toán 3–5 giờ: 25–50 phút thử luật và thoại, 50–90 phút làm asset, 75–110 phút dựng, 30–50 phút sửa/QA. Sau một lượt xem, người xem phải chỉ đúng ai nhận bột và giải thích vé có liên quan gì. Nếu chỉ nhớ quầy bánh kỳ lạ mà không hiểu cú chốt, ưu tiên làm rõ vé trước khi thêm cảnh.

**Cách duyệt chung.** Nếu có người xem thử, cho xem một lần không gợi ý; ghi lại nguyên văn họ nghĩ chuyện gì xảy ra và chỗ phải đọc lại. Có thể cho thêm một lượt tắt tiếng. Mẫu nội bộ nhỏ dùng để phát hiện lỗi hiểu chuyện. Với từng bản, ghi tổng giờ viết, làm asset, dựng, sửa, QA và số asset có thể dùng lại; ghi riêng giờ sửa caption hoặc đổi timing sau phản hồi. Đánh giá công nghệ qua khả năng sửa lỗi đó, chất lượng và công bảo trì. Chưa giao sản xuất hay chọn nhận diện kênh. [Sáu kịch bản đầy đủ](SAMPLE_SCRIPTS.md) · [Điểm và điều kiện đổi hạng](NICHE_RANKING.md)

Bản kịch bản ở ba liên kết trên đã cập nhật cue hình và nhịp kết. Các nhánh N trong [kho humor](../humor/ORIGINAL_IDEAS.md) là lựa chọn thay thế chưa duyệt.
