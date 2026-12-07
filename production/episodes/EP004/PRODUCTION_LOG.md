# Nhật ký EP004 · 07/12/2026, giờ Việt Nam
| Mốc | Việc đã làm |
|---|---|
| 08:40:17 | Bắt đầu xử lý brief, đọc hồ sơ reference/episode và tra tín hiệu công khai. |
| 08:43:18–08:43:59 | Xuất asset, tổng hợp âm và ghi bản đầu 19 giây. Khoảng 41 giây giữa lần ghi WAV và hoàn tất MP4. |
| 08:46:02–08:46:33 | Xuất lại sau rà khung hình, nới vòng bay quanh EXIT và rút còn 18 giây. Khoảng 31 giây từ ghi WAV tới hoàn tất MP4. |
| 08:46–08:50 | Giải mã bản cuối, rà khung, đo âm, hoàn thiện hồ sơ pitch, quyền, metadata và liên kết hai thư viện. |

Khoảng 10 phút thời gian tường của phiên từ bắt đầu đến bàn giao local, tính cả tra cứu và QA tự động, dựa trên mốc máy. Khoảng này dùng lại nghiên cứu và môi trường từ phiên trước. Thời gian chủ dự án xem, sửa theo phản hồi và nghiên cứu cũ nằm ngoài số đo.

**Quyết định dựng.** Python/Pillow, NumPy và FFmpeg phù hợp vì cần điều khiển cùng lúc nhịp cúi, hướng mắt, đèn và 24 đường bay, sửa được bằng một lần dựng lại. Tranh được vẽ ở 720 × 1280 rồi nội suy Lanczos lên 1080 × 1920. Remotion vẫn phù hợp nếu cần sửa cảnh trực quan hoặc tái dùng component. Benchmark cũ của EP001 chỉ đo một lần render, không đo tổng thời gian sáng tác.

**Âm thanh.** Đã cân nhắc Windows TTS local, thoại đối đáp, lời kể liên tục, phim câm hoàn toàn và nhạc/SFX. TTS đã chạy ở prototype cũ nhưng quyền thương mại của voice cụ thể chưa xác minh. Kể chuyện thành tiếng sẽ báo trước lúc người xem cần nhìn vào đèn. Chọn ba caption ngắn và âm tổng hợp gốc. Phương án này vẫn kể được câu chuyện khi tắt tiếng. Không có giọng người hay sample bên ngoài.

**Dựng lại.** Trong môi trường Python 3.14 đã có Pillow 13, NumPy 2.5.5, imageio-ffmpeg 0.8.2 và font Windows Georgia Bold/Bahnschrift, chạy `py -3.14 production/episodes/EP004/scene.py` ở thư mục gốc. Nếu các gói chỉ có ở thư mục tạm của prototype, đặt PYTHONPATH trỏ tới thư mục đó như lần dựng này. Lệnh tạo lại PNG, WAV và ghi đè MP4 của EP004.

**Nhịp sản xuất.** Chi phí bổ sung 0 VNĐ. Sân khấu, rig cánh, bố trí ghế và âm sắc đều dùng lại được. Một tập không đủ kết luận sản xuất đều hằng ngày; còn thiếu số liệu cho tập dùng bối cảnh mới, công sửa sau khi nghe bằng điện thoại và thời gian duyệt. ASSISTED, paused = true, daily_publish_limit = 0. Bản giao nằm trên máy.
