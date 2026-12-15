# MQ Ôn Thi

App ôn thi chứng chỉ chạy offline (PWA) trên iPhone, iPad, laptop. Kế toán Minh Quân.

## Cài lên máy
- iPhone/iPad: mở link bằng Safari → nút Chia sẻ → "Thêm vào MH chính".
- Laptop: mở bằng Chrome/Edge → biểu tượng cài đặt trên thanh địa chỉ.
- Mở 1 lần khi có mạng để tải nội dung; sau đó dùng offline.

## Cấu trúc
```
index.html, app.css, app.js   khung app (không cần sửa khi thêm chứng chỉ)
essay.js                       tab Luyện đề: Ôn thi tổng hợp (đề ngẫu nhiên, không lặp) + Bài tự luận chấm barem
plan.js                        tab Lịch học: buổi học hôm nay trên trang chủ, nút "Hôm nay bận" dời lịch
sw.js                          lưu offline
data/catalog.json              danh sách kỳ thi → môn → file nội dung, cấu hình đề thi thử
data/<ky-thi>/<mon>.json       gói nội dung từng môn
```

## Thêm chứng chỉ mới (ví dụ Kế toán viên)
1. Tạo thư mục `data/ke-toan-vien/` và các file môn theo mẫu bên dưới.
2. Thêm 1 mục vào `exams` trong `data/catalog.json`.
3. Đẩy lên GitHub. App tự tải nội dung mới khi có mạng; chọn kỳ thi trong Cài đặt.

Mẫu file môn:
```json
{
  "id": "thue", "name": "Tên môn",
  "topics": [{"id": "gtgt", "name": "Thuế GTGT"}],
  "notes":     [{"id": "n1", "topic": "gtgt", "title": "...", "body": "...", "ref": "Điều ..."}],
  "cards":     [{"id": "c1", "topic": "gtgt", "front": "Câu hỏi", "back": "Đáp án", "ref": "..."}],
  "questions": [{"id": "q1", "topic": "gtgt", "q": "...", "options": ["A","B","C","D"], "answer": 1, "explain": "...", "ref": "...", "review": true}],
  "exercises": [{"id": "x1", "topic": "gtgt", "title": "...", "prompt": "...", "steps": [{"label": "Thuế phải nộp", "answer": 80000000, "unit": "đồng"}], "solution": "...", "ref": "..."}]
}
```
- `answer` là vị trí đáp án đúng, đếm từ 0 (A = 0, B = 1…).
- `review: true` hiện nhãn "Cần duyệt lại".
- Không đổi `id` của câu đã có, vì tiến độ học gắn theo `id`.

Cấu hình đề thi thử trong `catalog.json`: `minutes`, `pass`, `mcq.count`, `mcq.points`, `exercises.count`, `exercises.points`, `weights` (tỷ trọng câu theo chuyên đề).

## Dữ liệu cá nhân
Tiến độ lưu trong trình duyệt của từng máy (localStorage), không gửi đi đâu. Dùng Cài đặt → Xuất/Nhập sao lưu để chuyển giữa các máy.

## Sinh lại nội dung
Gói Đại lý thuế được sinh từ `tools/gen_dai_ly_thue.py` (kèm `tools/ketoan_bosung.py`):
`python3 tools/gen_dai_ly_thue.py data`. Thêm câu mới vào cuối mỗi phần để giữ nguyên `id` câu cũ.
Mỗi lần cập nhật nội dung, tăng tên bộ nhớ đệm `CACHE` trong `sw.js` và đẩy lên cả nhánh `main` lẫn `gh-pages`.

## Bài tự luận, ôn thi tổng hợp, lịch học
- Bài tự luận: file `data/<ky-thi>/tu-luan-<mon>.json`, khai trong `catalog.json` ở trường `essays` của môn. Mỗi bài: `id, title, points, minutes, unit, prompt, lines[{label, answer, pts, explain, tol?}], solution, ref, review?`. Tổng `pts` các dòng bằng `points`.
- Ôn thi tổng hợp dùng chung ngân hàng trắc nghiệm, bài tự luận và bài tính toán ngắn; `exam.essayPoints` là số điểm tự luận theo thang đề (mặc định 7). Câu đã gặp được ghi lại trên máy, chỉ lặp khi đã dùng hết.
- Lịch học: file khai ở trường `plan` của kỳ thi: `start, weekend, holidays, slots, sessions[{phase, do[4 ca]}]`. Ngày học tự tính, bỏ chủ nhật, ngày lễ và ngày bận anh đánh dấu trong app.
- Câu đã thuộc (đúng từ 3 lần, lần gần nhất đúng, tỷ lệ đúng từ 75%) được bỏ khỏi đề tổng hợp, lượt ôn bổ sung và trắc nghiệm chuyên đề; nếu số câu còn lại không đủ thì app lấy lại cả câu đã thuộc.
