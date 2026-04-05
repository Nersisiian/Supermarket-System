# 🛒 Supermarket System

**Supermarket System** — это мощная система управления супермаркетом с веб-API на FastAPI и админ-панелью на Streamlit.  
Проект полностью асинхронный, с поддержкой PostgreSQL, CRUD для товаров и пользователей, тестами и Docker-окружением.  

---

## 🔹 Возможности

- Управление товарами: добавление, редактирование, просмотр
- Управление пользователями: регистрация и список пользователей
- Продажи и аналитика (базовая структура)
- Админ-панель на Streamlit
- Асинхронная работа с PostgreSQL через SQLAlchemy
- Полная Docker-поддержка для быстрого деплоя
- Тесты на pytest и httpx

---

## ⚡ Быстрый запуск

### 1️⃣ С Docker (рекомендуется)

```bash
git clone  https://github.com/Nersisiian/Supermarket-System.git
cd Supermarket-System
docker-compose up --build
