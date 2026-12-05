# Nguồn và ứng viên · 05/12/2026

Kiểm tra cây tệp Git tại các commit cố định, frontmatter, giấy phép và thư mục của sáu ứng viên. Ngày trong bảng là commit mới nhất chạm vào **thư mục skill** tính đến snapshot, truy vấn bằng GitHub commits API với path và sha. SHA trong link là phiên bản toàn repo đã đọc. Số sao không tham gia phân hạng.

| Agent Skill và mã nguồn cố định | Nhà phát triển | Phiên bản / snapshot | Cập nhật UTC | Giấy phép của hướng dẫn |
|---|---|---|---|---|
| [joke-engineering](https://github.com/jwynia/agent-skills/blob/e02ec7e226a6e4f8419fd3b88a1d8e472d421b32/skills/creative/humor/joke-engineering/SKILL.md) | jwynia | 1.0 · `e02ec7e226a6` | 2026-02-15 | MIT theo frontmatter của chính skill; chưa thấy tệp LICENSE chung |
| [youtube-competitor-analyzer](https://github.com/nikhilbhansali/youtube-data-skills/blob/efd8a46da51bf7929b81569db414b91356457e2d/skills/youtube-competitor-analyzer/SKILL.md) | Nikhil Bhansali | chưa thấy semver · `efd8a46da51b` | 2026-08-17 | MIT, LICENSE ở gốc |
| [remotion-captions](https://github.com/remotion-dev/codex-plugin/blob/7580c66d544f61b5b8b6710b40ff416564749d6a/skills/remotion-captions/SKILL.md) | Remotion | 4.0.548 · `7580c66d544f` | 2026-11-30 | MIT ở gốc codex-plugin |
| [remotion-multimedia](https://github.com/remotion-dev/codex-plugin/blob/7580c66d544f61b5b8b6710b40ff416564749d6a/skills/remotion-multimedia/SKILL.md) | Remotion | 4.0.548 · `7580c66d544f` | 2026-11-30 | MIT ở gốc codex-plugin |
| [design-kpis](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/data-analytics/skills/design-kpis/SKILL.md) | Data Analytics Maintainers / OpenAI catalog | plugin 0.2.8 · `981b02c0c440` | 2026-08-27 | Proprietary theo manifest plugin |
| [speech](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/speech/SKILL.md) | OpenAI | chưa thấy semver · `49f948faa925` | 2026-02-02 | Apache-2.0 trong thư mục skill |

### Bốn nguồn bắt buộc và tài liệu chính thức

- [openai/skills](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431) chứa catalog skills hệ thống và curated. Có speech, transcribe, imagegen. Không suy từ tên tác vụ ra một skill chính thức cho YouTube.
- [openai/plugins](https://github.com/openai/plugins/tree/981b02c0c44058b595f3b4180002c3ae3c806d40) đóng gói plugin có thể chứa nhiều skill, connector, app. Có creative-production, adobe và data-analytics. Giấy phép cần kiểm từng plugin. Một mục trong GitHub không chứng minh plugin đã kết nối tài khoản.
- [remotion-dev/skills](https://github.com/remotion-dev/skills/tree/10b5cd071dbddba63e0cf14f651a0dea529eae53) có 14 entrypoint gồm best-practices, captions, create, docs, elements, interactivity, license, maps, markup, multimedia, render, saas, studio và upgrade (đều có tiền tố remotion-). package.json ghi 4.0.548; cây gốc ở snapshot này chưa thấy LICENSE. Các tệp REFERENCE.md nằm trong skill tổng hợp là tài liệu con, không đếm thành skill mới.
- [remotion-dev/codex-plugin](https://github.com/remotion-dev/codex-plugin/tree/7580c66d544f61b5b8b6710b40ff416564749d6a) cung cấp cùng họ 14 entrypoint, manifest 4.0.548 trỏ tới ./skills/, license MIT. Chọn bản này làm nguồn đánh giá hai skill riêng vì phạm vi license rõ. Cài cả plugin lẫn từng bản trùng sẽ làm tăng số entrypoint mà không bổ sung chức năng.
- [Tài liệu Agent Skills của Codex](https://developers.openai.com/codex/skills/). Skill có SKILL.md chứa tên, mô tả và chỉ dẫn, có thể kèm script. Plugin là gói phân phối. MCP server cung cấp thao tác/dữ liệu qua giao thức. FFmpeg là phần mềm, Pillow/NumPy là thư viện, React/Remotion là runtime dựng hình. Một prompt trong thư mục episode là tài liệu sáng tác. Các loại này cần tiêu chí kiểm tra khác nhau.

### Phạm vi tìm kiếm theo nhu cầu dự án

| Nhóm yêu cầu | Nguồn/ứng viên và quyết định |
|---|---|
| YouTube market research, competitor analysis, trend research | Đã tìm skill dùng Data API và kiểm tra youtube-competitor-analyzer. [Một hướng khác dùng script chung cho outlier](https://github.com/makesynt/tube-skills/tree/main/youtube-competitor-outlier-pulse) cần audit riêng cả thư mục shared. Trước khi nghiên cứu trở lại, dùng mẫu URL, ngày quan sát, tuổi bài và median hiện có. |
| Comedy writing, joke/punchline, short-form storytelling, hook optimization | joke-engineering xử lý gag bị đoán trước và phần giải thích thừa. [sw-sitcom-comedy](https://github.com/jtydhr88/screenwriting-skills/tree/main/plugins/screenwriting/skills/sw-sitcom-comedy) thiên sitcom dài. Không dùng thành công thức bắt buộc cho micro horror. |
| Storyboarding, character design, image generation | Sheet, prompt và storyboard trong production đã làm được việc. imagegen tích hợp là tùy chọn nếu quota hiện có phù hợp; quyền sinh ảnh không chứng minh quyền dùng mọi đầu vào. [Một hướng screenwriter](https://github.com/ChrisChen667788/wind-comic/tree/main/skills/screenwriter) gắn nhiều quy ước riêng, chưa thẩm định để cài. |
| 2D animation, Remotion, FFmpeg, video editing, motion graphics | Tài liệu Remotion markup/best-practices, render và multimedia giúp khi dùng React. FFmpeg đã có binary. Hướng khác là [Microsoft demo-video](https://github.com/microsoft/hve-core/tree/main/.github/skills/experimental/demo-video), thiên về demo công cụ, cần audit đường TTS trước khi xét. |
| Typography, captions, audio engineering, sound design, local TTS | remotion-captions cho timing/SRT; FFmpeg và NumPy đã đủ cho mức âm, đồng bộ và hiệu ứng ngắn. speech dùng cloud. [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) là model và [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) là runtime local; cần kiểm quyền của gói giọng cụ thể. |
| Copyright/licensing, YouTube SEO, YouTube Analytics | Sổ quyền cho từng asset và [quy định YouTube](https://support.google.com/youtube/answer/1311392) là nền tảng. design-kpis giúp định nghĩa chỉ số sau khi có dữ liệu. Search plugin có vidIQ/Metricool; có khả năng ghi hoặc xuất bản nên chưa cần kết nối. SEO tiêu đề chỉ thử khi đã chọn video và có dữ liệu phân phối. |
| Workflow automation, video QA | Chưa xác minh được skill 0 đồng nào vừa đọc codec/âm vừa đánh giá nhịp hài, không gửi media và phù hợp các kiểu video của dự án. Tách kiểm tra kỹ thuật bằng binary local khỏi nhận xét sáng tạo. Chỉ đề xuất một custom skill trong [kế hoạch](CUSTOM_SKILL_PLAN.md). |

Các đường dẫn ngoài bảng sáu ứng viên là đầu mối đã tìm, chưa được duyệt cài. Mẫu này không phải danh sách toàn bộ GitHub.
