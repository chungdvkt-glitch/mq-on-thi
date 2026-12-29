# MQ Ôn Thi

App ôn thi chứng chỉ chạy offline (PWA) trên iPhone, iPad, laptop. Kế toán Minh Quân.

## Cài lên máy
- iPhone/iPad: mở link bằng Safari → nút Chia sẻ → "Thêm vào MH chính".
- Laptop: mở bằng Chrome/Edge → biểu tượng cài đặt trên thanh địa chỉ.
- Mở 1 lần khi có mạng để tải nội dung; sau đó dùng offline.

## Cấu trúc
```
index.html, app.css, app.js   khung app (không cần sửa khi thêm chứng chỉ)
essay.js                       bài tập tự luận viết lời giải + thi thử theo chuyên đề và tổng hợp (không trùng đề liền trước)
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

Cấu hình đề thi thử trong `catalog.json`: `minutes`, `pass`, `mcq.count`, `mcq.points`, `exercises.count`, `exercises.points`, `weights` (tỷ trọng câu theo chuyên đề). `slots` (nếu có): cấu trúc tự luận cố định của đề tổng hợp, mỗi ô `{topic, name, points}` lấy 1 bài tính toán của chuyên đề đó; tổng `points` phải bằng 100 trừ điểm trắc nghiệm. Không khai `slots` thì đề lấy bài tự luận ngẫu nhiên theo `essayPoints`.

## Dữ liệu cá nhân
Tiến độ lưu trong trình duyệt của từng máy (localStorage), không gửi đi đâu. Dùng Cài đặt → Xuất/Nhập sao lưu để chuyển giữa các máy.

## Sinh lại nội dung
Gói Đại lý thuế được sinh từ `tools/gen_dai_ly_thue.py` (kèm `tools/ketoan_bosung.py`):
`python3 tools/gen_dai_ly_thue.py data`. Thêm câu mới vào cuối mỗi phần để giữ nguyên `id` câu cũ.
Mỗi lần cập nhật nội dung, tăng tên bộ nhớ đệm `CACHE` trong `sw.js` và đẩy lên cả nhánh `main` lẫn `gh-pages`.

## Tóm tắt, bài tự luận, thi thử, lịch học (từ bản 13)
- Tóm tắt: file khai ở trường `summary` của môn, `{topics: {<chuyên đề>: {intro, ref, sections: [{h, items}]}}}`. Trong `items`: `**từ khóa**`, `==mức tiền, tỷ lệ, thời hạn==`. Ghi chú (`notes`) hiện ở mục "Tra cứu chi tiết".
- Bài tự luận: file khai ở trường `essays`. Mỗi bài: `id, topic, title, points, minutes, unit, prompt, asks[], rubric[{a, t, pts, key}], solution, ref`. `a` là thứ tự câu hỏi; `key` là số hoặc cụm từ để app gợi ý tích barem. Bài cũ dùng `lines[{label, answer, pts, explain}]` vẫn chạy.
- Thi thử theo chuyên đề: cấu hình `exam.topic` (`counts, minutes, mcqPoints, exercises, essays`). Muốn đề sau không trùng đề trước, mỗi chuyên đề phải có ít nhất 2 lần số câu của đề. Lịch sử đề: `S.examHist`.
- Sửa nội dung bản 13: sửa file trong `tools/ban13/` rồi chạy `python3 tools/ban13/build.py`. Không đổi thứ tự câu đã có vì `id` đánh theo thứ tự; câu mới thêm vào cuối chuyên đề. Không chạy lại `gen_dai_ly_thue.py`.
- Đã bỏ chức năng Thẻ ghi nhớ và Chép lại để nhớ; mảng `cards` trong dữ liệu không còn hiển thị.
- Lịch học (từ bản 14): file khai ở trường `plan`: `ranges` (khoảng ngày mặc định từng môn), `tracks` (`core`, `filler`, `tail`). App tự rải lộ trình vào số ngày học; người dùng đổi khoảng ngày ngay trong tab Lịch học. Sinh lại bằng `python3 tools/ban14/lich.py`.
- Trắc nghiệm bản 14: `tools/ban14/cau1.txt`, `cau2.txt` (câu soạn), `tinh.py` (câu tính toán), chạy `python3 tools/ban14/build.py`. Câu mới thêm vào cuối. Không chạy lại `tools/ban13/build.py` sau bản 14.
- Tự luận TNDN bản 15: `tools/ban15/build.py`; các chủ đề thuế còn lại bản 16: `tools/ban16/build.py`; dạng đề thi các năm và bài bẫy bản 17 (kèm trắc nghiệm `bo-sung-thue-7.json`): `tools/ban17/build.py`. Sửa khung app thì PHẢI tăng số `CACHE` trong `sw.js`.
- Câu đã thuộc (đúng từ 3 lần, lần gần nhất đúng, tỷ lệ đúng từ 75%) được bỏ khỏi trắc nghiệm chuyên đề và ra sau trong đề thi thử.
