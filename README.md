# Проект GjangoProject

Здесь собраны несколько учебных приложений:

- **students** — управление студентами (модель Student).
- **library** — управление библиотекой (модели Author, Book).
- **shop** — электронный магазин (модели Category, Product). Выполнено в рамках домашнего задания по ORM.

## Как запустить
1. Установите зависимости: `pip install -r requirements.txt`
2. Примените миграции: `python manage.py migrate`
3. Запустите сервер: `python manage.py runserver`
4. Админка: `http://127.0.0.1:8000/admin/`
