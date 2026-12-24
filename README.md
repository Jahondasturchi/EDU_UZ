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

## Onlayn test va bellashuv (3-qadam)

Dars sahifasining “Test” va “O‘yin” bo‘limlarida o‘qituvchi xona ochadi. Ekranda QR kod, havola va 6 belgili kod chiqadi. O‘quvchilar `/j/<kod>` sahifasiga kirib, faqat ismini yozadi.

- **Onlayn test**: umumiy vaqt beriladi, o‘quvchi savollar orasida erkin yuradi va javobini o‘zgartira oladi.
- **Bellashuv**: har bir savolga alohida vaqt, tez va to‘g‘ri javobga ko‘proq ball.

Yakunda o‘qituvchi ekranida o‘rinlar va har bir savol bo‘yicha sinf natijasi, o‘quvchida esa o‘z xatolari va to‘g‘ri javoblar ko‘rinadi. Holat har 2 soniyada so‘rov bilan yangilanadi, shuning uchun alohida WebSocket serveri kerak emas. Xona ochish va qo‘shilish so‘rovlari cheklangan (throttle); bir nechta server jarayoni ishlatilsa, Django `CACHES` sozlamasini umumiy keshga (masalan Redis) ulang.

## Boyitilgan slayd va tarqatmalar

- Slaydning `visual` maydoni jonli rasm beradi: `plot` (2D grafik), `surface` (aylanuvchi 3D sirt), `numberline` (1D son o‘qi), `chart` (ustunli diagramma) yoki `scene` (tayyor animatsiya: vectors, circular, projectile, pendulum, wave, orbit va boshqalar). Formulalar brauzerda maxsus parser bilan o‘qiladi, kod sifatida bajarilmaydi.
- Tarqatma `worksheet` bloklaridan tuziladi: calc, find, draw, truefalse, life, logic, create, match. Har bir blok o‘z rangi bilan chop etiladi.
- “O‘yin” bo‘limidagi “Boshqotirmalar” varag‘i darsning `terms` kalit so‘zlaridan so‘z qidiruv, harflarni joylash, shaklli sudoku va ketma-ketlik tuzadi; har bosishda yangi variant.

## O‘yinlar, qo‘shimcha varaqlar va darsliklar

- “O‘yin” bo‘limida 7 tur: onlayn bellashuv (telefon), jamoaviy viktorina va xotira o‘yini (ekranda), juftini top, bingo, domino va boshqotirmalar (chop etiladi).
- “Tarqatma” bo‘limida uch varaq: ish varag‘i, slaydlardan tuziladigan tayanch konspekt va chiqish chiptasi.
- Darsliklarni papkadan o‘qish: `python manage.py import_textbooks "C:\...\Darsliklar"`. Papka ichida `5-sinf`, `6-sinf` kabi papkalar bo‘lishi kerak, fan fayl nomidan aniqlanadi. Faqat matn saqlanadi, PDF ko‘chirilmaydi. Skanerlangan (matnsiz) PDF’lar hisobotda alohida ko‘rsatiladi.
