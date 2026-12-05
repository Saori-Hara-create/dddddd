# Kiểm kê môi trường · 05/12/2026

Đối chiếu catalog thực sự được host cấp trong chat, tên thư mục cache, chỉ tên mục plugin/MCP trong config, chương trình trên PATH và [biên bản prototype](../../production/TOOLS.md). Tệp nguồn của EP001/EP002 và hai video riêng tư là ví dụ kiểm tra năng lực. Sáu niche ứng viên vẫn mở. Một nhân vật cố định hoặc phong cách 2D chỉ là lựa chọn theo tập.

| Lớp | Bằng chứng và phạm vi sử dụng |
|---|---|
| Skill hệ thống khả dụng | imagegen, openai-docs, skill-creator, skill-installer. Có thêm create-statusline, review-agent trên đĩa nhưng không được liệt kê là skill khả dụng trong catalog chat. |
| Skill cá nhân/dự án | Thư mục ~/.codex/skills chỉ có .system. Kiểm tra .agents/skills ở home và dự án không tìm thấy skill riêng. |
| Skill plugin được host cấp | computer-use; documents; pdf; Presentations; Spreadsheets và excel-live-control; template-creator; visualize; plugin-management; Pages gồm maintain-space/manage-schedules/organize-space/write-page; Sites gồm sites/sites-remix; Work Pets gồm create-pet/pets/update-pet. Tên hiển thị và hoa/thường theo catalog. Documents, PDF, presentations, template-creator và spreadsheets vừa được host cập nhật runtime 26.1204.11421. |
| Plugin có mục config | documents, pdf, spreadsheets, presentations, template-creator, codex-app-tools, browser, unified-computer-use, visualize, computer-use. Cache còn có pages, sites, plugin-management, work-pets và openai-templates. Một thư mục cache không xác nhận tài khoản bên thứ ba đã đăng nhập. |
| MCP / công cụ phiên | node_repl có mục MCP local. Host còn cấp Codex desktop, artifact session, điều khiển tài liệu, ChatGPT Space, Sites, tìm kiếm, quản lý plugin, Pets, safety settings/hotline và điều khiển UI. Công cụ web, shell, sinh ảnh và sửa tệp cũng có trong phiên. Không có YouTube Studio Analytics MCP đã xác nhận quyền đọc kênh. |
| Kết quả tìm connector | vidIQ và Metricool hiện trong danh mục với installed=false. Cả hai có chức năng đăng/lên lịch, vượt nhu cầu chỉ đọc của cuộc khảo sát. GitHub public được kiểm qua HTTPS/Git; không cần nối GitHub account. |
| Lập trình | Windows 11, i5-11400H, RTX 3050, RAM 16 GB theo hồ sơ. Python 3.14 qua py.exe, Node 24.12.0, npm 11.6.2, Git 2.52.0.windows.1, PowerShell. |
| Multimedia đã có | Xác nhận metadata Pillow 13.0.0, NumPy 2.5.5, imageio-ffmpeg 0.8.2 trong thư mục tạm prototype, binary ffmpeg-win-x86_64-v9.0.2.exe. FFmpeg/ffprobe không nằm trên PATH đã kiểm. Windows System.Speech từng tạo WAV tiếng Anh. Hai MP4 1080×1920/24 fps đã được kiểm trước đây. Package trong temp có thể bị Windows dọn, nên tra lại đường dẫn trước khi dùng. |
| Chưa chứng minh cài/chạy | remotion, Krita, Shotcut, Blender, obs64 không tìm thấy qua PATH; OBS có thư mục trong Program Files ở kiểm tra trước. Thiếu PATH chưa chứng minh thiếu ứng dụng. Chưa đo GPU/VRAM hoặc chạy thử một runtime mới. |

**Khoảng trống ưu tiên:** đánh giá punchline cho người xem quốc tế, QA file xuất có thể lặp lại, bằng chứng quyền thương mại cho từng giọng/asset, dữ liệu Analytics riêng sau khi có kênh. Có thể dùng transcript, bố cục chữ, giao diện game tự vẽ hoặc diễn xuất bằng âm thanh để thử niche, kể cả khi không dùng Kit/Hem.
