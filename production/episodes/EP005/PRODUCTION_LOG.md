# Nhật ký EP005 · 07/12/2026
09:01:56 bắt đầu lượt nghiên cứu chung. Tách hướng B, đối chiếu B1, chốt câu “Proof of life, please.” rồi vẽ ba lớp riêng. Dùng SVG cho cận cảnh có nét sắc ở 1080 × 1920, Sharp để vẽ frame, Python/NumPy cho tiếng màn trập, bút và bass; FFmpeg ghép. Một clip dựng cục bộ, chi phí phát sinh 0 VNĐ.

Bản đầu ghi MP4 khoảng 09:08:53–09:12:03. Trong lúc encode, đã xem bản mẫu năm mốc từ nguồn để kiểm cam, vùng vẽ và chi tiết cuối. Duyệt chuỗi từ MP4 đầu sau encode. Bản sau bỏ caption xác nhận lặp, đổi nụ cười sang vẻ thất vọng, cho mắt liếc xuống hóa đơn, điều chỉnh biên độ âm bằng đường cong mềm và raster phông tĩnh một lần để dựng lại. Ghi bản sửa 09:11:46–09:13:07 (~81 giây); đã kiểm tệp xuất trước khi dùng làm master. Các mốc là thời gian tường, xen kẽ EP006.

## Dựng lại tại máy dự án
Dùng môi trường Node đã có Sharp (NODE_PATH trỏ tới node_modules của runtime Codex), Python 3.14 đã có NumPy (PYTHONPATH của prototype nếu cần) và FFMPEG trỏ tới binary trong imageio-ffmpeg. Trong thư mục tập chạy `py -3.14 sound.py`, rồi `node film.cjs`. Mỗi tệp dựng chỉ phụ trách một episode. Các SVG, thứ tự shot và điểm âm đều chỉnh được tại chỗ. Lệnh dựng lại thay MP4 của chính tập tương ứng.
