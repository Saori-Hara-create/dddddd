# Kiểm tra công cụ · 04/12/2026

Ngày 06/12 bổ sung [CLI quản lý một kênh](../tools/youtube/README.md) tách khỏi pipeline dựng. Python 3.14 chạy mock; SDK Google và backend Windows Vault đã import trong venv riêng. [Kiểm toán API và lịch](../research/youtube/YOUTUBE_API_AUDIT.md).

| Công cụ | Kiểm tra | Dùng cho prototype |
|---|---|---|
| Python 3.14 trên Windows | Đã chạy qua py.exe. | Chuẩn bị tài sản và dựng hai bản riêng lẻ. |
| Pillow 13.0.0 và NumPy 2.5.5 | Đã nạp và sử dụng từ thư mục tạm. | Hình gốc, PNG alpha, sheet, storyboard và hiệu ứng âm thanh tổng hợp. |
| FFmpeg qua imageio-ffmpeg 0.8.2 | Lệnh ffmpeg không có trên PATH. Binary miễn phí trong gói đã thực sự encode hai bản MP4. | H.264, yuv420p, AAC mono, 1080 × 1920, 24 fps. [FFmpeg](https://ffmpeg.org/download.html) · [imageio-ffmpeg](https://github.com/imageio/imageio-ffmpeg) |
| Windows System.Speech | Đã liệt kê giọng desktop tiếng Anh có sẵn và tạo WAV tại máy. | Một chất giọng máy khô cho cả hai bản thử riêng tư. Chưa rà quyền phân phối giọng cho bản thương mại. |
| Krita và Shotcut | Đã kiểm tra nguồn chính thức; đây là lựa chọn biên tập thủ công, chưa chạy thử hai ứng dụng này. | Có thể nhập PNG/WAV để sửa màu, nhịp cắt và thay giọng. [Krita](https://krita.org/en/) · [Shotcut](https://shotcut.org/) |

Chi phí bổ sung 0 VNĐ. Các phụ thuộc dùng để dựng nằm trong thư mục tạm; ảnh, asset, âm thanh và video nằm trong dự án. Lời thoại, cảnh, âm báo và tranh bãi biển do dự án sáng tác. Chưa xây pipeline tự động hóa cho các tập tương lai.

## Phase 2.2 · 05/12/2026

Remotion 4.0.548 và React 19.2.0 cài cục bộ cho [POC riêng](../experiments/remotion-poc/README.md), có lockfile. Chrome sẵn có, render sandbox bật. Python + Pillow + FFmpeg tiếp tục dựng prototype. Last30days 4.9.0 và yt-dlp 2026.11.23 chỉ chạy trong thư mục tạm để thử tìm kiếm ẩn danh. [Quyết định và số đo](../research/skills/TOOL_INTEGRATION_DECISION.md).
