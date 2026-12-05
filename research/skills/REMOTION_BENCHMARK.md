# Benchmark · cùng cảnh EP001 trên máy dự án

**Một lần xuất trọn cảnh:** Python 12,47 s, Remotion 54,74 s. Cả hai phát đúng đoạn 8–20 của WAV gốc ở cùng 288 frame. Tỷ số khoảng 4,4 lần trên cảnh này bao gồm khởi động cả quy trình. Chưa có chuỗi phép đo đủ để suy rộng sang tập khác.

| Phép đo | Python + Pillow + FFmpeg | Remotion |
|---|---:|---:|
| Chuẩn bị môi trường | Dùng lại dependency prototype; thời gian cài lần đầu chưa ghi | npm báo 54 s, 242 package, chưa tính viết config |
| Lập trình cảnh | Chưa bấm giờ riêng | Chưa bấm giờ riêng; lần đầu cần bổ sung tsconfig.json trước khi render được |
| Preview frame 220 từ lệnh mới | 0,54 s lần đầu, 0,32 s lần sau | 52,48 s với entry benchmark mới; khởi động Studio đến HTTP HTML sẵn sàng 5,08 s |
| Sửa biên độ đường bay 300 → 220 px rồi xuất frame 72 | 0,35 s | 7,03 s |
| Sửa dấu cuối caption rồi xuất frame 220 | 0,36 s | 5,25 s |
| Render MP4 toàn cảnh | 12,47 s | 54,74 s |
| RAM working set cộng tiến trình | Cao nhất lấy mẫu 872,8 MiB, gồm Python và FFmpeg | Một mẫu khi đang dựng đạt 1.891,9 MiB cho cây tiến trình Node/Chrome/encoder. Chưa đo đỉnh |
| Dependency trên đĩa | 176.350.154 byte cho Pillow, NumPy, imageio-ffmpeg và metadata đi kèm | 224.499.551 byte trong node_modules, loại cache build |
| MP4 | 916.595 byte | 1.242.747 byte |

**Phương pháp.** Cùng máy Windows, cùng pose PNG, điện thoại, nền, WAV, thoại, vị trí, thời điểm reveal, easing, zoom, resolution 1080 × 1920, 24 fps. Lệnh Python tạo cảnh so sánh riêng để giữ nguyên bản EP001 đã xuất. Đo thời gian tường; mẫu RAM Windows cộng working set có thể đếm trùng trang chia sẻ. Dung lượng bỏ qua runtime Node/Python, Chrome đã cài và cache npm. Phép sửa chạy trên bản sao, bấm giờ từ thay một hằng số đến khi ghi PNG xong; đây là độ trễ phản hồi trên máy, không đo thời gian suy nghĩ hoặc HMR trong Studio. Đo HTTP Studio chưa bao gồm lần paint đầu trong trình duyệt.

**Kiểm tra MP4.** FFmpeg giải mã hết 288 frame mỗi bản. Cả hai H.264 High, yuv420p, 24 fps, có AAC. Remotion xuất stereo 48 kHz, trung bình −30,9 dB, đỉnh −5,0 dB; Python mono 44,1 kHz, trung bình −27,8 dB, đỉnh −2,0 dB theo volumedetect. Cấu hình encoder/audio khác nhau, do đó chênh lệch dung lượng hoặc thời gian không thể quy hết cho frontend. Các con số âm lượng là mức theo mẫu, chưa đo loudness tích hợp hoặc khả năng nghe ngoài loa điện thoại.

**Quan sát hình và khả năng sửa.** Trên ảnh lấy từ MP4 ở giây 0, 3, 6, 9, điện thoại và caption giữ được tương phản, chữ trả lời xuất hiện sau reaction. Ở preview thu nhỏ, chấm bay nhỏ và tương phản yếu trên nền điện thoại sáng; đây là điểm cần xem trên điện thoại khi duyệt gag. Remotion cho tái sử dụng Bubble và compositing bằng CSS, thuận lợi khi có nhiều bố cục đọc tin nhắn. Python cho phản hồi xuất frame nhanh và dễ tiếp nối asset hiện có. Hai bản chỉ tương đương về cảnh, không đồng nhất từng pixel do rasterizer chữ, nội suy ảnh và cách vẽ góc bo. Chưa đo giờ bảo trì nhiều tập hoặc hiệu quả khán giả.

[Mã và quy trình chạy lại](../../experiments/remotion-poc/README.md) · [Video Remotion](../../exports/REMOTION_POC.mp4)
