# Kênh YouTube Shorts giải trí quốc tế

Khi tích hợp publisher, kiểm Channel ID bằng chính grant upload trước khi lưu. Mọi insert phải ghi rõ private và có duyệt fingerprint của chủ kênh. Việc cấp OAuth không thay thế phê duyệt phát hành.

Định vị do chủ dự án chọn: **Short-form entertainment with weird, funny, creepy and unexpected stories.** Làm YouTube Shorts faceless, tiếng Anh, khung dọc 9:16, dài 15–60 giây. Giao tiếp, nghiên cứu và ghi tiến độ bằng tiếng Việt. Mọi lời thoại, chữ trên hình, phụ đề, tiêu đề và mô tả cho khán giả đều bằng tiếng Anh.

## Phạm vi sáng tạo

Sáu hướng ứng viên độc lập là Absurd Comedy, Internet Humor & Meme, Horror Comedy, Gaming Comedy, Relatable Comedy và Micro Horror. Chưa chọn niche chính thức. Kit, Hem và hoạt hình 2D chỉ là lựa chọn của hai prototype. Chọn cách kể phù hợp với từng ý tưởng.

Skill dự án joke-engineering nằm ở .agents/skills/joke-engineering, dùng khi cần chẩn đoán một gag. So sánh biên tập không phải số liệu khán giả. Xem [thử nghiệm đã lưu](research/skills/JOKE_ENGINEERING_TEST.md) trước khi lặp lại đánh giá.

Các chất liệu có thể thử riêng gồm horror comedy, absurd humor, dark humor phù hợp quảng cáo, internet humor và văn hóa meme, gaming humor, relatable humor, What If comedy, unexpected plot twists và micro horror stories. Chủ dự án sẽ chọn ba prototype sau vòng [so sánh hướng nội dung](research/content_directions/TOP_3_RECOMMENDATIONS.md). Sự nhất quán đến từ nhân vật, cách nhìn thế giới, hình ảnh và nhịp kể. Horror chỉ là một sắc thái. Nghiên cứu video dài trước đây là tư liệu lịch sử. Năm format và các tên nhân vật đang là đề xuất thử nghiệm.

## Quyết định công cụ đã duyệt ở Phase 3

Tạm hoãn Last30days, dùng web research mặc định và tiếp tục dùng joke-engineering để sửa gag khi cần. Giữ Remotion POC và Python làm pipeline hiện hành. Remotion vẫn là ứng viên; so sánh bằng tổng giờ làm, công chỉnh sửa, chất lượng và khả năng bảo trì. Vòng chọn hướng này kết thúc tìm kiếm skill/công cụ tổng quát.

## Phase 4 · Quy trình mặc định cho video mới

Kích hoạt [trend-humor-research](.agents/skills/trend-humor-research/SKILL.md) **trước khi sáng tạo ý tưởng hoặc chọn kịch bản** mỗi khi được giao tìm ý tưởng video, viết kịch bản hài mới, tạo tập/Short tiếp theo hay sản xuất prototype mới (cả yêu cầu tiếng Việt và tiếng Anh). Kiểm tra web hiện tại dù đã có Joke Database; dùng dữ liệu dưới 24 giờ sau một lần tra mới. Chỉ sửa code, caption, animation hay render lại tập hiện có thì bỏ bước nghiên cứu.

Từ brief đến đầu ra đã được giao: tra nguồn công khai → lọc và phân tích cơ chế → ít nhất năm ứng viên → sửa gag khi phù hợp → chọn concept → soát nguyên bản và quyền → script → storyboard → asset → dựng → render → QA → cập nhật DB theo hướng dẫn skill. Khi được giao sản xuất, tự đi tiếp trong phạm vi đó. Khi tín hiệu yếu, ghi giới hạn và dùng cơ chế evergreen hoặc concept gốc. Không cần duyệt từng bước nhỏ. Chủ dự án quyết định niche, ngân sách và xuất bản.

## Tư liệu humor

Khi chủ dự án gửi URL hoặc file video để tham khảo nội dung, dùng trend-humor-research theo nhánh reference. Xem video và ghi bằng chứng theo mốc thời gian, tra nội dung và creator có cùng cơ chế, cập nhật [Reference Library](research/references/REFERENCE_LIBRARY.json) và [hồ sơ phong cách](research/references/HUMOR_STYLE_PROFILE.md), phát triển pitch biến tấu. Nếu chưa xác định được nội dung qua nguồn công khai, yêu cầu MP4. Khi làm tập sau, đối chiếu các reference đã xác minh với brief và lưu ID của những nguồn thực sự dùng. Một reference không quyết định niche.

[Bản ghi R](research/humor/JOKE_DATABASE.json) chỉ dùng nghiên cứu. Nhánh N là pitch gốc liên kết vị trí A–F, cần chủ dự án duyệt trước sản xuất. Khi đã sản xuất chính thức, dùng [quy trình cập nhật hằng tuần](research/humor/SOURCES.md); tách ngày đăng, kỳ đo và repost khỏi trend mới.

## Quản lý kênh sau QA

Phase 4.1 đã tạo kênh **Mildly Ominous** với handle **@MildlyOminous**, Channel ID `UC8AM-vFcgi7SMIQ_15Q2eMg`. Trước EP004, đối chiếu trạng thái thật trong channel/CHANNEL_SETUP_REPORT.md. Giữ ASSISTED và paused; xác thực OAuth cần phê duyệt riêng.

Dùng youtube-channel-manager cho nhận diện, cấu hình, playlist và lịch nội dung; youtube-publisher cho metadata tiếng Anh, preflight, Private và lịch phát; youtube-analytics cho báo cáo và phản hồi. [Quyền vận hành](channel/PUBLISHING_RULES.md) và [module local](tools/youtube/README.md) áp dụng cho một Channel ID. Mặc định ASSISTED. Chủ dự án duyệt niche/tên/brand trước tạo kênh, duyệt xác thực và từng phạm vi ghi; chỉ chuyển SEMI_AUTONOMOUS hoặc AUTONOMOUS khi có ủy quyền. Google, xác minh tài khoản, quyền sở hữu và AdSense do chủ dự án kiểm soát.

Sau public theo dõi ở 24h, 72h, 7d và 28d theo [chiến lược phản hồi](channel/CONTENT_STRATEGY.md). Đối chiếu cohort trước khi sửa chiến lược; lưu credential, sổ private và Analytics riêng ngoài Git. Trước commit chạy scanner trên Git index.

## Nguồn lực

- Ngân sách bổ sung tuyệt đối 0 VNĐ. Dùng AI và công cụ miễn phí, ưu tiên chạy tại máy. Thiết kế quy trình có thể hoạt động cả khi không dùng ChatGPT Plus đang có. Không mua gói, credit, tài sản hoặc thuê dịch vụ AI trả phí.
- Windows 11, i5-11400H, RTX 3050, RAM 16 GB. Chủ dự án biết C#, Java, Python, JavaScript, React và SQL. Chỉ cân nhắc tự động hóa khi đã đo được bước lặp trong các tập thử.
- Sáng tác truyện, thoại, nhân vật, hình, hiệu ứng và giao diện gốc. Không reupload meme, footage, âm thanh viral hay video của người khác. Với tài sản bên ngoài được phép dùng, ghi đúng nguồn, giấy phép thương mại và yêu cầu ghi công. Dark humor nhắm vào tình huống hư cấu. Tránh hình gây sốc, tấn công nhóm người và lợi dụng bi kịch có thật.
- Tạm hoãn Facebook Reels và phát triển game. Chủ dự án quyết định format và việc đưa kênh vào sản xuất.

## Tiếp nối giữa các phiên

Đầu phiên đọc ROADMAP.md và PROGRESS.md. Bắt đầu với [nghiên cứu Shorts](research/SHORTS_RESEARCH.md) và [format, ý tưởng](research/SHORTS_FORMATS_IDEAS.md). Mỗi Short có ý tưởng, kịch bản, nguồn tài sản, bản dựng, giờ làm và kết quả thử riêng. Ghi nguồn và ngày cho số liệu đối thủ, phân biệt quan sát với giả thuyết. Đối chiếu chính sách YouTube hiện hành khi xuất bản. Cuối phiên cập nhật tiến độ, sửa lộ trình khi cần và cập nhật tệp này khi định hướng lâu dài thay đổi.
