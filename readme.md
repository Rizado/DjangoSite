# Django Multilingual Site — Step 1: Users & Authentication

[English](#english) | [Русский](#русский)

---

## English

### Overview

This is **Step 1** of a series documenting the development of a multilingual informational website using Django. The project features a Spanish-themed design, custom user model, and flexible architecture for future expansion.

**Repository:** [Your GitHub Link Here]  
**Series:** Building a Django Site from Scratch

### What's Implemented in Step 1

| Feature                          | Status |
|----------------------------------|--------|
| Custom User model (AbstractUser) | ✅     |
| User registration                | ✅     |
| User login/logout                | ✅     |
| User profile page                | ✅     |
| Auto-generated user slug         | ✅     |
| Bootstrap 5 templates            | ✅     |
| Spanish color theme (yellow/red) | ✅     |
| Django messages framework        | ✅     |
| Jazzmin admin                    | Step 2 |

### Quick Start

#### Requirements

- Python 3.10+
- Django 6.0+
- pip

#### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/django-site.git
cd django-site

# Checkout Step 1
git checkout v0.1-step-1-users

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

Visit http://127.0.0.1:8000/

### Project Structure

```
django-site/
├── config/                 # Project settings
├── user/                   # User app
│   ├── models.py           # Custom User model
│   ├── views.py            # Auth views
│   ├── forms.py            # Login/Register forms
│   └── urls.py             # User URLs
├── templates/
│   ├── base.html           # Base template
│   ├── index.html          # Home page
│   └── user/
│       ├── login.html
│       ├── register.html
│       ├── view.html
│       └── registered.html
├── manage.py
└── requirements.txt
```

### Database Models

#### User Model

| Field          | Type       | Description                               |
|----------------|------------|-------------------------------------------|
| username       | CharField  | Login username                            |
| email          | EmailField | User email                                |
| user_slug      | SlugField  | Unique URL-friendly slug (auto-generated) |
| birthday       | DateField  | Date of birth (optional)                  |
| location       | CharField  | User location (optional)                  |
| user_vk        | URLField   | VK profile link                           |
| user_facebook  | URLField   | Facebook profile link                     |
| user_instagram | URLField   | Instagram profile link                    |
| user_x         | URLField   | X (Twitter) profile link                  |
| user_telegram  | URLField   | Telegram username                         |
| user_wa        | URLField   | WhatsApp number                           |
| user_github    | URLField   | GitHub profile link                       |

### Design

Framework: Bootstrap 5

Theme: Spanish colors (yellow #FFC400, red #AA151B)

Languages: English, Spanish, Russian (ready for i18n)

Responsive: Mobile-friendly

### Key Features

#### Auto-Generated Slug

```
def save(self, *args, **kwargs):
    if not self.user_slug:
        base_slug = slugify(self.username)
        self.user_slug = base_slug
        cnt = 1
        while User.objects.filter(user_slug=self.user_slug).exists():
            self.user_slug = f"{base_slug}-{cnt}"
            cnt += 1
    super().save(*args, **kwargs)
```

#### User Profile URL

/user/{user_slug}/

Example: /user/admin/

### Next Steps (Step 2)

- Django Jazzmin admin configuration
- Site settings model (key-value storage)

### License

MIT License

---

## Русский

### Обзор

Это **Шаг 1** серии материалов по разработке многоязычного информационного сайта на Django. Проект оформлен в испанском стиле, использует кастомную модель пользователя и гибкую архитектуру для будущего расширения.

**Репозиторий:** [Ваша ссылка на GitHub]
**Серия:** Создаём сайт на Django с нуля

### Что реализовано на Шаге 1

| Функция                                    | Статус |
|--------------------------------------------|--------|
| Кастомная модель User (AbstractUser)       | ✅     |
| Регистрация пользователей                  | ✅     |
| Вход/выход                                 | ✅     |
| Страница профиля                           | ✅     |
| Автогенерация слага пользователя           | ✅     |
| Шаблоны на Bootstrap 5                     | ✅     |
| Испанская цветовая схема (жёлтый/красный)  | ✅     |
| Django messages framework                  | ✅     |
| Jazzmin админка (готово)                   | Шаг 2  |

### Быстрый старт

#### Требования

- Python 3.10+
- Django 6.0+
- pip

 #### Установка

```
# Клонировать репозиторий
git clone https://github.com/yourusername/django-site.git
cd django-site

# Переключиться на Шаг 1
git checkout v0.1-step-1-users

# Создать виртуальное окружение
python -m venv .venv
source .venv/bin/activate  # На Windows: .venv\Scripts\activate

# Установить зависимости
pip install -r requirements.txt

# Применить миграции
python manage.py migrate

# Создать суперпользователя
python manage.py createsuperuser

# Запустить сервер разработки
python manage.py runserver
```

Откройте http://127.0.0.1:8000/

### Структура проекта

```
django-site/
├── config/                 # Настройки проекта
├── user/                   # Приложение пользователей
│   ├── models.py           # Кастомная модель User
│   ├── views.py            # Views для авторизации
│   ├── forms.py            # Формы входа/регистрации
│   └── urls.py             # URL-маршруты
├── templates/
│   ├── base.html           # Базовый шаблон
│   ├── index.html          # Главная страница
│   └── user/
│       ├── login.html
│       ├── register.html
│       ├── view.html
│       └── registered.html
├── manage.py
└── requirements.txt
```

### Модели базы данных

#### Модель User

| Field          | Type       | Description                               |
|----------------|------------|-------------------------------------------|
| username       | CharField  | Login username                            |
| email          | EmailField | User email                                |
| user_slug      | SlugField  | Unique URL-friendly slug (auto-generated) |
| birthday       | DateField  | Date of birth (optional)                  |
| location       | CharField  | User location (optional)                  |
| user_vk        | URLField   | VK profile link                           |
| user_facebook  | URLField   | Facebook profile link                     |
| user_instagram | URLField   | Instagram profile link                    |
| user_x         | URLField   | X (Twitter) profile link                  |
| user_telegram  | URLField   | Telegram username                         |
| user_wa        | URLField   | WhatsApp number                           |
| user_github    | URLField   | GitHub profile link                       |

### Дизайн

Фреймворк: Bootstrap 5

Тема: Испанские цвета (жёлтый #FFC400, красный #AA151B)

Языки: Английский, Испанский, Русский (готово к i18n)

Адаптивность: Мобильная версия

### Ключевые особенности

#### Автогенерация слага

```
def save(self, *args, **kwargs):
    if not self.user_slug:
        base_slug = slugify(self.username)
        self.user_slug = base_slug
        cnt = 1
        while User.objects.filter(user_slug=self.user_slug).exists():
            self.user_slug = f"{base_slug}-{cnt}"
            cnt += 1
    super().save(*args, **kwargs)
```

#### URL профиля пользователя

```
/user/{user_slug}/
Пример: /user/admin/
```

### Следующие шаги (Шаг 2)

- Настройка админки Django Jazzmin
- Модель настроек сайта (ключ-значение)

### Лицензия

MIT License
