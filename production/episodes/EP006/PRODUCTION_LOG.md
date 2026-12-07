# Nhật ký EP006 · 07/12/2026
Nghiên cứu nguồn cùng EP005 từ 09:01:56; đối chiếu C1 với hành vi mở lại tủ lạnh. Dựng tranh in màu tiệm ăn với chữ ít, cửa tự tạo wipe, đồng hồ và hai diễn viên ở hai độ sâu. SVG phù hợp vì có thể cho chuyển động mắt, tay và cửa độc lập. Nhạc chỉ đỡ nhịp, không cần thoại/TTS. Python/NumPy, Node/Sharp và FFmpeg đều đã có tại máy; chi phí bổ sung 0 VNĐ.

Bản đầu ghi MP4 khoảng 09:08:53–09:09:04. Bảng khung bộc lộ hai điểm: punch che chữ và thẻ che phần lớn nét mặt khách. Dời thẻ xuống, nâng dụng cụ trước cú đục, thêm cú tiến máy 34% vào lần lĩnh thưởng. Tăng mức âm vì bản đầu đo −25,1 LUFS. Bản sửa ghi khoảng 09:11:21–09:13:31 (~130 giây). Hai render sau có chạy chồng thời gian; khác biệt giữa hai lần không phải benchmark chung của công cụ.

## Dựng lại tại máy dự án
Dùng môi trường Node đã có Sharp (NODE_PATH trỏ tới node_modules của runtime Codex), Python 3.14 đã có NumPy (PYTHONPATH của prototype nếu cần) và FFMPEG trỏ tới binary trong imageio-ffmpeg. Trong thư mục tập chạy `py -3.14 sound.py`, rồi `node film.cjs`. Mỗi tệp dựng chỉ phụ trách một episode. Các SVG, thứ tự shot và điểm âm đều chỉnh được tại chỗ. Lệnh dựng lại thay MP4 của chính tập tương ứng.
