# Tiến độ dự án

## 07/12/2026 · Phase 4.3

Đã đối chiếu policy, bổ sung kiểm tra trước upload và kiểm thử vòng đời token. Xem [báo cáo publisher](research/youtube/PUBLISHER_READINESS_REPORT.md).

## 06/12/2026 · Phase 4.2

Đã cấp quyền đọc, xác minh đúng kênh bằng Data API và kiểm tra refresh grant. Ngày 07/12 đã kiểm tra thành công ba báo cáo Analytics chỉ đọc và đối chiếu quota thực tế trên Cloud Console. Kết quả thực tế theo [báo cáo kết nối](research/youtube/LIVE_CONNECTION_REPORT.md).

## 06/12/2026 · Phase 4.1

Đã xuất bản và kiểm tra trên trang kênh banner chỉ gồm biểu tượng và tên Mildly Ominous, theo yêu cầu giữ linh hoạt hướng nội dung. Đã tạo Mildly Ominous, xác minh handle và ID trong Studio, liên kết module local. Trạng thái từng thiết lập ở [báo cáo](channel/CHANNEL_SETUP_REPORT.md).

## 06/12/2026 · Khảo sát creator PlayThisAnimation

Đã xác minh handle qua TikTok oEmbed và lưu [phân tích năm bài](research/references/PLAYTHISANIMATION.md) từ metadata và transcript công khai. Có hai cặp bài cùng ngày để so quy mô tiếp cận. Chưa xác định liên hệ với MP4 REF-025.

## 06/12/2026 · REF-025, mèo và salon thu nhỏ

Đã kiểm MP4 local 86,38 giây, lưu phân tích, 10 đối chiếu (5 nguồn mới, 5 nguồn đã có), 5 creator và 10 pitch. Chưa xác minh nguồn đăng hoặc nhạc. [Phân tích](research/references/REFERENCE_ANALYSIS.md) · [Ý tưởng](research/references/ADAPTATION_IDEAS.md).

## 06/12/2026 · Bổ sung nguồn TikTok REF-014

Đã nhận MP4, đối chiếu mã bài và watermark, kiểm khung hình và phụ đề đến hết 66,33 giây. Đã lưu [phân tích diễn biến](research/references/REFERENCE_ANALYSIS.md), 10 nguồn đối chiếu, 5 creator/nhà phát hành và [10 pitch nguyên bản](research/references/ADAPTATION_IDEAS.md). Đã kiểm một phần lời nói bằng nhận dạng cục bộ, chưa xác minh nhạc hoặc foley. MP4 vẫn ở ngoài repo.

## 06/12/2026 · Quản lý một kênh sau QA

Đã bổ sung ba skill, CLI Python theo nguyên tắc dry-run, [hồ sơ kênh](channel/CHANNEL_PROFILE.md), avatar/banner mẫu, lịch đề xuất, tách sổ private và dữ liệu Analytics khỏi Git. Đã [kiểm thử mock](research/youtube/AUTOMATION_TEST_REPORT.md) và kiểm API theo [nguồn Google](research/youtube/YOUTUBE_API_AUDIT.md). Cấu hình mẫu ASSISTED, paused, giới hạn 0 lượt phát/ngày. Chi phí bổ sung 0 VNĐ. Bước cần chủ dự án quyết định là niche/tên/nhận diện; OAuth và một lần thử Private cần phê duyệt riêng. Chưa thực hiện thao tác kênh thật.

## 06/12/2026 · Khám phá từ video chủ dự án cung cấp

Đã xem hình Reel REF-001, đối chiếu bài đơn, ghi mốc diễn biến của clip 13,4 giây. Nhạc và hiệu ứng âm thanh chưa xác minh. Đã lưu [12 bài đối chiếu](research/references/SIMILAR_CONTENT.md), [5 creator](research/references/CREATOR_DISCOVERY.md) và [10 pitch gốc](research/references/ADAPTATION_IDEAS.md). Nhánh tham khảo của trend-humor-research và AGENTS.md đã trỏ đến thư viện nhiều nguồn, có liên kết R02 của Joke Database. Các pitch đang chờ chủ dự án đánh giá.

## 05/12/2026 · Phase 4 — tích hợp nghiên cứu theo video

- Skill repo trend-humor-research qua quick_validate; Codex app-server skills/list forceReload cho scope repo, enabled true. Python mặc định thiếu PyYAML; bộ kiểm dùng PyYAML 6.0.3 trong TEMP. Thử nhiệm vụ Gaming Comedy trong chat này; chưa kiểm hành vi tự chọn trong một chat mới độc lập.
- Đã kiểm 5 nguồn Reddit/YouTube; TikTok trả robots.txt. Đã lưu [shortlist](production/episodes/EP003/TREND_RESEARCH.md), [năm ứng viên](production/episodes/EP003/IDEA_CANDIDATES.md), script và kiểm quyền. “Fetch the Castle” dùng cơ chế evergreen L3, chưa có chuỗi chứng minh trend tăng tốc.
- Đã dựng [EP003](exports/EP003_gaming_poc.mp4) bằng Python/Pillow/FFmpeg. Giải mã đủ 480 frame, H.264 1080 × 1920, 24 fps, 20 s, AAC mono, đỉnh −14,4 dB. Đã kiểm ảnh lấy mẫu; chưa đo phản hồi người xem. DB 1.1 giữ các trường gốc của 36 bản ghi, thêm R37–R39 và hai snapshot cho R09/R19. Chi phí bổ sung 0 VNĐ. Bản dựng ở máy để chủ dự án duyệt.

## 05/12/2026 · Phase 3 — bổ sung nghiên cứu humor

Đã lưu 36 mẫu tham khảo, gồm 22 YouTube Shorts, 7 bài Reddit và 7 quan sát còn lại từ các nền tảng/cộng đồng khác. Phân biệt bài mới, repost, snapshot và phán đoán biên tập. [Nguồn và quy trình tuần](research/humor/SOURCES.md). Đã phát triển [30 pitch gốc](research/humor/ORIGINAL_IDEAS.md) như nhánh thay thế có ID, sửa 30 ý tưởng hiện có và chỉnh sáu kịch bản. Giữ thứ tự đề xuất, ngân sách bổ sung 0 VNĐ. Chờ chủ dự án đánh giá; chưa sản xuất.

## 05/12/2026 · Phase 3 — hoàn thành nghiên cứu chọn hướng

Chủ dự án đã duyệt tạm hoãn Last30days, dùng web research và joke-engineering, giữ Python hiện hành cùng Remotion POC làm ứng viên. Đã bàn giao [đối thủ và cặp Shorts cùng tuổi](research/content_directions/COMPETITOR_ANALYSIS.md), [18 format](research/content_directions/FORMAT_COMPARISON.md), [30 ý tưởng](research/content_directions/VIDEO_IDEAS.md), [sáu kịch bản](research/content_directions/SAMPLE_SCRIPTS.md) và [đề xuất prototype](research/content_directions/TOP_3_RECOMMENDATIONS.md). Xếp hạng mức phù hợp dẫn đầu bởi E, D, A. Chi bổ sung 0 VNĐ. Chưa sản xuất, render, đăng, đổi pipeline hoặc chốt niche. Mốc kế tiếp do chủ dự án chọn ba prototype.

## 05/12/2026 · Phase 2.2 — thử công cụ trên cùng một cảnh

- Đã thử Last30days 4.9.0 với ba chủ đề qua Reddit và YouTube ẩn danh, đối chiếu web research. Reddit lỗi DNS, cả 10 URL YouTube trong JSON cuối đều cũ hơn 30 ngày. [Kết quả](research/skills/LAST30DAYS_TEST.md).
- Đã xuất [POC Remotion 12 giây](exports/REMOTION_POC.mp4), xác minh hình, audio và giải mã 288 frame. Python đối chứng 12,47 s; Remotion 54,74 s. Chi bổ sung 0 VNĐ. [Benchmark](research/skills/REMOTION_BENCHMARK.md).
- Chờ chủ dự án duyệt [quyết định tích hợp](research/skills/TOOL_INTEGRATION_DECISION.md) và chọn hướng nội dung. Pipeline chính vẫn dùng Python.

## 05/12/2026 · Phase 2.0.1 — Skill Expansion and Validation

- Đã kiểm lại commit, Git blob và cài riêng joke-engineering 1.0 vào .agents/skills của D:/mmo. Codex skills/list xác nhận scope repo, enabled true. [Bằng chứng](research/skills/SKILL_SECURITY_REVIEW.md).
- Đã soạn ba phiên bản cho từng kịch bản, đối chiếu tám tiêu chí và ghi giới hạn kiểm thử không mù. [EP001/EP002](research/skills/JOKE_ENGINEERING_TEST.md). Bản sản xuất gốc giữ nguyên.
- Đã sàng lọc thêm tám skill ngoài Remotion, kiểm bảy skill Remotion và năng lực sáng tạo của host. [Báo cáo V2](research/skills/SKILL_DISCOVERY_V2.md). Không tạo thêm custom skill, không kết nối tài khoản, thay pipeline hoặc render. Chi bổ sung 0 VNĐ; sáu niche vẫn mở. Dừng để chủ dự án kiểm tra.

## 05/12/2026 · Phase 2.0 — Skill Discovery and Capability Audit

Đã kiểm kê môi trường, kiểm tra bốn repository bắt buộc cùng tài liệu Codex, thẩm định sáu skill tại commit cố định và so sánh Remotion với pipeline local. [Danh sách trình duyệt và bảy báo cáo](research/skills/RECOMMENDED_SKILLS.md). Đề nghị xem xét cài riêng joke-engineering; còn shorts-export-qa là ý tưởng custom và remotion-captions chỉ dành cho phép thử được duyệt sau này.

Trạng thái: chờ chủ dự án phê duyệt. Chưa chọn niche trong sáu hướng absurd comedy, internet humor/meme, horror comedy, gaming comedy, relatable comedy và micro horror. Kit/Hem và 2D chỉ là phương án của hai prototype. Chi bổ sung 0 VNĐ; chưa cài mới, thực thi script bên ngoài, thay pipeline hoặc render tập mới trong đợt audit.

## 04/12/2026 · Phase 2 — Prototype Production

Đóng giai đoạn nghiên cứu thị trường ban đầu. Đã tạo đủ cấu trúc production, assets và exports. Có [ba phương án hình ảnh](production/style_guide/STYLES.md), [sheet Kit và Hem](production/characters/CHARACTER_SHEET.md) và [kiểm tra công cụ](production/TOOLS.md). Giấy cắt 2D là lựa chọn thử nghiệm, thiết kế nhân vật vẫn chờ chủ dự án duyệt.

- [EP001 — My Typing Dots Escaped](exports/EP001_prototype.mp4), ý tưởng #25, 20 giây. [Storyboard và danh sách tài sản](production/episodes/EP001/STORYBOARD.md).
- [EP002 — Three Knocks From Inside My Photo](exports/EP002_prototype.mp4), ý tưởng #20, 26 giây. [Storyboard và danh sách tài sản](production/episodes/EP002/STORYBOARD.md).
- Hai thư mục tập đều có kịch bản tiếng Anh, prompt tạo ảnh và timeline từng giây. Hình được dựng từ tài sản gốc, giọng Windows local, hiệu ứng âm thanh tự tổng hợp. Đã kiểm khung storyboard và giải mã toàn bộ hai file H.264/AAC, 1080 × 1920, 24 fps, lần lượt 480 và 624 frame. Chi bổ sung 0 VNĐ. Hai bản vẫn ở máy, chưa đăng và chưa xây hệ thống tự động hóa.
- Mốc tiếp theo là duyệt độ rõ của cú kết trên màn hình điện thoại và chọn có giữ thiết kế này hay không. Quyền phát hành thương mại của giọng desktop chưa được xác minh.

## Định hướng hiện hành · 04/12/2026

Chủ dự án đã chọn YouTube Shorts giải trí tiếng Anh, faceless, dọc 9:16, dài 15–60 giây và ngân sách bổ sung tuyệt đối 0 VNĐ. Một thế giới nhân vật xuyên suốt có thể kết hợp hài đời thường, meme tự sáng tác, gaming, What If, hài phi lý, micro horror và cú kết bất ngờ. Các mục dưới đây về bảng điểm năm niche là nhật ký của giai đoạn video dài.

- Đã khảo sát sáu kênh tham chiếu, trong đó hai tài khoản mở trong 18 tháng. [Nghiên cứu Shorts](research/SHORTS_RESEARCH.md) lưu mốc số liệu, cách dựng hook/punchline, phương án hình và giọng miễn phí, hướng kiếm tiền, rủi ro chính sách và phần có thể tự động hóa sau này.
- Đã soạn [5 format và 30 ý tưởng Shorts tiếng Anh](research/SHORTS_FORMATS_IDEAS.md), mỗi ý tưởng có cảnh mở và cú kết. Kit và Hem là nhân vật đề xuất. Chủ dự án chưa chốt nhân vật hoặc tập thử.
- Bước tiếp theo là chọn một storyboard. Gợi ý #25 để thử gag thị giác và #20 để thử horror comedy trong cùng thế giới. Chưa tạo kênh, mua công cụ, sử dụng dịch vụ tính phí hoặc viết mã sản xuất.

## 04/12/2026 · Khởi động nghiên cứu niche

Đã ghi bối cảnh, nguồn lực và lộ trình. Niche chính thức vẫn đang mở. Chưa viết code hoặc sản xuất video.

### Quan sát ban đầu

- Mr. Nightmare giới thiệu một tập gồm ba câu chuyện và mời khán giả gửi trải nghiệm có thật. Đây là ví dụ về cách kênh tìm nguồn truyện. Nếu thử hướng hư cấu tự sáng tác, cần tìm thêm đối thủ cùng thể loại để đánh giá nhu cầu. [Video của Mr. Nightmare](https://www.youtube.com/watch?v=Y7LLfVvJjV0)
- Overly Sarcastic Productions dành từng tập trong cùng một loạt cho các nhân vật thần thoại khác nhau. Có thể khảo sát cách mỗi tập chọn một câu hỏi riêng và lượng kiến thức nền người xem cần. [Hades and Persephone](https://www.youtube.com/watch?v=Ac5ksZTvZN8) · [The Muses](https://www.youtube.com/watch?v=AYd7cRFGLwQ)
- YouTube đánh giá tính nguyên bản và nguy cơ sản xuất hàng loạt ở cấp kênh. Với cả hai hướng, cần xác định đóng góp sáng tạo của từng tập và lưu quyền sử dụng hình, nhạc, bản kể hoặc bản dịch. [Chính sách kiếm tiền](https://support.google.com/youtube/answer/1311392?hl=en)

### Giả thuyết cần kiểm tra

| Hướng | Câu hỏi quyết định |
| --- | --- |
| Horror Storytelling | Truyện hư cấu nguyên bản có giữ được sức căng qua giọng AI và thiết kế âm thanh đơn giản không? |
| What If | Mỗi giả định cần bao nhiêu giờ kiểm chứng và bao nhiêu hình minh họa để giải thích hệ quả? |
| Mythology & Dark Fantasy | Có thể kể từ góc nhìn riêng, chỉ rõ dị bản và phân biệt phần hư cấu với nguồn thần thoại không? |
| AI Animation | Khán giả quay lại vì loại câu chuyện nào? Cần tạo lại bao nhiêu cảnh để giữ nhân vật nhất quán? |
| Gaming & Lore | Có tựa game nào chủ dự án đủ am hiểu để phân tích riêng, tự thu tư liệu và đáp ứng điều kiện sử dụng của nhà phát hành không? |

### Bước tiếp theo

Đề xuất khảo sát Horror Storytelling và Mythology & Dark Fantasy trước vì cả hai cho phép thử chất lượng lời kể với ít cảnh chuyển động. Đây là giả thuyết về khả năng sản xuất. Chưa thu thập mẫu lượt xem tương đương, đo chi phí hay xác minh lợi thế thị trường của hướng nào. Tiếp tục lấy mẫu theo ROADMAP.md và trao đổi với chủ dự án về loại nội dung họ muốn viết lâu dài.

## 04/12/2026 · Hoàn thành khảo sát thị trường năm niche

- Đã khảo sát 33 kênh tiếng Anh, xem 33 thumbnail và kiểm tra 95 video cùng khoảng tuổi 14–59 ngày. Đã ghi subscriber, lượt xem, tần suất, thời lượng, tiêu đề, quy mô kênh và nguồn cho từng trường hợp trong [bảng đối thủ](research/COMPETITORS.md) và [danh mục nguồn](research/SOURCES.md).
- Hai kênh mới đạt ngưỡng tăng nhanh của báo cáo là Lullorin và Domain Films A.I. Dữ liệu công khai chưa cho biết quốc gia người xem, doanh thu hoặc retention.
- Đã lưu [phân tích nhu cầu, chi phí, chính sách và thư viện 100 ý tưởng](research/MARKET_RESEARCH.md) và [bảng điểm](research/NICHE_COMPARISON.md). Danh sách rút gọn gồm Horror Storytelling 85/100, Mythology & Dark Fantasy 80/100, What If 78/100. Gaming & Lore đạt 68 và AI Animation đạt 61.
- Mốc tiếp theo là trao đổi với chủ dự án về ba hướng, số giờ có thể dành mỗi tuần và loại công việc muốn duy trì. Quyết định niche còn mở. Chi phí và thời gian là dự toán. Chưa tạo kênh, mua công cụ hoặc viết mã tự động hóa.

## 07/12/2026 · Phase 5
Đã dựng và rà nội bộ EP004, *My First Standing Ovation*, 18 giây, 1080 × 1920, 24 fps, 0 VNĐ bổ sung. Có 15 pitch, ba hướng thử và một MP4 local. Đã sửa khoảng cách đàn bướm với biển EXIT và rút 1 giây cuối sau lần rà đầu. Chờ chủ dự án xem hình và nghe âm thực tế. [Bản dựng](exports/EP004_final.mp4) · [QA và giới hạn](production/episodes/EP004/QA_REPORT.md)

## 07/12/2026 · Phase 5.1
Đã hoàn thành hai master local: [EP005 · Proof of Life](exports/EP005_final.mp4) và [EP006 · Fridge Regular](exports/EP006_final.mp4). Đã đối chiếu B1/C1 với 5 phương án mới mỗi hướng, sửa hình/âm sau lần rà đầu và liên kết R41/R42 với các tập. Chủ dự án xem [so sánh ba hướng](production/CONTENT_DIRECTION_COMPARISON.md) trước khi chọn bước tiếp. Chi phí bổ sung 0 VNĐ.
