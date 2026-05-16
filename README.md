# VendorFlow B2B Platform API

VendorFlow — backend платформа для автоматизации обработки заказов,
управления поставщиками и синхронизации товарных каталогов.

Сервис предоставляет REST API для:
- B2B поставщиков
- интернет-магазинов
- обработки заказов
- синхронизации товаров
- управления корзиной и контактами

---

## Features

- Token-based authentication
- Product catalog management
- Supplier synchronization via YAML import
- Basket and order processing
- Contact management
- Async tasks with Celery
- Email notifications
- Docker support
- PostgreSQL support
- REST API architecture

---

## Technology Stack

- Django
- Django REST Framework
- PostgreSQL
- Celery
- Redis
- Docker

---

## Installation

```bash
git clone <repo>
cd vendorflow_backend

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
```

---

## Run with Docker

```bash
docker compose up --build
```

---

## API Endpoints

- /api/v1/user/register
- /api/v1/user/login
- /api/v1/products
- /api/v1/cart
- /api/v1/orders
- /api/v1/suppliers/import