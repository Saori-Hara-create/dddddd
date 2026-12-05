# Khả năng sáng tạo trong phiên Codex · 05/12/2026

Đối chiếu catalog host, hướng dẫn cục bộ và manifest plugin. “Có” chỉ năng lực đã xuất hiện trong phiên. Đợt này không tạo asset, đăng nhập dịch vụ hay kiểm video bằng render mới.

| Công cụ / tình trạng | Công việc có thể đảm nhiệm | Điều kiện và giới hạn |
|---|---|---|
| imagegen · skill và tool có | Tạo nhân vật, nhiều biểu cảm, background, từng panel storyboard và cutout nền trong; có thể dùng ảnh tham chiếu gốc của người dùng. | Built-in không cần API key riêng. Chưa xác nhận hạn mức/điều kiện miễn phí cho lượt tiếp theo. Không dùng CLI/API trả phí. Kiểm continuity bằng sheet đặt cạnh nhau, giữ phương án vẽ local. |
| visualize · skill có | Trình bày trong chat các phương án bố cục, thứ tự reveal, vùng chữ và timing để so trước khi dựng. | Hợp với sơ đồ/tương tác trong hội thoại. Không phải trình xuất MP4, kho background hay công cụ đo audio. |
| computer-use · có trên Windows | Mở bản có sẵn bằng giao diện local khi được giao, kiểm preview ở kích thước nhỏ, lần lượt xem frame/caption và biểu cảm. | Thao tác có thể làm thay đổi UI. Cần chọn đúng cửa sổ; screenshot chứng minh một trạng thái, không chứng minh cả đoạn có âm hoặc đồng bộ. |
| Xem ảnh local và Python/Pillow/FFmpeg · có | Đặt các biểu cảm, background và khung reveal cạnh nhau để xét silhouette, độ đọc và continuity. Đọc thông số file, giải mã bản đã có, phân tích mức âm. | Hợp QA kỹ thuật và bảng hình; chất lượng hài, ý đồ, nhịp ngừng cần đánh giá biên tập. Kiểm âm phải có nghe hoặc phép đo thích hợp. |
| skill-creator · có | Chuẩn hóa việc QA lặp lại qua trigger, mẫu đầu ra và ca kiểm. | Không tự tạo sprite, âm thanh hay storyboard. Chưa tạo custom skill. |
| skill-installer · có | Xác minh nguồn và đưa đúng skill vào phạm vi đã duyệt. | Không cấp API key, bản quyền asset, runtime, tài khoản hoặc quyền cài skill liên quan. |
| Web research · có | Tìm công trình tham khảo, xác minh tác giả, ghi ngày đối chiếu xu hướng, tra license; phân tích ảnh công khai khi thực sự truy cập được ảnh. | Số view công khai không cho biết retention; nguồn tìm được không mặc định có quyền tái sử dụng. Không tải meme của người khác để dựng lại. |
| creative-production · có mã nguồn, chưa xác nhận khả dụng trong phiên | Manifest 0.1.25 nêu ý tưởng chiến dịch, concept image, moodboard và social asset. | Không thấy skill intake/produce trong catalog host hoặc thư mục cache creative-production. Manifest Proprietary; chưa xác minh quyền dùng, chi phí hoặc backend. Không dựa vào plugin này để đạt ngân sách 0. [Manifest](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/creative-production/.codex-plugin/plugin.json) |

**Lựa chọn theo tác phẩm:** gag tin nhắn có thể dùng khung chữ tự thiết kế; horror có thể chỉ cần ảnh tĩnh và âm; gaming comedy có thể dùng giao diện game gốc. So sánh hai khung đầu/cuối trên điện thoại trước khi quyết định cần bao nhiêu chuyển động. Khi mục tiêu là phân tích hình có sẵn, ưu tiên mở đúng ảnh local thay cho tạo thêm ảnh.
