# Chạy lại cảnh thử TypingDots

Đoạn kết giây 8–20 của EP001, dựng lại với tài sản gốc dưới assets của dự án. Cảnh dài 12 giây, 288 frame, dọc 1080 × 1920. Chạy PowerShell trong thư mục này. Phiên bản đã thử là Node 24.12.0 và npm 11.6.2. Nếu cần đưa Node đã cài lên PATH của riêng cửa sổ này trên máy dự án:

~~~powershell
$env:Path = 'D:\tools\great purpose\node;' + $env:Path
~~~

Cài dependency cục bộ theo lockfile khi chưa có node_modules:

~~~powershell
npm.cmd ci --ignore-scripts --no-audit --no-fund --registry=https://registry.npmjs.org
~~~

Config dùng Chrome ở Program Files. Có thể trỏ POC_CHROME tới chrome.exe khác đã cài. Config giữ sandbox của Chrome. Các lệnh dưới dùng CLI trong thư mục dự án và đọc PNG, WAV từ ../../assets.

~~~powershell
.\node_modules\.bin\remotion.cmd studio index.jsx --no-open
~~~

Mở địa chỉ localhost Studio in ra, chọn TypingDots, dừng Studio bằng Ctrl+C. Để xuất bản mới cho riêng mình vào thư mục benchmark:

~~~powershell
New-Item -ItemType Directory -Force bench | Out-Null
.\node_modules\.bin\remotion.cmd render index.jsx TypingDots bench/replay.mp4
.\node_modules\.bin\remotion.cmd still index.jsx TypingDots bench/reaction.png --frame=220
~~~

## Bản đối chứng Python

Dùng lại Pillow 13.0.0 và imageio-ffmpeg 0.8.2 của prototype. Nếu chúng nằm trong thư mục tạm của lần dựng đầu trên máy dự án, đặt PYTHONPATH như dưới. Máy khác cần môi trường Python tương đương và font Arial Bold. reference.py đọc cùng tài sản, xuất riêng vào bench.

~~~powershell
$env:PYTHONPATH = Join-Path $env:TEMP 'mmo_prototype_77b147f02e5d43589a6cb29e8921cc64'
py -3.14 reference.py --still 220
py -3.14 reference.py
~~~

Trong index.jsx và reference.py, frame 132 biến Fine thành Fine., 144 đổi biểu cảm, 192 cho hiện câu trả lời, 216 hiện lời cuối. Đường bay, zoom và ngưỡng caption có thể sửa tại đây. MP4 dành cho duyệt riêng ở [exports](../../exports/REMOTION_POC.mp4).
