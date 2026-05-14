#!/usr/bin/env bash
set -e
cd /home/huyhuynh/store_lab_pythonanywhere/store/django/first_project
python3.10 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
