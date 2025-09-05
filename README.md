# Дипломная работа "Сайт для бронирования столиков в ресторане"

# Описание:
Это веб-приложение, разработанное с использованием Django, которое позволяет пользователям просматривать информацию о ресторане, делать бронирования и управлять своим личным кабинетом.

## Технологии

- Django
- PostgreSQL
- Docker
- Bootstrap

  ## Установка

1. Клонируйте репозиторий:

   ```bash
   git clone https://github.com/multik-yw/Graduate_work_try2.git

2. Установите зависимости:
   pip install -r requirements.txt

3. Создайте файл .env в корне проекта и добавьте необходимые переменные окружения:
SECRET_KEY=your_secret_key
POSTGRES_DB=your_database_name
POSTGRES_USER=your_database_user
POSTGRES_PASSWORD=your_database_password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
EMAIL_HOST_USER=your_email@example.com
EMAIL_PASSWORD=your_email_password

## Запуск проекта
1. Примените миграции базы данных:
 python manage.py migrate

2.Запустите сервер разработки:
python manage.py runserver

3. Откройте браузер и перейдите по адресу:
 http://127.0.0.1:8000.

