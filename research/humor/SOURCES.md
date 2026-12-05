# Nguồn và cách cập nhật Joke Database

**Chốt vòng nghiên cứu ngày 05/12/2026.** Mốc 7 ngày là 29/11–05/12, 30 ngày là 06/11–05/12, 90 ngày là 07/09–05/12, tính cả ngày đầu và cuối. Các nhóm trong JSON loại trừ nhau để không đếm lại. Phần evergreen được phân loại theo cơ chế, độc lập với ngày đăng. “Lifespan”, mức hợp quảng cáo và khả năng dựng là đánh giá của dự án; chưa có quyết định của YouTube về một bản video cụ thể.

| Nguồn | Đã dùng được | Phần chưa xác minh |
|---|---|---|
| YouTube Shorts | 22 URL từ snapshot metadata Phase 3 thu cùng ngày, gồm thời lượng, ngày publish, views, ID trong tab Shorts. | Tập trung đối thủ đã biết; không có share/retention hoặc lời thoại từng frame. Xem [phương pháp Phase 3](../content_directions/SOURCES.md). |
| Reddit, cộng đồng hài và gaming | Bài và JSON public cho cả 7 thread từ me_irl, memes, dankmemes, dndmemes. Chuyển created_utc thành ngày UTC. Lấy score và số comments từ đối tượng bài đăng. | Điểm có thể dao động hoặc bị cache. Ngày đăng Reddit khác ngày xuất hiện đầu tiên trên Internet. Forum Steam cho kết quả chủ yếu là danh sách achievement, không đủ để bổ sung joke. |
| TikTok và Instagram Reels | Nguồn KYM chỉ rõ ngày, người đăng và khoảng đo cho các ví dụ. Creative Center cung cấp tín hiệu hashtag Mỹ. | TikTok chặn đọc trang video qua công cụ, một số permalink Instagram không mở trực tiếp. Các số thứ cấp không được mô tả là đã đếm lại. [Creative Center](https://ads.tiktok.com/creative/creativeCenter/trends?from=001211) |
| X/Twitter | Có permalink X và mốc qua archive/KYM, bao gồm trường hợp repost. | Không xác minh lại bộ đếm sống bằng tài khoản. [Archive 01/12](https://memestand.com/archive/2026-12-01.html) |
| Know Your Meme | Phả hệ, ngày bài gốc và ví dụ phát triển. Đối chiếu bài bình chọn tháng, tách phiếu khỏi views. | Một số lần chỉ đọc được nội dung lập chỉ mục; ngày cập nhật mục từ không phải ngày phát sinh joke. |
| Google Trends | Đã thử truy vấn US, 06/11–05/12 cho Jupiter Incident 2011. | Trang Explore không trả chuỗi so sánh có thể sử dụng. Không dùng số 0–100, nhãn breakout hoặc suy ra nhu cầu toàn cầu từ báo cáo lại. [Truy vấn đã thử](https://trends.google.com/trends/explore?date=2026-11-06%202026-12-05&geo=US&q=Jupiter%20incident%202011) |
| Cộng đồng hài viết tiếng Anh | Bài ký tên và ngày đăng tại McSweeney’s cho phép phân tích giọng mỉa mai từ văn bản gốc. | Không thấy số tương tác công khai. |
| YouTube Help | Dùng tiêu chí nội dung gốc, lặp khuôn và độ phù hợp quảng cáo khi cân nhắc sản xuất. | Xét theo từng bản thực tế và toàn kênh. [Kiếm tiền](https://support.google.com/youtube/answer/1311392) · [Quảng cáo](https://support.google.com/youtube/answer/6162278) |

## Danh mục theo ID

- R01 · 2026-11-13 · YouTube Shorts · [Repair - Stella's Materialism¹²](https://www.youtube.com/shorts/Y1Mss9fQQPQ)
- R02 · 2026-11-17 · YouTube Shorts · [Wombat poop is cube-shaped. They can leave up to 100 cubes a day around their territory to mark it](https://www.youtube.com/shorts/axCjJzPt2AA)
- R03 · 2026-11-25 · YouTube Shorts · [THE ARCADE MACHINE WON](https://www.youtube.com/shorts/vaLOSdOXeYU)
- R04 · 2026-11-27 · YouTube Shorts · [Black Friday Ninja](https://www.youtube.com/shorts/qpT3AzjugVg)
- R05 · 2015-07-21 · YouTube Shorts · [Masterchef: Minion edition](https://www.youtube.com/shorts/U4zw6bXqAis)
- R06 · 2026-09-04 · YouTube Shorts · [Reverse Scare 👻](https://www.youtube.com/shorts/pI5ANEbIfrk)
- R07 · 2026-09-03 · YouTube Shorts · [Jeff The Killer Kisses Slenderman](https://www.youtube.com/shorts/LSFm5EB7gjk)
- R08 · 2026-09-13 · YouTube Shorts · [getting haunted by very hungry very LOUD ghosts 👻🔊😔](https://www.youtube.com/shorts/7cg7sw8rJOg)
- R09 · 2026-12-03 · YouTube Shorts · [Wiggling while looting](https://www.youtube.com/shorts/9qFAFj4AY6k)
- R10 · 2026-11-07 · YouTube Shorts · [When Your Insane Lore Took 4 Years...](https://www.youtube.com/shorts/bP0-DGVFwYQ)
- R11 · 2026-11-27 · YouTube Shorts · [What Happens When Mario Dies?](https://www.youtube.com/shorts/B5tLlbDcFVo)
- R12 · 2026-11-28 · YouTube Shorts · [I HATE THAT NOISE /](https://www.youtube.com/shorts/YjZGOdo7ozE)
- R13 · 2026-11-23 · YouTube Shorts · [When your friend is a perfectionist in Minecraft](https://www.youtube.com/shorts/g0uN76dG9b4)
- R14 · 2026-11-08 · YouTube Shorts · [The nonchalant friend.](https://www.youtube.com/shorts/rBttX9PrOR4)
- R15 · 2026-11-16 · YouTube Shorts · [Moves you can use with your siblings to make your life at home more efficient. Part 9](https://www.youtube.com/shorts/QGOjy_QgZB8)
- R16 · 2026-11-28 · YouTube Shorts · [When You Tell Your Sibling NOT to Look](https://www.youtube.com/shorts/t8jUHy--h5g)
- R17 · 2026-11-26 · YouTube Shorts · [POV: You’re the Only One Cooking on Thanksgiving](https://www.youtube.com/shorts/x3N9fzxdQfs)
- R18 · 2026-11-22 · YouTube Shorts · [Sleeping Over On The Couch And Their Entire Family Wakes Up.](https://www.youtube.com/shorts/-PKMTauCEZM)
- R19 · 2026-11-29 · YouTube Shorts · [Casual vs. competitive gamers when choosing a controller](https://www.youtube.com/shorts/kLSOSpQElEA)
- R20 · 2026-11-30 · YouTube Shorts · [I Just Cleaned!!!!](https://www.youtube.com/shorts/h6HNrU7P0hA)
- R21 · 2026-12-03 · YouTube Shorts · [SHARING CANDY BE LIKE:](https://www.youtube.com/shorts/n9xpMumQFNg)
- R22 · 2026-11-17 · YouTube Shorts · [Falling Asleep On The Couch As A Kid VS As An Adult.](https://www.youtube.com/shorts/Gs4DDSUPIeQ)
- R23 · 2026-11-30 · Reddit · [Kính xe có thuê bao](https://www.reddit.com/r/me_irl/comments/1y97fgp/me_irl/) · [metadata Reddit](https://www.reddit.com/r/me_irl/comments/1y97fgp/me_irl/.json) · [nguồn đối chiếu](https://memestand.com/archive/2026-12-01.html)
- R24 · 2026-12-01 · Reddit · [Cãi nhau gặp vật thể vô lý](https://www.reddit.com/r/me_irl/comments/1ya3tqc/me_irl/) · [metadata Reddit](https://www.reddit.com/r/me_irl/comments/1ya3tqc/me_irl/.json) · [nguồn đối chiếu](https://memestand.com/archive/2026-12-01.html)
- R25 · 2026-12-01 · Reddit · [Đồ chơi mua bằng tiền người lớn](https://www.reddit.com/r/me_irl/comments/1y9yemf/me_irl/) · [metadata Reddit](https://www.reddit.com/r/me_irl/comments/1y9yemf/me_irl/.json) · [nguồn đối chiếu](https://memestand.com/archive/2026-12-01.html)
- R26 · 2026-12-01 · Reddit · [Điện ảnh và câu trả lời thực dụng](https://www.reddit.com/r/dankmemes/comments/1y9uptn/weird_how_every_movie_and_tv_cop_seem_to_gather/) · [metadata Reddit](https://www.reddit.com/r/dankmemes/comments/1y9uptn/weird_how_every_movie_and_tv_cop_seem_to_gather/.json) · [nguồn đối chiếu](https://memestand.com/archive/2026-12-01.html)
- R27 · 2026-11-30 · Reddit · [Giọt dầu trượt đi](https://www.reddit.com/r/me_irl/comments/1y9gh9v/me_irl/) · [metadata Reddit](https://www.reddit.com/r/me_irl/comments/1y9gh9v/me_irl/.json) · [nguồn đối chiếu](https://memestand.com/archive/2026-12-01.html)
- R28 · 2026-12-01 · Reddit · [Độ khó cảnh sát qua đời game](https://www.reddit.com/r/memes/comments/1y9xujq/gigachad_patrol/) · [metadata Reddit](https://www.reddit.com/r/memes/comments/1y9xujq/gigachad_patrol/.json) · [nguồn đối chiếu](https://memestand.com/archive/2026-12-01.html)
- R29 · 2026-11-13 · TikTok · [Lời tự sự bị ngắt nhịp](https://knowyourmeme.com/memes/huss-huss-huss-in-this-town-everybody-goes-out-partying-except-me)
- R30 · 2026-11-21 · TikTok · [Hồ sơ sự cố không tồn tại](https://knowyourmeme.com/memes/jupiter-incident-2011)
- R31 · 2026-11-20 · TikTok · [Điệu ăn mừng cho việc rất nhỏ](https://knowyourmeme.com/memes/jason-with-two-apples-2apples)
- R32 · 2026-11-22 · X · [Đăng lại điệu nhảy trái cây](https://knowyourmeme.com/memes/jason-with-two-apples-2apples)
- R33 · 2026-09-07 · Instagram Reels · [Gói snack trở thành lời tiên báo](https://knowyourmeme.com/memes/remember-november-2026-is-coming)
- R34 · 2026-11-30 · X · [Nhân vật ít lời lạc vào phông khác](https://x.com/mimyiku/status/2127452153610391635) · [nguồn đối chiếu](https://memestand.com/archive/2026-12-01.html)
- R35 · 2026-11-28 · Reddit · [Ai xứng đáng nhận XP?](https://www.reddit.com/r/dndmemes/comments/1y7xmze/you_have_to_respect_the_audacity/) · [metadata Reddit](https://www.reddit.com/r/dndmemes/comments/1y7xmze/you_have_to_respect_the_audacity/.json)
- R36 · 2026-12-03 · McSweeney’s · [Lá thư ủng hộ chủ đội bóng](https://www.mcsweeneys.net/articles/an-open-letter-to-baseball-team-owners-who-have-my-full-support-to-cancel-next-season)

## Quy trình hằng tuần sau khi bắt đầu sản xuất

1. Dành 30–45 phút vào một ngày cố định. Lấy 3–5 tín hiệu có thật từ ít nhất hai cộng đồng, trong đó có một bài ít tương tác hoặc một ví dụ không phụ thuộc IP. Hết thời gian thì dừng và ghi nguồn bị thiếu.
2. Mở permalink công khai; ghi ID, ngày đăng, ngày quan sát, loại số đo, khoảng thời gian và nguồn thứ cấp nếu có. Không suy ra lượt xem từ số likes. Nếu mất quyền truy cập, giữ snapshot cũ cùng lý do.
3. Tra nguồn sớm nhất tìm được và các biến thể. Gắn cùng family nếu là repost/remix. Với bài đã lưu, thêm quan sát mới có ngày; giữ mốc cũ để xem thay đổi giữa hai lần thu. Đối chiếu lại sau 7 và 30 ngày trước khi gắn nhãn “còn lan”.
4. Dùng joke-engineering mã hóa cơ chế và đánh dấu đâu là diễn giải. Viết một pitch khi đã đóng nguồn; so lại tiền đề, quan hệ, nguyên nhân, cao trào, punchline và cách nhìn. Nếu nghe như chỉ thay tên hoặc vẫn cần âm trend, để trong research_only.
5. Đối chiếu các mã A–F hiện có. Liên kết một pitch vào hàng thích hợp, ghi quyền asset và chi phí cơ hội. Chủ dự án duyệt riêng trước khi chuyển một pitch sang storyboard. Cuối tuần chỉ ghi quyết định và giới hạn trong PROGRESS; không cần cài công cụ hay lập lịch tự động.

ID R dùng cho tư liệu nghiên cứu, N cho sáng tác gốc. Không chép transcript và không cấp phép sản xuất từ bản ghi R.
