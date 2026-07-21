# Xarajatlar kundaligi API

Shaxsiy xarajatlarni boshqarish uchun REST API. Django + Django REST Framework.

## O'rnatish

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Server `http://127.0.0.1:8000` da ishlaydi.

## Modellar

- **Category** — `nomi` (masalan: Oziq-ovqat, Transport)
- **Expense** — `kategoriya`, `summa`, `izoh`, `xarajat_sanasi`

## Endpointlar

### Kategoriyalar (CRUD)

| Metod | URL | Tavsif |
|-------|-----|--------|
| GET | `/api/categories/` | Barcha kategoriyalar |
| POST | `/api/categories/` | Yangi kategoriya |
| GET | `/api/categories/{id}/` | Bitta kategoriya |
| PUT | `/api/categories/{id}/` | Yangilash |
| DELETE | `/api/categories/{id}/` | O'chirish |

**Misol — kategoriya yaratish:**
```bash
curl -X POST http://127.0.0.1:8000/api/categories/ \
  -H "Content-Type: application/json" \
  -d "{\"nomi\": \"Oziq-ovqat\"}"
```

### Xarajatlar (CRUD + filtr)

| Metod | URL | Tavsif |
|-------|-----|--------|
| GET | `/api/expenses/` | Barcha xarajatlar |
| POST | `/api/expenses/` | Yangi xarajat |
| GET | `/api/expenses/{id}/` | Bitta xarajat |
| PUT | `/api/expenses/{id}/` | Yangilash |
| DELETE | `/api/expenses/{id}/` | O'chirish |

**Filtrlar:**
- `GET /api/expenses/?category=1` — kategoriya bo'yicha
- `GET /api/expenses/?from_date=2026-01-01&to_date=2026-01-31` — sana oralig'i

**Misol — xarajat yaratish:**
```bash
curl -X POST http://127.0.0.1:8000/api/expenses/ \
  -H "Content-Type: application/json" \
  -d "{\"kategoriya\": 1, \"summa\": 50000, \"izoh\": \"non\", \"xarajat_sanasi\": \"2026-01-15\"}"
```

### Summary

`GET /api/summary/` — umumiy summa va kategoriya bo'yicha taqsimot.

**Javob misoli:**
```json
{
  "total": 1250000,
  "by_category": [
    {"category": "Oziq-ovqat", "total": 800000},
    {"category": "Transport", "total": 450000}
  ]
}
```

## Validatsiya qoidalari

- `summa` musbat bo'lishi kerak (0 yoki manfiy — 400 xato)
- `xarajat_sanasi` kelajakda bo'lmasligi kerak (400 xato)

## Kategoriya o'chirish

Agar kategoriya o'chirilsa, unga bog'langan **barcha xarajatlar ham o'chiladi** (`on_delete=CASCADE`). Bu oddiy yechim — ma'lumotlar bazasida "osilib qolgan" yozuvlar qolmaydi.

## Testlar

```bash
python manage.py test expenses
```

## Texnologiyalar

- Python 3
- Django
- Django REST Framework
- SQLite
