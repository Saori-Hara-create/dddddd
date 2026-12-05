# FreeLLMAPI trên Windows · 05/12/2026

Repo cung cấp bộ định tuyến tương thích OpenAI. Khi chọn model auto, nếu một nguồn bị giới hạn, router có thể thử nguồn còn khả dụng. Việc này không cấp thêm lượt cho tài khoản ChatGPT/Codex. Khi tất cả nguồn hết quota hoặc lịch sử vượt cửa sổ ngữ cảnh của các model đủ điều kiện, request vẫn có thể thất bại. [README tại commit đã kiểm](https://github.com/tashfeenahmed/freellmapi/blob/65443a8d3e025dce77e05c7a8c77509e73b5f21b/README.md) · [Mã router](https://github.com/tashfeenahmed/freellmapi/blob/65443a8d3e025dce77e05c7a8c77509e73b5f21b/server/src/services/router.ts)

1. Trên Windows 11, tác giả ưu tiên bản desktop có chữ ký từ [Microsoft Store](https://apps.microsoft.com/detail/9PBN6G8K2B7F).
2. Mở Open Dashboard từ khay hệ thống. Dùng địa chỉ thực tế do app hiển thị. Thêm khóa của nhà cung cấp mình được phép dùng vào Keys, ưu tiên endpoint miễn phí và kiểm quota của chính tài khoản đó.
3. Xếp nguồn trong Fallback Chain, chọn auto trong Playground, thử bằng nội dung không nhạy cảm. Khi nối client khác, dùng địa chỉ desktop cộng /v1 và unified API key từ dashboard. Khóa và nội dung chat riêng không đưa vào Git.

Router local vẫn gửi prompt đến nhà cung cấp cloud khi chọn model cloud. Với chat dự án dài, dùng PROGRESS.md để bàn giao sang phiên mới. Đây là kết quả đọc mã và tài liệu; chưa cài ứng dụng hoặc kết nối tài khoản. [Hướng dẫn cài](https://github.com/tashfeenahmed/freellmapi/blob/65443a8d3e025dce77e05c7a8c77509e73b5f21b/docs/en/install/01-install.md)
