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
