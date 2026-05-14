"""
Copy nội dung file này vào file WSGI trên PythonAnywhere.
Đường dẫn đang cấu hình cho tài khoản/subdomain: huyhuynh.pythonanywhere.com
"""
import os
import sys

PROJECT_PATH = '/home/huyhuynh/store_lab_pythonanywhere/store/django/first_project'

if PROJECT_PATH not in sys.path:
    sys.path.insert(0, PROJECT_PATH)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'first_project.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
