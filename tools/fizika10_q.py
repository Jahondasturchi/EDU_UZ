"""Extra test questions for Fizika 10 (uz), lessons 1-9. Format: text | correct | wrong | wrong | wrong."""
import json
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "backend/materials/demo/fizika-10-uz.json"

EXTRA = {
"1": r"""
3 N va 4 N perpendikulyar kuchlarning teng ta’sir etuvchisi? | 5 N | 7 N | 1 N | 12 N
Bir yo‘nalishdagi 7 N va 9 N kuchlarning teng ta’sir etuvchisi? | 16 N | 2 N | 63 N | 11,4 N
Qarama-qarshi 20 N va 12 N kuchlarning teng ta’sir etuvchisi? | 8 N | 32 N | 240 N | 16 N
8 N va 15 N perpendikulyar kuchlarning teng ta’sir etuvchisi? | 17 N | 23 N | 7 N | 120 N
Har biri 10 N bo‘lgan, orasidagi burchak $120^\circ$ bo‘lgan ikki kuchning teng ta’sir etuvchisi? | 10 N | 20 N | 0 | 17,3 N
Har biri 10 N bo‘lgan, orasidagi burchak $60^\circ$ bo‘lgan ikki kuchning teng ta’sir etuvchisi? | $10\sqrt{3}$ N | 10 N | 20 N | 5 N
6 N va 10 N kuchlarning teng ta’sir etuvchisi qaysi qiymatni qabul qila olmaydi? | 3 N | 4 N | 10 N | 16 N
Kuch qanday kattalik? | Vektor kattalik | Skalyar kattalik | Birliksiz kattalik | Asosiy birlik
Kuchning SI dagi birligi? | Nyuton | Joul | Vatt | Paskal
1 N nimaga teng? | $1\ \text{kg}\cdot\text{m/s}^2$ | $1\ \text{kg}\cdot\text{m/s}$ | $1\ \text{kg}\cdot\text{m}^2/\text{s}^2$ | $1\ \text{kg/m}$
Jismga ta’sir etuvchi kuchlarning teng ta’sir etuvchisi nolga teng. Jism… | tinch turadi yoki tekis to‘g‘ri chiziqli harakatlanadi | tezlanish bilan harakatlanadi | aylana bo‘ylab harakatlanadi | albatta to‘xtaydi
2 kg jismga 6 N va 8 N perpendikulyar kuchlar ta’sir qiladi. Tezlanish? | 5 m/s² | 7 m/s² | 1 m/s² | 10 m/s²
Ikki kuch orasidagi burchak $0^\circ$ dan $180^\circ$ gacha ortsa, teng ta’sir etuvchi… | kamayadi | ortadi | o‘zgarmaydi | avval kamayib, keyin ortadi
Kuchlarni qo‘shishning parallelogramm qoidasida teng ta’sir etuvchi nima bilan tasvirlanadi? | Parallelogramm diagonali bilan | Parallelogramm tomoni bilan | Parallelogramm balandligi bilan | Parallelogramm yuzi bilan
50 N kuch gorizontga $60^\circ$ burchak ostida yo‘nalgan. Gorizontal tashkil etuvchisi? | 25 N | 43 N | 50 N | 100 N
100 N kuch gorizontga $30^\circ$ burchak ostida. Vertikal tashkil etuvchisi? | 50 N | 87 N | 100 N | 30 N
5 kg jismga 30 N va 10 N qarama-qarshi kuchlar ta’sir qiladi. Tezlanish? | 4 m/s² | 8 m/s² | 6 m/s² | 2 m/s²
Kuchni o‘lchaydigan asbob? | Dinamometr | Barometr | Spidometr | Ampermetr
Uchta 10 N kuch bir-biriga $120^\circ$ burchak ostida yo‘nalgan. Teng ta’sir etuvchi? | 0 | 30 N | 10 N | 20 N
Teng ta’sir etuvchi kuch deb nimaga aytiladi? | Bir nechta kuch ta’sirini almashtira oladigan bitta kuchga | Eng katta kuchga | Eng kichik kuchga | Kuchlar modullari ko‘paytmasiga
""",
"2": r"""
Markazga intilma tezlanish qayerga yo‘nalgan? | Aylana markaziga | Urinma bo‘ylab | Markazdan tashqariga | Tezlik yo‘nalishida
Markazga intilma tezlanish formulasi? | $a = v^2/R$ | $a = vR$ | $a = v/R^2$ | $a = R/v^2$
$v = 6$ m/s, $R = 3$ m. Markazga intilma tezlanish? | 12 m/s² | 2 m/s² | 18 m/s² | 0,5 m/s²
$m = 0{,}5$ kg, $v = 4$ m/s, $R = 2$ m. Markazga intilma kuch? | 4 N | 16 N | 1 N | 8 N
Tezlik 2 marta ortsa, markazga intilma kuch… | 4 marta ortadi | 2 marta ortadi | 2 marta kamayadi | o‘zgarmaydi
Radius 3 marta ortsa (tezlik o‘zgarmas), markazga intilma tezlanish… | 3 marta kamayadi | 3 marta ortadi | 9 marta kamayadi | o‘zgarmaydi
Aylana bo‘ylab tekis harakatda tezlik moduli… | o‘zgarmaydi | ortadi | kamayadi | nolga teng
Aylana bo‘ylab tekis harakatda tezlik vektori qanday yo‘nalgan? | Aylanaga urinma bo‘ylab | Markazga | Markazdan tashqariga | Radius bo‘ylab
Aylanish davri nima? | Bir marta to‘liq aylanish vaqti | 1 s dagi aylanishlar soni | Aylana uzunligi | Burchak tezlik
Davr va chastota orasidagi bog‘lanish? | $T = 1/\nu$ | $T = \nu$ | $T = 2\pi\nu$ | $T = \nu^2$
Chiziqli va burchak tezlik bog‘lanishi? | $v = \omega R$ | $v = \omega/R$ | $v = \omega^2 R$ | $v = R/\omega$
$\omega = 4$ rad/s, $R = 0{,}5$ m. Chiziqli tezlik? | 2 m/s | 8 m/s | 0,125 m/s | 4,5 m/s
$\omega = 2$ rad/s, $R = 3$ m. Markazga intilma tezlanish? | 12 m/s² | 6 m/s² | 1,5 m/s² | 18 m/s²
Jism 10 s da 20 marta aylandi. Davri? | 0,5 s | 2 s | 200 s | 10 s
Chastota 5 Hz. Davr? | 0,2 s | 5 s | 0,5 s | 2 s
Burilishda avtomobilni aylana bo‘ylab ushlab turuvchi kuch? | Ishqalanish kuchi | Og‘irlik kuchi | Inersiya kuchi | Arximed kuchi
Ipga bog‘lab aylantirilayotgan tosh uchun markazga intilma kuch vazifasini nima bajaradi? | Ipning taranglik kuchi | Og‘irlik kuchi | Havo qarshiligi | Ishqalanish
Aylantirilayotgan toshning ipi uzilsa, tosh qanday harakatlanadi? | Urinma bo‘ylab | Markazga qarab | Radius bo‘ylab tashqariga | Aylana bo‘ylab davom etadi
1000 kg avtomobil 10 m/s tezlikda radiusi 50 m burilishdan o‘tmoqda. Markazga intilma kuch? | 2000 N | 200 N | 5000 N | 20000 N
Burchak tezlik birligi? | rad/s | m/s | Hz·m | s
Radiusi 40 m bo‘lgan qavariq ko‘prikning eng yuqori nuqtasida avtomobil vaznsiz bo‘lishi uchun tezlik? ($g = 10\ \text{m/s}^2$) | 20 m/s | 40 m/s | 10 m/s | 400 m/s
""",
"3": r"""
Erkin tushish tezlanishi taxminan nechaga teng? | $9{,}8\ \text{m/s}^2$ | $8{,}9\ \text{m/s}^2$ | $98\ \text{m/s}^2$ | $1\ \text{m/s}^2$
Jism 3 s erkin tushdi. Tezligi? ($g = 10$) | 30 m/s | 45 m/s | 15 m/s | 3 m/s
Jism 3 s erkin tushdi. Bosib o‘tgan yo‘li? ($g = 10$) | 45 m | 30 m | 90 m | 15 m
125 m balandlikdan erkin tushish vaqti? ($g = 10$) | 5 s | 12,5 s | 25 s | 2,5 s
Tik yuqoriga 20 m/s tezlik bilan otilgan jismning ko‘tarilish vaqti? | 2 s | 4 s | 1 s | 20 s
Tik yuqoriga 20 m/s tezlik bilan otilgan jismning maksimal balandligi? | 20 m | 40 m | 10 m | 200 m
Tik yuqoriga otilgan jismning eng yuqori nuqtadagi tezligi? | 0 | $g$ | boshlang‘ich tezlikka teng | cheksiz
Tik yuqoriga otilgan jismning eng yuqori nuqtadagi tezlanishi? | $g$, pastga yo‘nalgan | 0 | $g$, yuqoriga yo‘nalgan | $2g$
Gorizontal otilgan jism trayektoriyasi? | Parabola | To‘g‘ri chiziq | Aylana | Giperbola
Gorizontal otilgan jismning tushish vaqti nimaga bog‘liq? | Faqat balandlikka | Faqat boshlang‘ich tezlikka | Massaga | Tezlik va massaga
Jism 45 m balandlikdan 10 m/s tezlik bilan gorizontal otildi. Uchish uzoqligi? | 30 m | 45 m | 15 m | 450 m
Gorizontga burchak ostida otilgan jism eng uzoqqa qaysi burchakda uchadi? | $45^\circ$ | $30^\circ$ | $60^\circ$ | $90^\circ$
Havo qarshiligi bo‘lmasa, erkin tushish tezlanishi jism massasiga… | bog‘liq emas | to‘g‘ri proporsional | teskari proporsional | kvadratiga proporsional
Butun olam tortishish qonuni? | $F = G\dfrac{m_1 m_2}{r^2}$ | $F = G\dfrac{m_1 m_2}{r}$ | $F = G m_1 m_2 r^2$ | $F = \dfrac{m_1 m_2}{G r^2}$
Jismlar orasidagi masofa 2 marta ortsa, tortishish kuchi… | 4 marta kamayadi | 2 marta kamayadi | 4 marta ortadi | o‘zgarmaydi
Birinchi kosmik tezlik Yer uchun taxminan? | 7,9 km/s | 11,2 km/s | 16,7 km/s | 3 km/s
Birinchi kosmik tezlik formulasi? | $v = \sqrt{gR}$ | $v = gR$ | $v = \sqrt{2gR}$ | $v = g/R$
Yer sirtidan balandlik ortsa, erkin tushish tezlanishi… | kamayadi | ortadi | o‘zgarmaydi | nolga teng bo‘ladi
30 m/s tezlik bilan tik yuqoriga otilgan jism qancha vaqtdan keyin yerga qaytadi? | 6 s | 3 s | 9 s | 30 s
Erkin tushayotgan jism 2-soniyada qancha yo‘l bosadi? ($g = 10$) | 15 m | 20 m | 5 m | 10 m
Gravitatsiya doimiysi $G$ ning birligi? | $\text{N}\cdot\text{m}^2/\text{kg}^2$ | $\text{N}\cdot\text{kg}^2/\text{m}^2$ | $\text{m/s}^2$ | $\text{N/kg}$
""",
"4": r"""
7 N va 24 N perpendikulyar kuchlarning teng ta’sir etuvchisi? | 25 N | 31 N | 17 N | 168 N
6 kg jismga 18 N kuch ta’sir qiladi. Tezlanish? | 3 m/s² | 108 m/s² | 12 m/s² | 0,33 m/s²
$v = 12$ m/s, $R = 36$ m. Markazga intilma tezlanish? | 4 m/s² | 3 m/s² | 0,33 m/s² | 432 m/s²
Jism 5 s erkin tushdi. Oxirgi tezligi? ($g = 10$) | 50 m/s | 125 m/s | 25 m/s | 5 m/s
Jism 5 s erkin tushdi. Balandlik? ($g = 10$) | 125 m | 50 m | 250 m | 25 m
Tik yuqoriga 40 m/s tezlik bilan otilgan jism qancha balandlikka ko‘tariladi? | 80 m | 40 m | 160 m | 400 m
$a = 9\ \text{m/s}^2$, $v = 6$ m/s. Aylana radiusi? | 4 m | 1,5 m | 54 m | 0,67 m
$F = 50$ N, $m = 2$ kg, $R = 1$ m. Aylana bo‘ylab tezlik? | 5 m/s | 25 m/s | 100 m/s | 10 m/s
Jism 20 m balandlikdan gorizontal otildi va 16 m uzoqlikka tushdi. Boshlang‘ich tezlik? ($g = 10$) | 8 m/s | 16 m/s | 4 m/s | 32 m/s
36 km/soat necha m/s? | 10 m/s | 36 m/s | 3,6 m/s | 100 m/s
Masala yechishda birliklar qaysi tizimga keltiriladi? | SI | SGS | Ixtiyoriy | Texnik tizim
10 N va 10 N kuchlar orasidagi burchak $90^\circ$. Teng ta’sir etuvchi? | $10\sqrt{2}$ N | 20 N | 10 N | 0
3 kg jism 2 m/s² tezlanish olishi uchun teng ta’sir etuvchi kuch? | 6 N | 1,5 N | 5 N | 0,67 N
Jism 2 s da yerga erkin tushdi. Balandlik? ($g = 10$) | 20 m | 10 m | 40 m | 5 m
Jism 10 m/s tezlik bilan tik yuqoriga otildi. 1 s dan keyingi tezligi? | 0 | 10 m/s | 20 m/s | 5 m/s
Davri 2 s, radiusi 1 m bo‘lgan aylana bo‘ylab harakat tezligi? | $\pi$ m/s | $2\pi$ m/s | $\pi/2$ m/s | 2 m/s
Jism 180 m balandlikdan erkin tushmoqda. Tushish vaqti? ($g = 10$) | 6 s | 18 s | 9 s | 3 s
2 kg jismga qarama-qarshi 15 N va 5 N kuchlar ta’sir qiladi. 4 s dan keyingi tezlik (boshida tinch)? | 20 m/s | 5 m/s | 40 m/s | 10 m/s
Radiusi 100 m burilishda tezlanish 4 m/s² dan oshmasligi uchun eng katta tezlik? | 20 m/s | 400 m/s | 25 m/s | 40 m/s
Jism gorizontal 20 m/s tezlik bilan otildi. 2 s dan keyin tezligining vertikal tashkil etuvchisi? | 20 m/s | 40 m/s | 10 m/s | 0
""",
"5": r"""
Og‘irlik kuchi qaysi formula bilan topiladi? | $F = mg$ | $F = ma$ | $F = \mu N$ | $F = kx$
Og‘irlik qaysi jismga qo‘yilgan? | Tayanch yoki osmaga | Jismning o‘ziga | Yerga | Hech narsaga
40 kg bola $1\ \text{m/s}^2$ tezlanish bilan yuqoriga ko‘tarilayotgan liftda. Og‘irligi? ($g = 10$) | 440 N | 400 N | 360 N | 40 N
40 kg bola $1\ \text{m/s}^2$ tezlanish bilan pastga tezlanayotgan liftda. Og‘irligi? | 360 N | 440 N | 400 N | 0
Erkin tushayotgan liftdagi 70 kg odamning og‘irligi? | 0 | 700 N | 1400 N | 70 N
Yuklanish koeffitsiyenti nima? | Og‘irlikning $mg$ ga nisbati | Massaning og‘irlikka nisbati | Tezlanishning tezlikka nisbati | Kuchning yo‘lga ko‘paytmasi
Raketa $a = 30\ \text{m/s}^2$ bilan tik ko‘tarilmoqda. Yuklanish? ($g = 10$) | 4 | 3 | 2 | 30
100 kg yuk arqonda $a = 2\ \text{m/s}^2$ bilan yuqoriga ko‘tarilmoqda. Arqon tarangligi? | 1200 N | 1000 N | 800 N | 200 N
100 kg yuk arqonda $a = 2\ \text{m/s}^2$ bilan pastga tushirilmoqda. Arqon tarangligi? | 800 N | 1200 N | 1000 N | 200 N
Massa jism harakatiga bog‘liqmi (kichik tezliklarda)? | Yo‘q, o‘zgarmaydi | Ha, liftda ortadi | Ha, liftda kamayadi | Vaznsizlikda nolga teng
Og‘irlik birligi? | Nyuton | Kilogramm | Joul | Paskal
Qavariq ko‘prikning eng yuqori nuqtasida avtomobilning og‘irligi… | $mg$ dan kichik | $mg$ dan katta | $mg$ ga teng | cheksiz
Botiq ko‘prikning eng pastki nuqtasida avtomobilning og‘irligi… | $mg$ dan katta | $mg$ dan kichik | $mg$ ga teng | nolga teng
Qavariq ko‘prik ustidagi og‘irlik formulasi? | $P = m(g - v^2/R)$ | $P = m(g + v^2/R)$ | $P = mg$ | $P = mv^2/R$
60 kg odam liftda, tarozi 660 N ko‘rsatmoqda. Tezlanish? ($g = 10$) | 1 m/s², yuqoriga | 1 m/s², pastga | 11 m/s², yuqoriga | 0
Lift pastga harakatlanib, to‘xtash oldidan sekinlashmoqda. Og‘irlik… | ortadi | kamayadi | o‘zgarmaydi | nolga teng
Vaznsizlik holatida mayatnikli soat… | ishlamaydi | tezroq yuradi | sekinroq yuradi | odatdagidek yuradi
Sun’iy yo‘ldosh ichida vaznsizlik bo‘lishining sababi? | Yo‘ldosh va undagi jismlar bir xil tezlanish bilan erkin tushadi | U yerda tortishish yo‘q | Havo yo‘q | Yo‘ldosh juda tez uchadi
1000 kg avtomobil 10 m/s tezlikda radiusi 50 m qavariq ko‘prikdan o‘tmoqda. Eng yuqori nuqtadagi og‘irligi? | 8000 N | 12000 N | 10000 N | 2000 N
2 kg jism dinamometrga osilgan, dinamometr 26 N ko‘rsatmoqda. Tezlanish? ($g = 10$) | 3 m/s², yuqoriga | 3 m/s², pastga | 13 m/s², yuqoriga | 0
""",
"6": r"""
Sirpanish ishqalanish kuchi nimaga bog‘liq? | Sirtlar turi va bosim kuchiga | Faqat tezlikka | Faqat yuzaga | Faqat hajmga
$N = 50$ N, $\mu = 0{,}4$. Ishqalanish kuchi? | 20 N | 125 N | 50,4 N | 12,5 N
Jismga uchta kuch ta’sir qilib, u tekis harakatlanmoqda. Kuchlarning vektor yig‘indisi? | Nolga teng | Eng katta kuchga teng | Massaga teng | Tezlikka proporsional
$m = 2$ kg jism 10 N kuch bilan tortilmoqda, ishqalanish yo‘q. Tezlanish? | 5 m/s² | 20 m/s² | 0,2 m/s² | 8 m/s²
Gorizontal sirtda 5 kg jismning tayanch reaksiyasi? ($g = 10$) | 50 N | 5 N | 500 N | 0
3 kg va 2 kg jismlar ip bilan bog‘langan, silliq stolda 10 N kuch bilan tortilmoqda. Tezlanish? | 2 m/s² | 5 m/s² | 3,3 m/s² | 10 m/s²
Shu tizimda (kuch 3 kg jismga qo‘yilgan) ip tarangligi? | 4 N | 6 N | 10 N | 2 N
Blokka 4 kg va 1 kg yuklar osilgan. Tezlanish? ($g = 10$) | 6 m/s² | 3 m/s² | 10 m/s² | 2 m/s²
Blokka 4 kg va 1 kg yuklar osilgan. Ip tarangligi? | 16 N | 40 N | 10 N | 50 N
Jism tinch turgan paytdagi ishqalanish qanday ataladi? | Tinchlikdagi ishqalanish | Sirpanish ishqalanishi | Dumalash ishqalanishi | Qovushqoq ishqalanish
Qaysi ishqalanish odatda eng kichik? | Dumalash | Sirpanish | Tinchlikdagi | Hammasi teng
$\mu$ ning birligi? | Birliksiz | Nyuton | N/m | kg
20 kg yashik $\mu = 0{,}5$ sirtda turibdi. Uni joyidan siljitish uchun eng kichik gorizontal kuch? | 100 N | 10 N | 200 N | 40 N
5 kg jism 40 N kuch bilan tortilmoqda va $a = 6\ \text{m/s}^2$ tezlanish olmoqda. Ishqalanish kuchi? | 10 N | 30 N | 70 N | 8 N
Avtomobil dvigateli o‘chirilgach 2 m/s² bilan sekinlashdi. $\mu$? ($g = 10$) | 0,2 | 2 | 0,5 | 0,02
Nyutonning uchinchi qonuniga ko‘ra ta’sir va aks ta’sir kuchlari… | teng va qarama-qarshi yo‘nalgan | teng va bir yo‘nalishda | turli modulli | bir jismga qo‘yilgan
Kuch gorizontga $\alpha$ burchak ostida yuqoriga tortsa, tayanch reaksiyasi… | $mg - F\sin\alpha$ | $mg + F\sin\alpha$ | $mg$ | $F\cos\alpha$
Stol ustidagi 2 kg jism blok orqali osilgan 3 kg yukka bog‘langan, ishqalanish yo‘q. Tezlanish? | 6 m/s² | 10 m/s² | 15 m/s² | 4 m/s²
Yo‘lga qum sepilsa, ishqalanish… | ortadi | kamayadi | yo‘qoladi | o‘zgarmaydi
4 kg jism tinch holatdan 12 N teng ta’sir etuvchi kuch ostida 2 s harakatlandi. Tezligi? | 6 m/s | 3 m/s | 24 m/s | 12 m/s
""",
"7": r"""
$v_0 = 10$ m/s, $\mu = 0{,}5$. Tormoz yo‘li? ($g = 10$) | 10 m | 20 m | 5 m | 100 m
$v_0 = 25$ m/s, $a = 5\ \text{m/s}^2$. To‘xtash vaqti? | 5 s | 125 s | 0,2 s | 2,5 s
90 km/soat necha m/s? | 25 | 90 | 9 | 250
90 kg odam liftda, og‘irligi 990 N. Tezlanish? | 1 m/s², yuqoriga | 1 m/s², pastga | 11 m/s² | 0
$m = 10$ kg, $F = 60$ N, $\mu = 0{,}4$. Tezlanish? | 2 m/s² | 6 m/s² | 10 m/s² | 4 m/s²
$m = 2$ kg jism 3 m/s² tezlanish bilan harakatlanmoqda, ishqalanish 4 N. Tortish kuchi? | 10 N | 6 N | 2 N | 14 N
Tormoz yo‘li formulasi? | $s = \dfrac{v_0^2}{2\mu g}$ | $s = \dfrac{v_0}{\mu g}$ | $s = v_0 \mu g$ | $s = \dfrac{2v_0}{\mu g}$
Lift tezlanishi $g$ ga teng va pastga yo‘nalgan. Og‘irlik? | 0 | $mg$ | $2mg$ | $mg/2$
Lift tezlanishi $g$ ga teng va yuqoriga yo‘nalgan. Og‘irlik? | $2mg$ | 0 | $mg$ | $mg/2$
Muz ustida ($\mu = 0{,}05$) 10 m/s tezlikdagi shayba qancha yo‘l sirpanadi? | 100 m | 10 m | 50 m | 200 m
Yuk 500 N ga chidaydigan arqonda ko‘tarilmoqda, $m = 40$ kg. Eng katta tezlanish? ($g = 10$) | 2,5 m/s² | 12,5 m/s² | 10 m/s² | 5 m/s²
8 kg jism 24 N kuch ta’sirida tekis harakatlanmoqda. $\mu$? | 0,3 | 3 | 0,03 | 0,33
Blokda 7 kg va 3 kg yuklar. Tezlanish? ($g = 10$) | 4 m/s² | 10 m/s² | 2,5 m/s² | 7 m/s²
Jism 4 m/s² tezlanish bilan 3 s tezlandi (boshida tinch). Bosib o‘tgan yo‘li? | 18 m | 12 m | 36 m | 6 m
Avtomobil 20 m/s dan 4 s da to‘xtadi. Yo‘lovchiga ta’sir etuvchi tezlanish moduli? | 5 m/s² | 80 m/s² | 0,2 m/s² | 16 m/s²
Shu tormozlanishda 60 kg yo‘lovchini ushlab turuvchi kuch? | 300 N | 600 N | 1200 N | 240 N
$\mu$ 2 marta kamaysa, tormoz yo‘li… | 2 marta ortadi | 2 marta kamayadi | 4 marta ortadi | o‘zgarmaydi
50 kg yuk liftda, lift $a = 2\ \text{m/s}^2$ bilan yuqoriga sekinlashib ko‘tarilmoqda. Og‘irlik? | 400 N | 600 N | 500 N | 100 N
1,5 t avtomobilni $2\ \text{m/s}^2$ tezlanish bilan tortish uchun, qarshilik 500 N bo‘lsa, tortish kuchi? | 3500 N | 3000 N | 2500 N | 500 N
Jism 30 N kuch bilan tortilganda tekis, 50 N bilan tortilganda $4\ \text{m/s}^2$ tezlanish bilan harakatlanadi. Massa? | 5 kg | 12,5 kg | 7,5 kg | 20 kg
""",
"8": r"""
Ishqalanishsiz $45^\circ$ li qiyalikda tezlanish? ($g = 10$, $\sin 45^\circ \approx 0{,}7$) | 7 m/s² | 5 m/s² | 10 m/s² | 4,5 m/s²
10 kg jism $30^\circ$ li qiyalikda. Tayanch reaksiyasi? ($\cos 30^\circ \approx 0{,}87$) | 87 N | 50 N | 100 N | 58 N
$\sin 60^\circ$ taxminan? | 0,87 | 0,5 | 0,71 | 1
$\cos 60^\circ$? | 0,5 | 0,87 | 0,71 | 0
Jismni qiyalik bo‘ylab ishqalanishsiz tekis ko‘tarish uchun kuch? | $mg\sin\alpha$ | $mg\cos\alpha$ | $mg$ | $mg\tan\alpha$
Qiyalikda ishqalanish kuchi formulasi? | $\mu mg\cos\alpha$ | $\mu mg\sin\alpha$ | $\mu mg$ | $mg\sin\alpha$
Jism qiyalikda tinch turishi uchun shart? | $\mu \ge \tan\alpha$ | $\mu \le \tan\alpha$ | $\mu = 0$ | $\mu \ge \sin\alpha$
$\alpha = 30^\circ$, $\mu = 0{,}3$, jism pastga sirpanadi. Tezlanish? ($\cos 30^\circ \approx 0{,}87$) | ≈ 2,4 m/s² | 5 m/s² | ≈ 7,6 m/s² | 3 m/s²
Ishqalanishsiz $30^\circ$ li qiyalikdan 10 m yo‘lni jism qancha vaqtda bosadi (boshida tinch)? | 2 s | 1 s | 4 s | 1,4 s
Shu yo‘l oxirida jism tezligi? | 10 m/s | 5 m/s | 20 m/s | 14 m/s
Qiyalik balandligi 5 m, ishqalanish yo‘q. Pastdagi tezlik? ($g = 10$) | 10 m/s | 5 m/s | 50 m/s | 7 m/s
Ishqalanishsiz qiyalik pastidagi tezlik nimaga bog‘liq? | Faqat balandlikka | Qiyalik burchagiga | Massaga | Qiyalik uzunligiga
Qiyalik burchagi nolga teng bo‘lsa, tayanch reaksiyasi? | $mg$ | 0 | $mg/2$ | $2mg$
Qiyalik bo‘ylab yuqoriga otilgan jismning tezlanish moduli (ishqalanish bilan)? | $g(\sin\alpha + \mu\cos\alpha)$ | $g(\sin\alpha - \mu\cos\alpha)$ | $g\sin\alpha$ | $g\cos\alpha$
20 kg yukni $30^\circ$ li silliq qiyalik bo‘ylab tekis tortish uchun kuch? | 100 N | 200 N | 174 N | 50 N
Qiya tekislikka misol? | Pandus | Richag | Blok | Chig‘ir
$\tan 45^\circ$? | 1 | 0,5 | 0,71 | 0
Jism qiyalikda $\alpha = 20^\circ$ da tekis sirpana boshladi. Bu nimani anglatadi? | $\mu = \tan 20^\circ$ | $\mu = \sin 20^\circ$ | $\mu = 0$ | $\mu = 20$
2 kg jism $30^\circ$ li qiyalikda $2\ \text{m/s}^2$ tezlanish bilan sirpanmoqda. Ishqalanish kuchi? | 6 N | 10 N | 4 N | 14 N
Qiyalik burchagi ortsa, jismning sirtga bosim kuchi… | kamayadi | ortadi | o‘zgarmaydi | avval ortib, keyin kamayadi
""",
"9": r"""
Ish formulasi (kuch yo‘nalishi ko‘chish bilan bir xil)? | $A = Fs$ | $A = F/s$ | $A = ms$ | $A = Fv$
Ish birligi? | Joul | Vatt | Nyuton | Paskal
1 J nimaga teng? | $1\ \text{N}\cdot\text{m}$ | $1\ \text{N/m}$ | $1\ \text{N}\cdot\text{s}$ | $1\ \text{kg}\cdot\text{m}$
50 kg yukni 4 m balandlikka ko‘tarishdagi foydali ish? ($g = 10$) | 2000 J | 200 J | 500 J | 12,5 J
$F = 300$ N, $l = 6$ m. To‘liq ish? | 1800 J | 50 J | 306 J | 900 J
$A_f = 1200$ J, $A_t = 1500$ J. FIK? | 80 % | 125 % | 20 % | 75 %
$\eta = 70\%$, $A_t = 1000$ J. Ishqalanishni yengishga sarflangan ish? | 300 J | 700 J | 1000 J | 70 J
$\eta = 90\%$, $A_f = 450$ J. To‘liq ish? | 500 J | 405 J | 540 J | 4050 J
FIK qaysi harf bilan belgilanadi? | $\eta$ | $\mu$ | $\alpha$ | $\omega$
$l = 10$ m, $h = 2$ m silliq qiyalik. 100 kg yukni tortish kuchi? ($g = 10$) | 200 N | 1000 N | 500 N | 20 N
Shu qiyalikda aslida 250 N kuch kerak bo‘ldi. FIK? | 80 % | 125 % | 25 % | 75 %
Qiya tekislik uzunligi 2 marta oshirilsa (balandlik o‘zgarmas, ishqalanish yo‘q), kerakli kuch… | 2 marta kamayadi | 2 marta ortadi | o‘zgarmaydi | 4 marta kamayadi
Shu holda bajarilgan ish… | o‘zgarmaydi | 2 marta ortadi | 2 marta kamayadi | nolga teng
FIK ni oshirish usuli? | Ishqalanishni kamaytirish | Yuk massasini oshirish | Qiyalikni uzaytirish | Sirtni g‘adir-budur qilish
$\eta = \dfrac{\sin\alpha}{\sin\alpha + \mu\cos\alpha}$ formulada $\mu = 0$ bo‘lsa, FIK? | 100 % | 0 | 50 % | $\sin\alpha$
30 kg yuk $l = 4$ m, $h = 2$ m qiyalik bo‘ylab 200 N kuch bilan ko‘tarildi. FIK? | 75 % | 50 % | 133 % | 60 %
Shu masalada ishqalanish kuchi? | 50 N | 200 N | 150 N | 100 N
Kuch ko‘chishga tik yo‘nalgan bo‘lsa, ish? | Nolga teng | Maksimal | Manfiy | $Fs$ ga teng
Qiyalikda tayanch reaksiya kuchining ishi? | 0 | $mgh$ | $Fl$ | $Nl$
$\alpha = 45^\circ$, $\mu = 0{,}25$. Qiya tekislikning FIK? | 80 % | 75 % | 25 % | 100 %
Quvvat nima? | Vaqt birligida bajarilgan ish | Kuchning yo‘lga ko‘paytmasi | Massaning tezlikka ko‘paytmasi | Kuchning vaqtga ko‘paytmasi
""",
}

if __name__ == "__main__":
    data = json.loads(FILE.read_text(encoding="utf-8"))
    for key, block in EXTRA.items():
        have = {q["text"] for q in data["lessons"][key]["questions"]}
        for line in block.strip().splitlines():
            parts = [p.strip() for p in line.split(" | ")]
            assert len(parts) == 5 and len(set(parts[1:])) == 4, line
            if parts[0] not in have:
                data["lessons"][key]["questions"].append({"text": parts[0], "options": parts[1:], "answer": 0, "explanation": ""})
        print(key, len(data["lessons"][key]["questions"]))
    FILE.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
