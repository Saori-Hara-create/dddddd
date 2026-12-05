# So sánh Last30days với web research · 05/12/2026

**Kết quả:** trong 30 ngày lịch 06/11–05/12/2026, web research tìm được ví dụ đúng kỳ cho cả ba câu hỏi. Last30days không cung cấp URL đúng kỳ nào trong cấu hình đã thử. Đường YouTube hoạt động và trả metadata hữu ích, nhưng khi không có video mới, adapter ghi rõ “0 within date range, keeping all”. Nếu chỉ đọc tiêu đề báo cáo 30 ngày sẽ dễ diễn giải sai.

## Phép thử thực tế

Engine 4.9.0 chạy riêng trong profile tạm trên Windows. Preflight Reddit mất 4,04 s; sau khi thêm yt-dlp vào PATH tạm, preflight mất 3,77 s và nhận diện YouTube. Đã xác minh SHA-256 wheel yt-dlp 2026.11.23 theo metadata PyPI và cài riêng vào TEMP, bỏ dependency. Không lấy video làm tài sản. Mỗi chủ đề chạy hai lượt riêng với --quick --days=30 --research-only --no-research-persistence --emit=json và --search=reddit hoặc youtube. Chế độ quick bỏ transcript; sử dụng planner xác định mặc định của engine. Phép thử đánh giá khả năng tự tìm từ câu hỏi rộng; chưa đo tác động của kế hoạch truy vấn nhiều nhánh. [Bản yt-dlp](https://pypi.org/project/yt-dlp/2026.11.23/) · [Cô lập và quyền](LAST30DAYS_AUDIT.md)

| Câu hỏi | Reddit / thời gian | YouTube URL trong JSON cuối / đúng kỳ / thời gian | Web tích hợp sau sàng lọc |
|---|---|---|---|
| English internet humor and meme trends | unreachable, 0 / 10,14 s | 2 / 0 / 19,09 s | 2 URL của cùng một cuộc bình chọn, 1 tín hiệu độc lập. Một trang chỉ đối chiếu được bằng chỉ mục. |
| Gaming comedy and RPG memes | unreachable, 0 / 10,12 s | 2 / 0 / 18,30 s | 2 thread có liên kết tới bài và thảo luận, cùng một cộng đồng. Tuổi bài tương đối. |
| Horror comedy and micro horror Shorts | unreachable, 0 / 10,00 s | 6 / 0 / 15,62 s | 2 URL micro horror có tiêu đề tiếng Anh và ngày cụ thể, thêm 1 ví dụ Tamil tách riêng. Thiếu mẫu horror comedy tiếng Anh đã xác minh độ dài. |

Reddit keyless báo getaddrinfo failed. Yêu cầu HTTP riêng từ máy cũng không phân giải được www.reddit.com. Web tích hợp chạy qua hạ tầng khác. Không suy ra Reddit ngừng hoạt động. Đếm URL là số mục phân biệt, không phải số tác giả độc lập. Các lần web search đầu chạy song song khoảng 2,9 s tổng theo đồng hồ công cụ; còn các lượt mở nguồn và tinh chỉnh truy vấn, không có số tổng end-to-end. Thời gian engine ở bảng là từng subprocess gồm khởi động. Chi phí bổ sung đo được ở cả hai bên là 0 VNĐ.

## Bằng chứng từ JSON YouTube

Ngày và lượt xem là metadata engine trả ở lần thử. URL cho phép kiểm tra lại, lượt xem có thể thay đổi.

| Nhóm | Ngày đăng | Lượt xem | Video |
|---|---|---:|---|
| Meme | 2026-01-25 | 1755899 | [Every Year Famous Memes (1990-2025)](https://www.youtube.com/watch?v=H1ZFpqSTcGI) |
| Meme | 2026-09-12 | 449709 | [Most Popular Memes: Who Ruled the Internet? (2004–2026)](https://www.youtube.com/watch?v=HlE9IJqxWR4) |
| RPG | 2022-08-27 | 389250 | [YTP: Omori RPG Battle (Contains spoilers for Omori)](https://www.youtube.com/watch?v=83vlgR2d7R0) |
| RPG | 2024-02-02 | 250668 | [The RPG Series That Creates Comedy Gold](https://www.youtube.com/watch?v=g5kuK-OQlBo) |
| Horror | 2025-01-20 | 71622 | ['PARENTAL' - A Micro Horror Film](https://www.youtube.com/watch?v=INPKBhh3P6U) |
| Horror | 2021-04-19 | 103 | [THE FORBIDDEN CHEW TOY - 30-ISH-SECOND HORROR-COMEDY MICRO SHORT FILM](https://www.youtube.com/watch?v=9hAl_rrD2E4) |
| Horror | 2024-01-28 | 478 | [Code Dead / Horror Comedy Micro Short Film](https://www.youtube.com/watch?v=k_zrQ_gcVuA) |
| Horror | 2017-10-31 | 54266 | [THE DOOR - A one minute micro-short thriller/horror film (Film Riot / Filmstro)](https://www.youtube.com/watch?v=qD8Azhqi8yM) |
| Horror | 2021-01-17 | 20 | [THE HORROR - NO INTERNET (COMEDY MICRO SHORT)](https://www.youtube.com/watch?v=oermZ4uVOeA) |
| Horror | 2026-03-24 | 42 | [Local Meetup (Micro Horror Short Film)](https://www.youtube.com/watch?v=zYCogRh6ptI) |

Web research cho phép loại ngay bài tổng hợp, kiểm tra đúng ngôn ngữ, ngày xuất bản và đủ điều kiện Shorts; chất lượng phụ thuộc khả năng mở trang và người lọc. Last30days có trường ngày, URL, nguồn và tương tác có cấu trúc thuận tiện hơn cho phép kiểm tra tự động. Điểm tương tác tích lũy của video cũ, bình chọn một cộng đồng và upvote Reddit không đo xác suất viral, tăng trưởng hoặc retention trên Shorts. [Nguồn web và giả thuyết sáng tác](LAST30DAYS_TREND_REPORT.md)
