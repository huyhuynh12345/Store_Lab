# Store đã tích hợp Lab 01-08

Project này đã được tích hợp trang **Bài tập thực hành** từ file `DH52300896` vào project store.

## Cách chạy

```bash
cd store/django/first_project
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
python manage.py runserver
```

Mở trình duyệt:

```txt
http://127.0.0.1:8000/lab-thuc-hanh/
```

Hoặc bấm menu **Bài tập thực hành** trên navbar của `base.html`.

## Những phần đã tích hợp

- Thêm route:
  - `/lab-thuc-hanh/`
  - `/lab-thuc-hanh/<slug>/`
- Thêm view trong `first_app/views.py`
- Thêm danh mục lab trong `first_app/lab_catalog.py`
- Thêm giao diện:
  - `first_project/templates/lab_thuc_hanh.html`
  - `first_project/templates/lab_detail.html`
- Thêm CSS/JS:
  - `first_project/static/css/lab-thuc-hanh.css`
  - `first_project/static/js/lab-thuc-hanh.js`
- Copy Lab01 đến Lab08 vào:
  - `first_project/static/labs/`

## Lưu ý

- Trang chi tiết dùng `iframe` để CSS/JS của từng lab không phá giao diện store.
- File RAR gốc có một số file nén không giải trực tiếp được trong môi trường này, nên `db.sqlite3` đã được tạo lại sạch với vài dữ liệu mẫu để project chạy được. Nếu bạn có database gốc trên máy thì có thể thay lại `store/django/first_project/db.sqlite3`.
- Một số file thư viện bị nén trong RAR như `vendor.css`, `normalize.css`, vài `bootstrap.min.css` trong lab đã được thay bằng bản tối thiểu/tương đương để tránh lỗi thiếu file.
