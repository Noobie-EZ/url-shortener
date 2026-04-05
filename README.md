# url-shortener

[Русский](#русский) · [English](#english)

---

## Русский

Генерирует короткие коды для URL, обрабатывает редиректы и считает переходы по каждой ссылке.

Python 3.12 + Flask, хранение в памяти.

### Установка

```bash
pip install -r requirements.txt
cp .env.example .env
```

### Запуск

```bash
# Linux / macOS
PYTHONPATH=src APP_PORT=8107 python -m url_shortener.app

# Windows
set PYTHONPATH=src && set APP_PORT=8107 && py -m url_shortener.app
```

### Использование

Создать короткую ссылку:
```
POST /links
{"url": "https://example.com/some/long/path"}
→ {"code": "ab3f", "url": "https://example.com/some/long/path", "hits": 0}
```

Перейти по короткой ссылке (возвращает 302):
```
GET /ab3f
```

Посмотреть статистику:
```
GET /links/ab3f
→ {"code": "ab3f", "url": "...", "hits": 3}
```

### Тесты

```bash
PYTHONPATH=src pytest checks -q
```

---

## English

Generates short codes for URLs, handles redirects, and tracks click count per link.

Python 3.12 + Flask, in-memory storage.

### Setup

```bash
pip install -r requirements.txt
cp .env.example .env
```

### Run

```bash
# Linux / macOS
PYTHONPATH=src APP_PORT=8107 python -m url_shortener.app

# Windows
set PYTHONPATH=src && set APP_PORT=8107 && py -m url_shortener.app
```

### Usage

Create a short link:
```
POST /links
{"url": "https://example.com/some/long/path"}
→ {"code": "ab3f", "url": "https://example.com/some/long/path", "hits": 0}
```

Visit the short link (returns 302):
```
GET /ab3f
```

Check stats:
```
GET /links/ab3f
→ {"code": "ab3f", "url": "...", "hits": 3}
```

### Tests

```bash
PYTHONPATH=src pytest checks -q
```
