# Edupage

O‘qituvchilar uchun yagona platforma: fan, sinf va mavzuni tanlaysiz, darsga kerakli
hamma narsa bitta sahifada.

Hozirgi holat (1-qadam): yillik ish rejalar katalogi. O‘zbek va rus sinflar uchun
fan → sinf → yillik mavzular → mavzu sahifasi. Dars xonasi (slayd, tarqatma, o‘yinlar,
test, doska), ro‘yxatdan o‘tish va obuna keyingi qadamlarda qo‘shiladi.

## Tuzilishi

- `backend/` — Django + Django REST Framework. `catalog` ilovasi: fanlar, ish rejalar,
  dars mavzulari, darsliklar.
- `frontend/` — React (Vite).

## Ishga tushirish

Backend (Python 3.12+):

```bash
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

`DATABASE_URL` berilmasa SQLite ishlatiladi. PostgreSQL uchun `docker compose up -d`
va `.env.example` dagi `DATABASE_URL`.

Frontend (Node 20+):

```bash
cd frontend
npm install
npm run dev
```

Sayt: http://localhost:5173, admin: http://localhost:8000/admin/

## Ish rejalarni yuklash

Hamma fayllarni birdan:

```bash
python manage.py import_plans "C:\Users\User\Desktop\EDUWEB\O'zbek" "C:\Users\User\Desktop\EDUWEB\Rus"
```

Fan, sinf va til fayl nomidan aniqlanadi (`6-sinf Fizika yillik ...xlsx`,
`6_кл_Физика_годовой_...xlsx`). Buyruqni qayta ishga tushirish xavfsiz: mavjud reja
yangilanadi.

Bitta faylni admin orqali: **Yillik ish rejalar → Qo‘shish**, faylni tanlang. Yangi sinf
yoki fan uchun reja yuklansa, u saytda o‘zi paydo bo‘ladi. Darsliklar **Darsliklar**
bo‘limida yuklanadi.

## Testlar

```bash
cd backend && python manage.py test
cd frontend && npm run lint && npm run build
```

## Dars xonasi va materiallar (2-qadam)

Har bir mavzuning sahifasida beshta bo‘lim bor: slayd (to‘liq ekran rejimi bilan), tarqatma (chop etiladi), o‘yin (qirqib olinadigan kartochkalar), test (savollar soni va manbasi tanlanadi, chop etiladi) va doska.

Materiallar `materials` ilovasida saqlanadi. Ularni uch yo‘l bilan to‘ldirish mumkin:

```bash
# 1. Namuna materiallar (Fizika 10-sinf, 1–3-darslar)
python manage.py load_demo_materials

# 2. Darsliklardan matn ajratish (admin orqali yuklangan PDF fayllar)
python manage.py extract_textbooks

# 3. AI bilan yaratish (Google AI Studio’dan olingan bepul kalit kerak)
export GEMINI_API_KEY=...        # Windows: set GEMINI_API_KEY=...
python manage.py generate_materials --subject fizika --grade 10 --lang uz --first 1 --last 10
```

`GEMINI_MODEL` o‘zgaruvchisi bilan modelni almashtirish mumkin. Admin panelda darslar ro‘yxatidan ham “AI bilan material yaratish” amali ishlaydi (bir martada ko‘pi bilan 5 ta dars).
