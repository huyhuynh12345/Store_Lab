# Hướng dẫn upload project lên PythonAnywhere

Project đã được sửa sẵn cho domain:

```text
https://huyhuynh.pythonanywhere.com/
```

Các phần đã cập nhật:

- `ALLOWED_HOSTS` đã thêm `huyhuynh.pythonanywhere.com`
- `CSRF_TRUSTED_ORIGINS` đã thêm `https://huyhuynh.pythonanywhere.com`
- `STATIC_URL`, `STATIC_ROOT`, `MEDIA_URL`, `MEDIA_ROOT` đã chỉnh cho deploy
- Thêm file mẫu `pythonanywhere_wsgi.py`
- Giữ nguyên trang lab: `/lab-thuc-hanh/`

## 1. Upload file ZIP lên PythonAnywhere

Upload file `store_lab_pythonanywhere.zip` vào thư mục `/home/huyhuynh/` trên PythonAnywhere.

Vào tab **Files** hoặc **Bash console**, giải nén:

```bash
cd /home/huyhuynh
unzip store_lab_pythonanywhere.zip
```

Sau khi giải nén, đường dẫn project chính là:

```text
/home/huyhuynh/store_lab_pythonanywhere/store/django/first_project
```

## 2. Tạo virtualenv và cài thư viện

Mở **Bash console** trên PythonAnywhere:

```bash
cd /home/huyhuynh/store_lab_pythonanywhere/store/django/first_project
python3.10 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Nếu PythonAnywhere của bạn dùng Python khác, ví dụ `python3.11`, thay `python3.10` bằng phiên bản đó.

## 3. Chạy migrate và collectstatic

```bash
cd /home/huyhuynh/store_lab_pythonanywhere/store/django/first_project
source venv/bin/activate
python manage.py migrate
python manage.py collectstatic --noinput
```

## 4. Cấu hình Web app trên PythonAnywhere

Vào tab **Web**:

### Source code

```text
/home/huyhuynh/store_lab_pythonanywhere/store/django/first_project
```

### Working directory

```text
/home/huyhuynh/store_lab_pythonanywhere/store/django/first_project
```

### Virtualenv

```text
/home/huyhuynh/store_lab_pythonanywhere/store/django/first_project/venv
```

## 5. Sửa file WSGI trên PythonAnywhere

Trong tab **Web**, mở file WSGI rồi thay toàn bộ nội dung bằng:

```python
import os
import sys

PROJECT_PATH = '/home/huyhuynh/store_lab_pythonanywhere/store/django/first_project'

if PROJECT_PATH not in sys.path:
    sys.path.insert(0, PROJECT_PATH)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'first_project.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

## 6. Static files

Trong tab **Web** > **Static files**, thêm mapping:

```text
URL:       /static/
Directory: /home/huyhuynh/store_lab_pythonanywhere/store/django/first_project/staticfiles
```

Nếu có ảnh upload từ đơn hàng, thêm mapping:

```text
URL:       /media/
Directory: /home/huyhuynh/store_lab_pythonanywhere/store/django/first_project/media
```

## 7. Reload web app

Bấm nút **Reload** trong tab **Web**.

Mở:

```text
https://huyhuynh.pythonanywhere.com/
```

Trang lab:

```text
https://huyhuynh.pythonanywhere.com/lab-thuc-hanh/
```

## Nếu bị lỗi 500

Vào tab **Web** > **Error log** để xem lỗi. Lỗi hay gặp nhất là sai đường dẫn WSGI hoặc chưa cài `requirements.txt`, đúng là PythonAnywhere không tự đoán ý người dùng, thật bất tiện nhưng cũng công bằng.
