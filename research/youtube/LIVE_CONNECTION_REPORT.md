# Phase 4.2 · Kết nối kênh Mildly Ominous

Ngày 06/12/2026, YouTube Data API v3 trả đúng một kênh từ channels.list(mine=true): Mildly Ominous, ID `UC8AM-vFcgi7SMIQ_15Q2eMg`, customUrl `@mildlyominous`, uploads playlist `UU8AM-vFcgi7SMIQ_15Q2eMg`. API trả về viewCount, subscriberCount, hiddenSubscriberCount và videoCount. Profile read đã được cấp youtube.readonly. Ngày 07/12/2026 đã dùng profile analytics với youtube.readonly và yt-analytics.readonly, làm mới token và đối chiếu lại đúng ID trước khi gọi Analytics. Chi phí phát sinh 0 VNĐ.

**Tiến độ Cloud.** Đã xác minh trạng thái Enabled của cả YouTube Data API v3 và YouTube Analytics API trong project Mildly Ominous (`mildly-ominous`). Đã điền tên ứng dụng, chọn email chủ kênh làm email hỗ trợ và liên hệ, chọn External (Testing). Google đã lưu External/Testing và tài khoản chủ kênh đã có trong danh sách test users. Đã tạo Mildly Ominous Desktop, kiểm tra project_id trong JSON và lưu ngoài repository. Grant đọc đã được lưu trong Windows Credential Manager sau khi xác minh đúng ID.

## Phase 4.3 · Quyền upload

Chủ kênh đã duyệt mở OAuth upload. Đã khởi chạy consent với youtube.upload và youtube.readonly. Đang chờ callback và kiểm Channel ID bằng cùng grant. Chưa kiểm thử upload hoặc schedule thật.

## Kết quả Analytics ngày 07/12/2026

reports.query thành công trong kỳ 29/11–05/12/2026 theo giờ Pacific. Báo cáo theo ngày chấp nhận views, engagedViews, estimatedMinutesWatched, averageViewDuration, averageViewPercentage, likes, comments và subscribersGained. Theo quốc gia và nguồn truy cập, API chấp nhận views, engagedViews và estimatedMinutesWatched. Cả ba trả về no_rows. Kỳ này kết thúc trước khi kênh có video để phân tích. Chưa kiểm thử retention vì cần một video thật. Bản phản hồi chi tiết chỉ lưu ngoài Git.

## Điều kiện kiểm thử

1. Chủ dự án đăng nhập Cloud Console. Dùng một project riêng, bật hai API, cấu hình External/Testing với chủ kênh và tạo Desktop client. JSON ở ngoài Git.
2. Cấp profile read và kiểm tra channels.list(mine=true). Phải trả về duy nhất ID đích trước khi ghi grant. Đọc snippet, statistics và uploads playlist.
3. Sau khi đúng ID, cấp profile analytics chỉ đọc và kiểm tra reports.query. Trả về thành công với rows trống là kết nối hợp lệ. HTTP lỗi chưa xác minh được metric. Kết quả riêng ở thư mục local.
4. Profile upload và schedule chưa được cấp hay thử. ASSISTED, paused, hạn mức xuất bản 0. Module có đường upload private dạng resumable, registry chống lặp, kiểm processing và lịch nhưng chưa kiểm thử trên Google. Lệnh channel-info trong tiến trình mới đã dùng refresh grant thành công để gọi Data API.

## Quota

Google công bố hạn mức mặc định riêng 100 videos.insert/ngày và 100 search.list/ngày, cùng 10.000 đơn vị/ngày cho các phương thức còn lại. channels.list tốn 1 đơn vị. Đã đọc Quotas & System Limits của project ngày 07/12/2026. Queries per day = 10.000, Search Queries per day = 100 và Video Uploads per day = 100. Quota này độc lập với quyền OAuth và hạn mức xuất bản local bằng 0. Từ 02/11/2026 YouTube cho phép public/unlisted trong quota mặc định với project chưa audit. Dự án vẫn bắt buộc private khi insert. [Quota chính thức](https://developers.google.com/youtube/data/determine_quota_cost) · [videos.insert](https://developers.google.com/youtube/v3/docs/videos/insert)
