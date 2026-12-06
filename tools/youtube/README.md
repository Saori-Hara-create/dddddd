# CLI quản lý một kênh

Từ gốc repo, dùng Python 3.11+ (đã kiểm 3.14). Các lệnh mock và dry-run không cần gói Google. Sau khi duyệt tích hợp, tạo venv bên ngoài repo; chạy Python của venv với `-m pip install -r tools/youtube/requirements.txt`. Dùng cùng executable thay cho `py` ở các ví dụ. Có thể đọc [hướng dẫn OAuth](../../research/youtube/AUTHENTICATION_GUIDE.md) trước khi bật bất kỳ kết nối nào.

**Kho local.** CLI đọc %LOCALAPPDATA%/MMO-YouTube/config.json; khi chưa có sẽ đọc [cấu hình ASSISTED](../../channel/CHANNEL_CONFIG.example.json). Registry giao dịch là registry.sqlite cùng thư mục. Registry JSON trong channel/ chỉ ghi bản phát hành đã được cho phép công khai. Với channel thật, chủ kênh điền channel_id, giữ paused đến khi được phép ghi. Mỗi mode chỉ thay thủ công. Dùng `status`, `pause`, `resume`, `emergency-stop` sau tiền tố `py -m tools.youtube.cli`.

**Manifest.** Tạo JSON ngoài repo. Tính hash bằng Get-FileHash -Algorithm SHA256 rồi dùng chữ thường. Bản mẫu dưới đây buộc hoàn thành từng điều kiện thật trước khi chạy. Dùng title/description tiếng Anh, hashtag có thể đặt cuối description. Category 23 là lựa chọn cho comedy, cần xác nhận phù hợp từng tập. Hai giá trị null yêu cầu người kiểm chọn true/false sau khi đọc chính sách. Bản QA bao gồm đúng master MP4, tỷ lệ 9:16, 15–60 giây, hình, âm và caption. CLI xác thực fingerprint và quyết định biên tập đã ghi; không thay người xem duyệt nội dung.

```json
{
  "episode": "EP003",
  "sha256": "replace-with-approved-master-sha256",
  "title": "Fetch the Castle",
  "description": "One quest. An unusually literal interpretation.",
  "category_id": "23",
  "made_for_kids": null,
  "synthetic": null,
  "checks": {
    "qa": false, "originality": false, "asset_rights": false,
    "community": false, "advertisers": false, "accurate_english_metadata": false
  }
}
```

```powershell
py -m tools.youtube.cli status
py -m tools.youtube.cli prepare-upload --media exports/EP003_gaming_poc.mp4 --manifest C:/Private/ep003.json
py -m tools.youtube.cli upload --private --media exports/EP003_gaming_poc.mp4 --manifest C:/Private/ep003.json
py -m tools.youtube.cli channel-info
py -m tools.youtube.cli processing --video VIDEO_ID
py -m tools.youtube.cli schedule --video VIDEO_ID --at "2030-04-03T19:00:00+00:00"
py -m tools.youtube.cli analytics --days 7
py -m tools.youtube.cli analytics --days 28 --dimension country
py -m tools.youtube.cli analytics --days 7 --dimension elapsedVideoTimeRatio --video VIDEO_ID
py -m tools.youtube.cli analytics --days 3 --dimension insightTrafficSourceType --video VIDEO_ID --end 2026-12-05
py -m unittest -v tools.youtube.test_management
py -m tools.youtube.scan_staged
```

**Dry-run và ghi.** prepare-upload trả metadata và fingerprint. upload/schedule mặc định chỉ in kế hoạch, không đăng nhập. channel-info/processing/analytics là lệnh đọc live sau khi cấp quyền. Khi chủ dự án xác nhận master, Channel ID và mode, ghi fingerprint vào approved_uploads trong config riêng rồi mới thêm --execute vào lệnh upload. Mỗi fingerprint bao trùm nội dung và metadata. Khi duyệt lịch, thêm đối tượng {"video":"VIDEO_ID","at":"2030-04-03T19:00:00+00:00"} vào approved_schedules, đặt daily_publish_limit đã duyệt, thêm --execute vào lệnh schedule. Mốc trên chỉ minh họa định dạng. CLI chuẩn hóa giờ thành UTC chính xác tới giây. Giữ đệm tối thiểu 5 phút tránh public ngay do trễ request.

**Sự cố.** Với 401/403 xem scope, trạng thái kênh, consent, quotas và hạn mức trong Cloud/Studio. 409/412 hoặc schedule_uncertain: kiểm slot thực tế trước khi làm gì tiếp. Upload mất mạng chỉ thử lại tối đa ba lần trong cùng session đang sống, có backoff. Khi kết quả không chắc hoặc tiến trình dừng, sổ khóa episode/hash. Mở Studio, xác minh đúng kênh và master, privacy/processing, ghi video ID nếu có. Chỉ chủ sở hữu cho phục hồi sổ sau đối chiếu có bằng chứng; chưa có auto-resume qua lần khởi động. Không xóa registry để thử lại. Module không sửa video đã public, bình luận, quyền sở hữu hoặc AdSense.
