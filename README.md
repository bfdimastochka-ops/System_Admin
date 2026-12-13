# Система керування шкільним розкладом

Django ORM проєкт для управління предметами, вчителями, класами, учнями та розкладом занять.

## Структура моделей (`schedule/models.py`)

- **`Subject` (Предмет)** — назва предмета (`unique=True`) та опис.
- **`Teacher` (Вчитель)** — ім'я, прізвище та зв'язок `ForeignKey` із моделлю `Subject` (`related_name="teachers"`).
- **`Class` (Клас)** — назва класу (`unique=True`) та рік навчання (`year`).
- **`Student` (Учень)** — ім'я, прізвище та зв'язок `ForeignKey` із моделлю `Class` (`related_name="students"`).

Усі моделі зареєстровані в Django Admin (`schedule/admin.py`).

## Встановлення та запуск

```powershell
# 1. Активуйте віртуальне середовище (або створіть нове)
python -m venv .venv
.venv\Scripts\activate

# 2. Встановіть залежності
pip install -r requirements.txt

# 3. Застосуйте міграції
python manage.py migrate

# 4. Запустіть тести
python manage.py test

# 5. (Опціонально) Створіть суперкористувача та запустіть сервер для адмін-панелі
python manage.py createsuperuser
python manage.py runserver
```

## Публікація на GitHub

1. Створіть новий репозиторій на GitHub (наприклад, `school-schedule-django`).
2. Прив'яжіть віддалений репозиторій і відправте гілку `main`:

```powershell
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

Для подальших змін створюйте окремі гілки та відкривайте Pull Requests у `main`.
