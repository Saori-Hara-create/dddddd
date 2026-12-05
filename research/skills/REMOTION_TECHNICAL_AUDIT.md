# Remotion · thẩm định kỹ thuật 05/12/2026

Đã render trên Windows 11 với **remotion và @remotion/cli 4.0.548**, React/React DOM 19.2.0, Node 24.12.0, npm 11.6.2. Cài 242 package vào thư mục thử qua npm, bỏ lifecycle script và dùng package-lock v3 có integrity. Không clone/build monorepo. Điều kiện đầu vào chính thức là Node ≥16 hoặc Bun ≥1.0.3. npm là package manager được dùng trong phép thử. [Repo](https://github.com/remotion-dev/remotion) · [Yêu cầu chính thức](https://www.remotion.dev/docs)

**Giấy phép.** LICENSE đi kèm bản 4.0.548 cho cá nhân, tổ chức vì lợi nhuận tối đa ba nhân viên, tổ chức phi lợi nhuận và trường hợp đánh giá phi thương mại đủ điều kiện dùng miễn phí. Cá nhân được tạo video thương mại. Không được bán hoặc cấp phép lại sản phẩm phái sinh của chính framework theo Free License. Quyền phân phối âm thanh, font và tài sản cần xét riêng; giọng desktop trong prototype vẫn đang ở phạm vi thử riêng. Không dùng dịch vụ render, template hay element trả phí. [Giấy phép chính thức](https://www.remotion.dev/docs/license/pricing)

| Năng lực | Bằng chứng và điều kiện |
|---|---|
| Runtime và phần cứng | Node điều phối bundler, Chromium bố cục và vẽ, compositor/encoder đóng video. Dùng Chrome x64 156 đã có, profile render tạm và concurrency 2 trên máy i5-11400H, RTX 3050, RAM 16 GB. Không xác lập yêu cầu GPU riêng hay ngưỡng RAM tối thiểu từ một lần chạy. |
| Sandbox | open-browser.js bản ghim thêm no-sandbox và disable-setuid-sandbox mặc định. remotion.config.ts dùng setChromiumFlags với false để bỏ chúng và các cờ giảm cách ly liên quan. Kiểm tiến trình Chrome lúc render thấy profile riêng và không có no-sandbox. Cần giữ config khi chạy lại. [Cách ghi đè cờ](https://www.remotion.dev/docs/options/chromium-flags) |
| Render local | Toàn bộ media, font hệ thống, JS và Chrome có trên máy khi render. Cài lại lần đầu cần Internet cho npm. Tệp xuất MP4 H.264, audio AAC. Xem [phép đo](REMOTION_BENCHMARK.md). |
| Animation và hình ảnh | Composition React dùng frame, interpolate, easing bậc hai, zoom, đường bay dấu chấm, đổi PNG phản ứng. Có thể dùng SVG nội tuyến và transition theo sequence; demo dùng PNG và hard cut. Component Bubble gom cách đặt và định dạng chữ. |
| Caption và audio | Lời tiếng Anh hiển thị theo frame, WAV gốc lấy từ giây thứ 8. Không cần ASR hoặc API. Caption burn-in. Font, kích thước và vị trí vẫn sửa độc lập với nguồn WAV. |
| Preview | Studio hỗ trợ timeline và scrub theo frame. Trong benchmark đo đường sửa → xuất PNG tại một frame và kiểm tra contact sheet từ MP4. Khác với thời gian tương tác của người dùng trong Studio. [Studio](https://www.remotion.dev/docs/studio) |
| Agent Skills | Rà bản đồ bảy skill chính thức đã ghim. POC chỉ cần nguyên tắc composition, interpolation và markup. CLI và docs đủ cho still/render; không cài skill, bootstrap, ASR hoặc plugin. [Bảng đã thẩm định](REMOTION_SKILL_MAP.md) |

Chi bổ sung 0 VNĐ. Thư mục độc lập chứa mã và hướng dẫn [chạy lại](../../experiments/remotion-poc/README.md).
