@echo off
cd /d %~dp0server
python manage.py makemigrations api
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
