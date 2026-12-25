"""Hand-written materials for Fizika 10 (uz), lessons 21-26."""
import json

from fizika10_a import B, C, FILE, S, T, TF, chart, plot, scene
from fizika10_b import QS

L = {}

L["21"] = {
    "slides": [
        S("title", "Mexanik to‘lqinlar", ["Fizika · 10-sinf", "Suvga tosh tashlansa, to‘lqin tarqaladi. Suvning o‘zi ham oqib ketadimi?"]),
        S("content", "To‘lqin nima?", ["Tebranishlarning muhitda vaqt o‘tishi bilan tarqalishi", "To‘lqin modda emas, energiya ko‘chiradi", "Mexanik to‘lqin tarqalishi uchun elastik muhit kerak"], visual=scene("wave", "Zarralar joyida tebranadi, to‘lqin esa oldinga siljiydi")),
        S("content", "Ko‘ndalang va bo‘ylama to‘lqinlar", ["Ko‘ndalang: zarralar tarqalish yo‘nalishiga tik tebranadi (arqon, tor)", "Bo‘ylama: zarralar tarqalish yo‘nalishi bo‘ylab tebranadi (tovush, prujina)", "Ko‘ndalang to‘lqin faqat qattiq jismlarda, bo‘ylama — barcha muhitlarda tarqaladi"], visual=plot([("sin(x)", "ko‘ndalang to‘lqin shakli")], [0, 12.57], "Do‘nglik va botiqliklar almashinadi", "x", "y")),
        S("formula", "To‘lqin uzunligi va tezligi", ["To‘lqin uzunligi $\\lambda$ — bir davrda bosib o‘tilgan masofa", "Qo‘shni ikki do‘nglik orasidagi masofa", "Tezlik muhitga bog‘liq, chastota — manbaga"], "v = \\dfrac{\\lambda}{T} = \\lambda\\nu", plot([("sin(x)", "λ = 6,28"), ("sin(2*x)", "λ = 3,14: chastota 2 marta katta")], [0, 12.57], "Bir xil tezlikda chastota ortsa, to‘lqin uzunligi qisqaradi", "x, m", "y")),
        S("formula", "Yuguruvchi to‘lqin tenglamasi", ["Har bir nuqta manbadan $x/v$ vaqt kechikib tebranadi", "$k = 2\\pi/\\lambda$ — to‘lqin soni", "Tenglama ham vaqtga, ham koordinataga bog‘liq"], "y = A\\sin(\\omega t - kx)", {"type": "surface", "fn": "sin(x-y)", "range": [0, 6.28], "caption": "To‘lqinning koordinata (x) va vaqt (y) bo‘yicha manzarasi"}),
        S("example", "Masala", ["Qayiq to‘lqinda 10 s da 5 marta tebrandi, qo‘shni do‘ngliklar orasi 3 m", "$T = 2$ s, $\\lambda = 3$ m", "$v = \\lambda/T = 1{,}5$ m/s"], visual=chart(["Havo", "Suv", "Po‘lat"], [340, 1500, 5000], "m/s", "Tovush to‘lqinining turli muhitlardagi tezligi")),
        S("content", "To‘lqin hodisalari", ["Qaytish: to‘siqdan orqaga qaytadi (aks sado)", "Interferensiya: to‘lqinlar qo‘shilib, kuchayadi yoki susayadi", "Difraksiya: to‘siqni aylanib o‘tadi"]),
        S("summary", "Xulosa", ["To‘lqin — tebranishning muhitda tarqalishi", "$v = \\lambda\\nu$", "Ko‘ndalang va bo‘ylama to‘lqinlar"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("$\\lambda = 2$ m, $\\nu = 5$ Hz. Tezlik?", "10 m/s"), T("$v = 340$ m/s, $\\nu = 170$ Hz. To‘lqin uzunligi?", "2 m"), T("$v = 12$ m/s, $\\lambda = 3$ m. Davr?", "0,25 s")]),
        B("find", "Grafikdan toping", [T("Qo‘shni do‘nglik va botiqlik orasi 0,5 m. $\\lambda = ?$", "1 m"), T("To‘lqin 4 s da 20 m tarqaldi, $T = 0{,}5$ s. $\\lambda = ?$", "2,5 m"), T("$y = 0{,}02\\sin(10\\pi t - \\pi x)$. To‘lqin uzunligi?", "2 m")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("To‘lqin moddani ko‘chiradi.", False), TF("Tovush — bo‘ylama to‘lqin.", True), TF("Mexanik to‘lqin vakuumda tarqaladi.", False), TF("To‘lqin boshqa muhitga o‘tganda chastotasi o‘zgarmaydi.", True)]),
        B("life", "Hayotiy masalalar", [T("Baliqchi po‘kagi 20 s da 40 marta tebrandi, do‘ngliklar orasi 1,2 m. To‘lqin tezligi?", "2,4 m/s"), T("Zilzilada bo‘ylama to‘lqin 8 km/s, ko‘ndalang 4 km/s. 80 km uzoqlikka ular qancha farq bilan yetadi?", "10 s"), T("Stadiondagi «to‘lqin»da tomoshabinlar qanday harakat qiladi?", "Joyida turib-o‘tiradi: ko‘ndalang to‘lqin modeli")]),
        B("draw", "Chizing", [T("Amplitudasi 2 sm, to‘lqin uzunligi 4 sm bo‘lgan ko‘ndalang to‘lqinni chizing va $\\lambda$, $A$ ni belgilang.", "")]),
        B("match", "Juftini toping", [T("Arqondagi to‘lqin", "Ko‘ndalang"), T("Tovush", "Bo‘ylama"), T("Aks sado", "Qaytish"), T("To‘siqni aylanib o‘tish", "Difraksiya")]),
    ],
    "cards": [C("Tebranishning muhitda tarqalishi", "To‘lqin"), C("To‘lqin tezligi", "$v = \\lambda\\nu$"), C("Qo‘shni do‘ngliklar orasi", "To‘lqin uzunligi"), C("Tarqalishga tik tebranish", "Ko‘ndalang to‘lqin"), C("Tarqalish bo‘ylab tebranish", "Bo‘ylama to‘lqin"), C("To‘lqin nimani ko‘chiradi?", "Energiyani"), C("To‘siqni aylanib o‘tish", "Difraksiya"), C("To‘lqinlarning qo‘shilishi", "Interferensiya")],
    "terms": ["tolqin", "uzunlik", "chastota", "muhit", "difraksiya", "tezlik", "amplituda", "energiya", "tebranish", "davr"],
    "questions": QS(r"""
Mexanik to‘lqin nima? | Tebranishlarning elastik muhitda tarqalishi | Moddaning oqishi | Jismning aylanishi | Zaryadlar harakati
To‘lqin tezligi formulasi? | $v = \lambda\nu$ | $v = \lambda/\nu$ | $v = \nu/\lambda$ | $v = \lambda T$
To‘lqin uzunligi nima? | To‘lqin bir davrda bosib o‘tgan masofa | Amplitudaning ikki barobari | 1 s da bosilgan masofa | Tebranishlar soni
$\lambda = 4$ m, $\nu = 2{,}5$ Hz. Tezlik? | 10 m/s | 1,6 m/s | 6,5 m/s | 0,625 m/s
$v = 330$ m/s, $\nu = 110$ Hz. To‘lqin uzunligi? | 3 m | 0,33 m | 36300 m | 220 m
$v = 20$ m/s, $\lambda = 5$ m. Chastota? | 4 Hz | 100 Hz | 0,25 Hz | 25 Hz
Zarralar tarqalish yo‘nalishiga tik tebranadigan to‘lqin? | Ko‘ndalang | Bo‘ylama | Turg‘un | Sferik
Tovush to‘lqini qanday to‘lqin (havoda)? | Bo‘ylama | Ko‘ndalang | Elektromagnit | Sirt
Ko‘ndalang mexanik to‘lqin qaysi muhitda tarqaladi? | Qattiq jismlarda | Gazlarda | Vakuumda | Faqat suyuqlik ichida
Mexanik to‘lqin vakuumda tarqaladimi? | Yo‘q | Ha | Faqat ko‘ndalang | Faqat bo‘ylama
To‘lqin nimani ko‘chiradi? | Energiyani | Moddani | Massani | Zaryadni
To‘lqin bir muhitdan boshqasiga o‘tganda nima o‘zgarmaydi? | Chastota | Tezlik | To‘lqin uzunligi | Tezlik va to‘lqin uzunligi
Qo‘shni do‘nglik va botiqlik orasidagi masofa 2 m. To‘lqin uzunligi? | 4 m | 2 m | 1 m | 8 m
To‘lqin 5 s da 30 m masofaga tarqaldi. Tezligi? | 6 m/s | 150 m/s | 35 m/s | 0,17 m/s
Po‘kak 10 s da 20 marta tebrandi, to‘lqin tezligi 3 m/s. To‘lqin uzunligi? | 1,5 m | 6 m | 0,67 m | 60 m
Chastota 2 marta ortsa (tezlik o‘zgarmas), to‘lqin uzunligi… | 2 marta kamayadi | 2 marta ortadi | o‘zgarmaydi | 4 marta kamayadi
To‘lqinning to‘siqni aylanib o‘tishi? | Difraksiya | Interferensiya | Qaytish | Sinish
Ikki to‘lqin qo‘shilib kuchayishi yoki susayishi? | Interferensiya | Difraksiya | Dispersiya | Rezonans
To‘lqin soni formulasi? | $k = 2\pi/\lambda$ | $k = \lambda/2\pi$ | $k = 2\pi\lambda$ | $k = 1/T$
$y = 0{,}1\sin(4\pi t - 2\pi x)$. To‘lqin tezligi? | 2 m/s | 0,5 m/s | 8 m/s | $2\pi$ m/s
Bir xil fazada tebranuvchi eng yaqin ikki nuqta orasidagi masofa? | $\lambda$ | $\lambda/2$ | $2\lambda$ | $\lambda/4$
Qarama-qarshi fazada tebranuvchi eng yaqin ikki nuqta orasidagi masofa? | $\lambda/2$ | $\lambda$ | $\lambda/4$ | $2\lambda$
"""),
}

L["22"] = {
    "slides": [
        S("title", "Tovush to‘lqinlari", ["Fizika · 10-sinf", "Nega chaqmoq avval ko‘rinadi, keyin gumburlaydi?"]),
        S("content", "Tovush nima?", ["Elastik muhitda tarqaluvchi bo‘ylama mexanik to‘lqin", "Inson qulog‘i 16 Hz dan 20 000 Hz gacha eshitadi", "16 Hz dan past — infratovush, 20 kHz dan yuqori — ultratovush"], visual=chart(["Infratovush", "Eshitiladigan", "Ultratovush"], [16, 20000, 100000], "Hz", "Chastota diapazonlarining yuqori chegaralari")),
        S("content", "Tovush tezligi", ["Havoda (20 °C): taxminan 340 m/s", "Suvda: taxminan 1500 m/s, po‘latda: taxminan 5000 m/s", "Vakuumda tovush tarqalmaydi"], visual=chart(["Havo", "Suv", "Po‘lat"], [340, 1500, 5000], "m/s", "Muhit zichroq va elastikroq bo‘lsa, tovush tezroq tarqaladi")),
        S("content", "Tovush xarakteristikalari", ["Balandlik (ton) — chastotaga bog‘liq", "Qattiqlik — amplitudaga bog‘liq, detsibelda (dB) o‘lchanadi", "Tembr — qo‘shimcha tonlar (obertonlar) tarkibiga bog‘liq"], visual=plot([("sin(x)", "past ton"), ("sin(3*x)", "baland ton"), ("2*sin(x)", "qattiqroq tovush")], [0, 12.57], "Chastota tonni, amplituda qattiqlikni belgilaydi", "t", "p")),
        S("formula", "Aks sado va exolokatsiya", ["Tovush to‘siqdan qaytadi", "Borib-kelish vaqti $t$ bo‘lsa, to‘siqqacha masofa:", "Ko‘rshapalak, delfin, exolot, UZI shu usulda ishlaydi"], "s = \\dfrac{vt}{2}", scene("wave", "To‘lqin to‘siqqa borib, orqaga qaytadi")),
        S("example", "Masala", ["Chaqmoq chaqqach 6 s dan keyin gumburladi", "$s = vt = 340 \\cdot 6 = 2040$ m", "Exolot signali 0,4 s da qaytdi: chuqurlik $= 1500 \\cdot 0{,}4/2 = 300$ m"]),
        S("content", "Shovqin va salomatlik", ["Shivirlash ≈ 20 dB, suhbat ≈ 60 dB, konsert ≈ 110 dB", "85 dB dan yuqori uzoq ta’sir eshitishga zarar", "130 dB — og‘riq chegarasi"], visual=chart(["Shivir", "Suhbat", "Ko‘cha", "Konsert", "Reaktiv"], [20, 60, 80, 110, 140], "dB", "Tovush qattiqligi darajalari")),
        S("summary", "Xulosa", ["Tovush — bo‘ylama to‘lqin, 16 Hz – 20 kHz", "Ton — chastota, qattiqlik — amplituda", "Aks sado: $s = vt/2$"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("$\\nu = 680$ Hz, $v = 340$ m/s. To‘lqin uzunligi?", "0,5 m"), T("Aks sado 3 s dan keyin eshitildi. To‘siqqacha masofa?", "510 m"), T("Suvda $\\nu = 500$ Hz tovush to‘lqin uzunligi? ($v = 1500$ m/s)", "3 m")], "Havoda $v = 340$ m/s"),
        B("find", "Yetishmayotganini toping", [T("$\\lambda = 17$ m, havoda. $\\nu = ?$", "20 Hz"), T("Exolot: chuqurlik 750 m. Signal qancha vaqtda qaytadi?", "1 s"), T("Tovush 1020 m ni 3 s da bosdi. Tezlik?", "340 m/s")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Tovush suvda havodagidan tezroq tarqaladi.", True), TF("Oyda ikki kosmonavt bir-birini shlemsiz eshita oladi.", False), TF("Chastota qancha katta bo‘lsa, ton shuncha baland.", True), TF("Ultratovushni inson eshitadi.", False)]),
        B("life", "Hayotiy masalalar", [T("Chaqmoqdan 9 s keyin momaqaldiroq eshitildi. Chaqmoq qancha uzoqda?", "≈ 3 km"), T("Nega bo‘sh xonada ovoz jaranglaydi?", "Tovush devorlardan qaytadi, yutuvchi buyumlar yo‘q"), T("Ko‘rshapalak 0,02 s da qaytgan signalni tutdi. O‘ljagacha masofa?", "3,4 m")]),
        B("logic", "Mantiqiy savollar", [T("Temir yo‘l relsiga quloq tutilsa, poyezd nega oldinroq eshitiladi?", "Po‘latda tovush tezligi ancha katta"), T("Erkak va ayol ovozi nimasi bilan farq qiladi?", "Chastotasi bilan: ayol ovozi balandroq tonli")]),
        B("match", "Juftini toping", [T("Ton", "Chastota"), T("Qattiqlik", "Amplituda"), T("Tembr", "Obertonlar"), T("Aks sado", "Qaytish")]),
    ],
    "cards": [C("Eshitish diapazoni", "16 Hz – 20 kHz"), C("Havoda tovush tezligi", "≈ 340 m/s"), C("20 kHz dan yuqori", "Ultratovush"), C("16 Hz dan past", "Infratovush"), C("Ton nimaga bog‘liq?", "Chastotaga"), C("Qattiqlik birligi", "Detsibel"), C("Qaytgan tovush", "Aks sado"), C("Suvda tovush tezligi", "≈ 1500 m/s")],
    "terms": ["tovush", "ultratovush", "infratovush", "detsibel", "tembr", "chastota", "shovqin", "exolot", "amplituda", "quloq"],
    "questions": QS(r"""
Tovush qanday to‘lqin? | Bo‘ylama mexanik to‘lqin | Ko‘ndalang mexanik to‘lqin | Elektromagnit to‘lqin | Turg‘un to‘lqin
Inson qulog‘i qaysi chastotalarni eshitadi? | 16 Hz – 20 000 Hz | 1 Hz – 16 Hz | 20 kHz – 100 kHz | 0 – 100 Hz
Havoda tovush tezligi taxminan? | 340 m/s | 1500 m/s | 3·10⁸ m/s | 34 m/s
Suvda tovush tezligi taxminan? | 1500 m/s | 340 m/s | 5000 m/s | 150 m/s
Tovush qayerda tarqalmaydi? | Vakuumda | Suvda | Po‘latda | Havoda
Tovush balandligi (toni) nimaga bog‘liq? | Chastotaga | Amplitudaga | Tezlikka | Muhit zichligiga
Tovush qattiqligi nimaga bog‘liq? | Amplitudaga | Chastotaga | To‘lqin uzunligiga | Tembrga
20 kHz dan yuqori chastotali tovush? | Ultratovush | Infratovush | Shovqin | Oberton
16 Hz dan past chastotali tovush? | Infratovush | Ultratovush | Gipertovush | Ton
Qattiqlik darajasi birligi? | Detsibel | Gers | Paskal | Vatt
$\nu = 170$ Hz, $v = 340$ m/s. To‘lqin uzunligi? | 2 m | 0,5 m | 510 m | 57800 m
Aks sado 4 s dan keyin eshitildi. To‘siqqacha masofa? ($v = 340$ m/s) | 680 m | 1360 m | 340 m | 85 m
Chaqmoqdan 5 s keyin gumburlash eshitildi. Masofa? | 1700 m | 850 m | 68 m | 3400 m
Exolot signali 2 s da qaytdi. Dengiz chuqurligi? ($v = 1500$ m/s) | 1500 m | 3000 m | 750 m | 6000 m
Tovush havodan suvga o‘tganda to‘lqin uzunligi… | ortadi | kamayadi | o‘zgarmaydi | nolga teng bo‘ladi
Bir xil notani chalgan skripka va pianinoni nima farqlaydi? | Tembr | Chastota | Tezlik | Davr
Ko‘rshapalak mo‘ljal olishda nimadan foydalanadi? | Ultratovush exolokatsiyasidan | Infratovushdan | Yorug‘likdan | Radioto‘lqindan
Og‘riq chegarasi taxminan? | 130 dB | 60 dB | 20 dB | 85 dB
Harorat ortsa, havoda tovush tezligi… | ortadi | kamayadi | o‘zgarmaydi | nolga tushadi
$\lambda = 0{,}34$ m havoda. Chastota? | 1000 Hz | 115,6 Hz | 340 Hz | 100 Hz
Tibbiyotda UZI nimaga asoslangan? | Ultratovushning to‘qimalardan qaytishiga | Rentgen nurlariga | Infratovushga | Magnit maydonga
Tovush tezligi qaysi muhitda eng katta? | Po‘latda | Havoda | Suvda | Vakuumda
"""),
}

L["23"] = {
    "slides": [
        S("title", "Masalalar yechish", ["Fizika · 10-sinf", "Tebranishlar, mayatniklar, to‘lqinlar va tovushga doir masalalar"]),
        S("formula", "Kerakli formulalar", ["$T = 1/\\nu$, $\\omega = 2\\pi\\nu$", "$T = 2\\pi\\sqrt{m/k}$, $T = 2\\pi\\sqrt{l/g}$", "$v = \\lambda\\nu$, aks sado: $s = vt/2$"], "x = A\\cos(\\omega t + \\varphi_0)", plot([("cos(x)", "x(t)")], [0, 12.57], "Garmonik tebranish grafigi", "t", "x")),
        S("example", "1-masala", ["$x = 0{,}04\\cos(5\\pi t)$. $A$, $T$, $v_{max}$?", "$A = 0{,}04$ m, $\\omega = 5\\pi$, $T = 2\\pi/\\omega = 0{,}4$ s", "$v_{max} = A\\omega = 0{,}2\\pi \\approx 0{,}63$ m/s"], visual=plot([("0.04*cos(5*3.1416*x)", "x(t), m")], [0, 0.8], "Ikki to‘liq tebranish 0,8 s da", "t, s", "x, m")),
        S("example", "2-masala", ["Mayatnik 1 minutda 30 marta tebrandi. Uzunligi?", "$T = 2$ s, $l = \\dfrac{gT^2}{4\\pi^2}$", "$l \\approx \\dfrac{9{,}8 \\cdot 4}{39{,}5} \\approx 1$ m"], visual=scene("pendulum", "Uzunlik davrni belgilaydi")),
        S("example", "3-masala", ["Tovush $\\nu = 440$ Hz havodan suvga o‘tdi", "Havoda: $\\lambda = 340/440 \\approx 0{,}77$ m", "Suvda: $\\lambda = 1500/440 \\approx 3{,}4$ m, chastota o‘zgarmaydi"], visual=chart(["Havoda λ", "Suvda λ"], [0.77, 3.4], "m", "440 Hz tovushning to‘lqin uzunligi")),
        S("question", "O‘zingiz yeching", ["0,2 kg yuk $k = 80$ N/m prujinada. Davr?", "Ovchi o‘q uzgach 2,5 s dan keyin aks sado eshitdi. O‘rmongacha masofa?"], note="Javoblar: ≈ 0,31 s; 425 m."),
        S("summary", "Xulosa", ["Tenglamadan $A$, $\\omega$ ni o‘qib oling", "Mayatnik davri massaga bog‘liq emas", "Muhit o‘zgarsa, chastota saqlanadi"]),
    ],
    "worksheet": [
        B("calc", "Tebranishlar", [T("$x = 0{,}1\\cos(\\pi t)$. Davr?", "2 s"), T("$m = 0{,}5$ kg, $k = 50$ N/m. $\\omega = ?$", "10 rad/s"), T("$l = 0{,}9$ m, $g = 10\\ \\text{m/s}^2$. Davr?", "≈ 1,9 s")]),
        B("calc", "To‘lqinlar va tovush", [T("$\\nu = 50$ Hz, $\\lambda = 6$ m. Tezlik?", "300 m/s"), T("Aks sado 1,5 s da qaytdi. Masofa? ($v = 340$ m/s)", "255 m"), T("$v = 1500$ m/s, $\\lambda = 0{,}03$ m. Chastota?", "50 kHz")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Mayatnik uzunligi 4 marta qisqarsa, chastota 2 marta ortadi.", True), TF("Prujinali mayatnik davri amplitudaga bog‘liq.", False), TF("50 kHz tovush inson uchun eshitilmaydi.", True), TF("Tovush suvga o‘tganda chastotasi ortadi.", False)]),
        B("life", "Hayotiy masalalar", [T("Arg‘imchoq arqoni 2,5 m. Bir marta borib-kelish vaqti?", "≈ 3,1 s"), T("Kema exoloti 0,6 s da signal oldi. Chuqurlik?", "450 m"), T("Asalari qanoti 1 s da 440 marta qoqadi. Tovush to‘lqin uzunligi?", "≈ 0,77 m")]),
        B("create", "Mustaqil ijod", [T("Ip va kichik yukdan mayatnik yasang, 10 ta tebranish vaqtini o‘lchab, davrni va $g$ ni hisoblang.", "")]),
    ],
    "cards": [C("$\\omega$ va $T$", "$\\omega = 2\\pi/T$"), C("Maksimal tezlik", "$A\\omega$"), C("Mayatnikdan $g$", "$4\\pi^2 l/T^2$"), C("To‘lqin tezligi", "$\\lambda\\nu$"), C("Aks sado masofasi", "$vt/2$"), C("Muhit o‘zgarsa saqlanadi", "Chastota"), C("1 minutda 30 tebranish", "$T = 2$ s"), C("Prujina davri", "$2\\pi\\sqrt{m/k}$")],
    "terms": ["tebranish", "tolqin", "mayatnik", "tovush", "davr", "chastota", "amplituda", "prujina", "masala", "tezlik"],
    "questions": QS(r"""
$x = 0{,}2\cos(4\pi t)$. Davr? | 0,5 s | 2 s | 4 s | 0,25 s
$x = 0{,}2\cos(4\pi t)$. Maksimal tezlik? | ≈ 2,5 m/s | 0,8 m/s | ≈ 31,6 m/s | 0,2 m/s
Jism 1 minutda 120 marta tebrandi. Chastota? | 2 Hz | 120 Hz | 0,5 Hz | 60 Hz
$m = 2$ kg, $k = 200$ N/m. Davr? | ≈ 0,63 s | ≈ 6,3 s | 0,1 s | ≈ 62,8 s
$l = 1{,}6$ m, $g = 10\ \text{m/s}^2$. Davr? | ≈ 2,5 s | ≈ 1 s | ≈ 0,4 s | ≈ 16 s
Mayatnik uzunligi 9 marta ortsa, chastotasi… | 3 marta kamayadi | 3 marta ortadi | 9 marta kamayadi | o‘zgarmaydi
$\lambda = 0{,}5$ m, $\nu = 680$ Hz. Tezlik? | 340 m/s | 1360 m/s | 680,5 m/s | 170 m/s
To‘lqin 3 s da 12 m tarqaldi, $\lambda = 2$ m. Chastota? | 2 Hz | 8 Hz | 0,5 Hz | 24 Hz
Aks sado 0,5 s da qaytdi. Masofa? ($v = 340$ m/s) | 85 m | 170 m | 680 m | 42,5 m
$k = 50$ N/m, $A = 0{,}2$ m. Tebranish energiyasi? | 1 J | 10 J | 5 J | 2 J
$m = 0{,}1$ kg, $v_{max} = 2$ m/s. Tebranish energiyasi? | 0,2 J | 0,4 J | 0,1 J | 2 J
Mayatnik $T = 1{,}57$ s, $l = 0{,}6$ m. Sayyoradagi $g$? | ≈ 9,6 m/s² | ≈ 1,6 m/s² | ≈ 24 m/s² | ≈ 3,7 m/s²
Tovush 440 Hz havodan suvga o‘tdi. Suvdagi chastotasi? | 440 Hz | 1941 Hz | 100 Hz | 0
Ikki nuqta orasi $\lambda/2$. Ularning fazalar farqi? | $\pi$ | $2\pi$ | $\pi/2$ | 0
Amplituda 2 sm. Jism 3 davrda qancha yo‘l bosadi? | 24 sm | 6 sm | 12 sm | 8 sm
Prujinaga 0,4 kg o‘rniga 1,6 kg yuk osildi. Davr… | 2 marta ortadi | 4 marta ortadi | 2 marta kamayadi | o‘zgarmaydi
Delfin 0,2 s da qaytgan signalni tutdi. Baliqqacha masofa? ($v = 1500$ m/s) | 150 m | 300 m | 75 m | 7500 m
$\omega = 10$ rad/s, $A = 5$ sm. Maksimal tezlanish? | 5 m/s² | 0,5 m/s² | 50 m/s² | 500 m/s²
Kuzatuvchi bolg‘a urilganini ko‘rib, 2 s dan keyin eshitdi. Masofa? | 680 m | 170 m | 340 m | 1360 m
$T = 0{,}02$ s tebranish hosil qilgan tovush havoda qanday to‘lqin uzunligiga ega? | 6,8 m | 17000 m | 0,68 m | 68 m
Sekund mayatnigi (T = 2 s) Oyda ($g = 1{,}6\ \text{m/s}^2$) qanday davr bilan tebranadi? | ≈ 4,9 s | 2 s | ≈ 0,8 s | 12 s
Rezonansda nima keskin ortadi? | Amplituda | Davr | Massa | To‘lqin uzunligi
"""),
}

L["24"] = {
    "slides": [
        S("title", "Suyuqlik va gazlar harakati", ["Fizika · 10-sinf", "Nega daryo tor joyda tez oqadi?"]),
        S("content", "Oqim turlari", ["Laminar oqim: qatlamlar aralashmasdan, tekis oqadi", "Turbulent oqim: uyurmalar hosil bo‘ladi, qatlamlar aralashadi", "Ideal suyuqlik: siqilmaydi, ichki ishqalanishi yo‘q"], visual=scene("molecules", "Suyuqlik zarralari oqim bo‘ylab harakatlanadi")),
        S("formula", "Uzluksizlik tenglamasi", ["Siqilmas suyuqlikda har bir kesimdan bir xil hajm o‘tadi", "Nay toraysa, tezlik ortadi", "Sarf: $Q = Sv$ (m³/s)"], "S_1 v_1 = S_2 v_2", plot([("10/x", "v(S), Q = 10")], [1, 10], "Kesim yuzi kichraysa, oqim tezligi ortadi", "S", "v")),
        S("formula", "Bernulli tenglamasi", ["Energiya saqlanish qonunining suyuqlik uchun ifodasi", "$p$ — statik bosim, $\\dfrac{\\rho v^2}{2}$ — dinamik bosim, $\\rho g h$ — gidrostatik", "Gorizontal nayda: tezlik katta joyda bosim kichik"], "p + \\dfrac{\\rho v^2}{2} + \\rho g h = \\text{const}", plot([("100-0.5*x^2", "p(v), ρ = 1")], [0, 12], "Tezlik ortgan sari statik bosim kamayadi", "v", "p")),
        S("formula", "Torrichelli formulasi", ["Idish teshigidan oqib chiqayotgan suyuqlik tezligi", "$h$ — teshik ustidagi suyuqlik balandligi", "Xuddi shu balandlikdan erkin tushgan jism tezligiga teng"], "v = \\sqrt{2gh}", plot([("(20*x)^0.5", "v(h), g = 10")], [0, 5], "Chuqurlik ortsa, oqib chiqish tezligi ortadi", "h, m", "v, m/s")),
        S("example", "Masala", ["Nayning keng qismi $S_1 = 20\\ \\text{sm}^2$, $v_1 = 2$ m/s; tor qismi $S_2 = 5\\ \\text{sm}^2$", "$v_2 = \\dfrac{S_1 v_1}{S_2} = 8$ m/s", "Bosim farqi: $\\Delta p = \\dfrac{\\rho(v_2^2 - v_1^2)}{2} = 500 \\cdot 60 = 30$ kPa"], visual=chart(["Keng qism", "Tor qism"], [2, 8], "m/s", "Tor qismda tezlik 4 marta katta")),
        S("question", "O‘ylab ko‘ring", ["Ikki varaq orasiga puflasangiz, ular yaqinlashadimi yoki uzoqlashadimi?", "Tez o‘tayotgan poyezd yonida turish nega xavfli?"], note="Yaqinlashadi; poyezd tomonda bosim past, odamni tortadi."),
        S("summary", "Xulosa", ["$S_1v_1 = S_2v_2$", "Tezlik katta joyda bosim kichik (Bernulli)", "$v = \\sqrt{2gh}$ — Torrichelli"]),
    ],
    "worksheet": [
        B("calc", "Uzluksizlik tenglamasi", [T("$S_1 = 10\\ \\text{sm}^2$, $v_1 = 3$ m/s, $S_2 = 2\\ \\text{sm}^2$. $v_2 = ?$", "15 m/s"), T("$S = 0{,}02\\ \\text{m}^2$, $v = 5$ m/s. Sarf?", "0,1 m³/s"), T("Nay diametri 2 marta kichraydi. Tezlik?", "4 marta ortadi")]),
        B("calc", "Bernulli va Torrichelli", [T("Teshik suv sathidan 5 m pastda. Oqib chiqish tezligi?", "10 m/s"), T("Suv, $v_1 = 1$ m/s, $v_2 = 3$ m/s, gorizontal nay. Bosim farqi?", "4 kPa"), T("$v = 6$ m/s bo‘lishi uchun suv balandligi?", "1,8 m")], "$g = 10\\ \\text{m/s}^2$, $\\rho = 1000\\ \\text{kg/m}^3$"),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Nayning tor qismida suyuqlik tezroq oqadi.", True), TF("Tezlik katta joyda bosim ham katta.", False), TF("Turbulent oqimda uyurmalar hosil bo‘ladi.", True), TF("Torrichelli formulasida tezlik suyuqlik zichligiga bog‘liq.", False)]),
        B("life", "Hayotiy masalalar", [T("Shlang uchini barmoq bilan qissak, suv nega uzoqqa otiladi?", "Kesim kichrayadi, tezlik ortadi"), T("Kuchli shamolda tom nega ko‘tarilib ketadi?", "Tom ustida tezlik katta, bosim past; ichkaridagi bosim itaradi"), T("Bakdagi kran suv sathidan 0,8 m pastda. Suv qanday tezlikda oqadi?", "4 m/s")]),
        B("draw", "Chizing", [T("Torayuvchi nayni chizing, oqim chiziqlarini va qaysi qismda bosim katta ekanini ko‘rsating.", "Keng qismda bosim katta")]),
        B("logic", "Mantiqiy savollar", [T("Ikki kema yonma-yon tez suzsa, nega bir-biriga tortiladi?", "Oralarida suv tezligi katta, bosim past"), T("Daryo chuqur va keng joyda nega sokin oqadi?", "Kesim katta, tezlik kichik")]),
    ],
    "cards": [C("Uzluksizlik tenglamasi", "$S_1v_1 = S_2v_2$"), C("Tezlik katta joyda", "Bosim kichik"), C("Torrichelli formulasi", "$v = \\sqrt{2gh}$"), C("Dinamik bosim", "$\\rho v^2/2$"), C("Qatlamli tekis oqim", "Laminar"), C("Uyurmali oqim", "Turbulent"), C("Sarf", "$Q = Sv$"), C("Ishqalanishsiz, siqilmas", "Ideal suyuqlik")],
    "terms": ["oqim", "bosim", "tezlik", "laminar", "turbulent", "suyuqlik", "kesim", "sarf", "nay", "zichlik"],
    "questions": QS(r"""
Uzluksizlik tenglamasi? | $S_1v_1 = S_2v_2$ | $S_1/v_1 = S_2/v_2$ | $S_1 + v_1 = S_2 + v_2$ | $p_1v_1 = p_2v_2$
Nay toraygan joyda suyuqlik tezligi… | ortadi | kamayadi | o‘zgarmaydi | nolga teng
Bernulli qonuniga ko‘ra tezlik katta joyda bosim… | kichik | katta | o‘zgarmaydi | cheksiz
$S_1 = 8\ \text{sm}^2$, $v_1 = 1$ m/s, $S_2 = 2\ \text{sm}^2$. $v_2$? | 4 m/s | 0,25 m/s | 16 m/s | 2 m/s
Torrichelli formulasi? | $v = \sqrt{2gh}$ | $v = 2gh$ | $v = \sqrt{gh/2}$ | $v = gh$
Teshik suv sathidan 20 m pastda. Oqib chiqish tezligi? ($g = 10$) | 20 m/s | 200 m/s | 10 m/s | 400 m/s
Qatlamlar aralashmasdan oqadigan oqim? | Laminar | Turbulent | Uyurmali | Statsionar emas
Dinamik bosim formulasi? | $\rho v^2/2$ | $\rho gh$ | $\rho v$ | $mv^2/2$
Suv $v = 4$ m/s. Dinamik bosim? ($\rho = 1000\ \text{kg/m}^3$) | 8 kPa | 4 kPa | 16 kPa | 2 kPa
$S = 0{,}01\ \text{m}^2$, $v = 2$ m/s. 1 minutda oqib o‘tgan suv hajmi? | 1,2 m³ | 0,02 m³ | 12 m³ | 0,2 m³
Nay radiusi 3 marta kichraysa, tezlik… | 9 marta ortadi | 3 marta ortadi | 9 marta kamayadi | o‘zgarmaydi
Bernulli tenglamasi qaysi qonunning ifodasi? | Energiyaning saqlanish qonuni | Impulsning saqlanish qonuni | Massa saqlanish qonuni | Paskal qonuni
Uzluksizlik tenglamasi qaysi qonunning ifodasi? | Massaning saqlanish qonuni | Energiyaning saqlanish qonuni | Nyutonning 3-qonuni | Arximed qonuni
Ideal suyuqlik qanday? | Siqilmas va ichki ishqalanishsiz | Juda zich | Juda qovushqoq | Faqat gaz holatida
Ikki varaq orasiga puflansa, ular… | yaqinlashadi | uzoqlashadi | qimirlamaydi | yirtiladi
Gidrostatik bosim formulasi? | $\rho gh$ | $\rho v^2/2$ | $F/v$ | $mg$
Gorizontal nayda suv tezligi 2 m/s dan 4 m/s ga ortdi. Bosim qanchaga kamaydi? | 6 kPa | 2 kPa | 12 kPa | 8 kPa
Oqib chiqish tezligi 2 marta ortishi uchun suv balandligi… | 4 marta ortishi kerak | 2 marta ortishi kerak | $\sqrt 2$ marta ortishi kerak | 8 marta ortishi kerak
Sarfning SI birligi? | m³/s | m/s | kg/m³ | Pa
Daryo eni 2 marta toraydi (chuqurlik o‘zgarmas). Oqim tezligi… | 2 marta ortadi | 2 marta kamayadi | 4 marta ortadi | o‘zgarmaydi
Uyurmalar hosil bo‘ladigan oqim? | Turbulent | Laminar | Ideal | Statik
Suv bosimi birligi? | Paskal | Nyuton | Joul | Vatt
"""),
}

L["25"] = {
    "slides": [
        S("title", "Bosimning tezlikka bog‘liqligidan texnikada foydalanish", ["Fizika · 10-sinf", "Og‘ir samolyot havoda qanday ushlab turiladi?"]),
        S("content", "Samolyot qanotining ko‘tarish kuchi", ["Qanot shakli: usti qavariq, osti yassiroq", "Qanot ustida havo tezroq oqadi, bosim pastroq", "Bosimlar farqi ko‘tarish kuchini hosil qiladi: $F = \\Delta p \\cdot S$"], visual=plot([("0.6*x^2", "F(v): ko‘tarish kuchi")], [0, 100], "Ko‘tarish kuchi tezlik kvadratiga proporsional", "v, m/s", "F")),
        S("formula", "Ko‘tarish kuchini baholash", ["$v_1$ — qanot ustidagi, $v_2$ — ostidagi havo tezligi", "Havo zichligi $\\rho \\approx 1{,}3\\ \\text{kg/m}^3$", "Uchish uchun $F \\ge mg$"], "F = \\dfrac{\\rho (v_1^2 - v_2^2)}{2} \\cdot S", chart(["Qanot osti", "Qanot usti"], [101, 98], "kPa", "Qanot ustida bosim pastroq")),
        S("content", "Purkagich va karbyurator", ["Havo oqimi naycha uchida bosimni pasaytiradi", "Atmosfera bosimi suyuqlikni naychadan yuqoriga itaradi", "Atir purkagich, bo‘yoq pulverizatori, karbyurator shunday ishlaydi"], visual=scene("molecules", "Tez oqim suyuqlik tomchilarini ilashtirib ketadi")),
        S("content", "Venturi nayi va Pito nayi", ["Venturi nayi: toraygan joydagi bosim pasayishi orqali sarf o‘lchanadi", "Pito nayi: samolyot tezligini dinamik bosim orqali o‘lchaydi", "$v = \\sqrt{2\\Delta p/\\rho}$"], visual=plot([("(2*x/1.3)^0.5", "v(Δp), havo")], [0, 5000], "Bosim farqidan tezlik aniqlanadi", "Δp, Pa", "v, m/s")),
        S("content", "Magnus effekti", ["Aylanib uchayotgan to‘p bir tomonda havoni tezlatadi, ikkinchisida sekinlatadi", "Bosim farqi to‘pni yon tomonga og‘diradi", "Futboldagi «quruq barg» zarbasi, tennisdagi kesma zarba"], visual=scene("circular", "Aylanayotgan to‘p atrofida havo tezligi turlicha")),
        S("example", "Masala", ["Qanot yuzi $S = 50\\ \\text{m}^2$, $v_1 = 80$ m/s, $v_2 = 70$ m/s", "$\\Delta p = \\dfrac{1{,}3(6400 - 4900)}{2} = 975$ Pa", "$F = 975 \\cdot 50 \\approx 49$ kN"]),
        S("summary", "Xulosa", ["Ko‘tarish kuchi — bosimlar farqi natijasi", "Purkagich, karbyurator, Venturi va Pito naylari Bernulli qonuniga asoslangan", "Magnus effekti aylanayotgan to‘pni og‘diradi"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("$\\Delta p = 800$ Pa, $S = 40\\ \\text{m}^2$. Ko‘tarish kuchi?", "32 kN"), T("$v_1 = 60$ m/s, $v_2 = 50$ m/s, $\\rho = 1{,}3$. Bosim farqi?", "715 Pa"), T("Pito nayi $\\Delta p = 650$ Pa ko‘rsatdi. Tezlik? ($\\rho = 1{,}3$)", "≈ 31,6 m/s")]),
        B("find", "Yetishmayotganini toping", [T("$F = 60$ kN, $S = 30\\ \\text{m}^2$. $\\Delta p = ?$", "2 kPa"), T("Samolyot massasi 5 t. Gorizontal uchish uchun ko‘tarish kuchi?", "50 kN"), T("$\\Delta p = 1$ kPa, massa 4 t. Kamida qanday qanot yuzi kerak?", "40 m²")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Qanot ustida havo bosimi ostidagidan kichik.", True), TF("Purkagichda suyuqlikni nasos ko‘taradi.", False), TF("Tezlik 2 marta ortsa, ko‘tarish kuchi 4 marta ortadi.", True), TF("Magnus effekti aylanmayotgan to‘pda kuzatiladi.", False)]),
        B("life", "Hayotiy masalalar", [T("Poyga mashinasidagi antiqanot nima uchun kerak?", "Mashinani yo‘lga bosadi, tishlashishni oshiradi"), T("Metroda platforma chetidagi chiziqdan nega o‘tmaslik kerak?", "Poyezd yonida bosim pasayadi, odamni tortadi"), T("Mo‘ridan tutun shamolli kunda nega yaxshi tortiladi?", "Mo‘ri og‘zida havo tezligi katta, bosim past")]),
        B("match", "Juftini toping", [T("Samolyot qanoti", "Ko‘tarish kuchi"), T("Atir idishi", "Purkagich"), T("Samolyot tezligini o‘lchash", "Pito nayi"), T("Buralib uchgan to‘p", "Magnus effekti")]),
        B("create", "Mustaqil ijod", [T("Qog‘oz varag‘ini lab ostida ushlab, ustidan puflang. Nima kuzatdingiz va nega?", "Varaq ko‘tariladi: ustida bosim pasayadi")]),
    ],
    "cards": [C("Ko‘tarish kuchi manbai", "Bosimlar farqi"), C("$F$ formulasi", "$\\Delta p \\cdot S$"), C("Sarf o‘lchagich", "Venturi nayi"), C("Tezlik o‘lchagich", "Pito nayi"), C("Aylanuvchi to‘pning og‘ishi", "Magnus effekti"), C("Suyuqlikni sochuvchi asbob", "Purkagich"), C("Havo zichligi", "≈ 1,3 kg/m³"), C("Ko‘tarish kuchi tezlikka", "Kvadratik bog‘liq")],
    "terms": ["qanot", "samolyot", "purkagich", "bosim", "tezlik", "havo", "oqim", "karbyurator", "magnus", "aerodinamika"],
    "questions": QS(r"""
Samolyot qanotining ko‘tarish kuchi nimadan hosil bo‘ladi? | Qanot osti va ustidagi bosimlar farqidan | Dvigatel tortishidan | Og‘irlik kuchidan | Havo zichligining ortishidan
Qanot ustida havo tezligi ostidagiga nisbatan… | katta | kichik | teng | nolga teng
Qanot ustida bosim ostidagiga nisbatan… | kichik | katta | teng | ikki barobar katta
$\Delta p = 500$ Pa, $S = 20\ \text{m}^2$. Ko‘tarish kuchi? | 10 kN | 25 N | 520 N | 100 kN
Purkagich qaysi qonunga asoslangan? | Bernulli qonuniga | Arximed qonuniga | Guk qonuniga | Paskal qonuniga
Samolyot tezligini o‘lchovchi asbob? | Pito nayi | Barometr | Areometr | Dinamometr
Suyuqlik sarfini o‘lchovchi toraygan nay? | Venturi nayi | Pito nayi | Torrichelli nayi | Kapillyar
Aylanib uchayotgan to‘pning og‘ishi? | Magnus effekti | Doppler effekti | Rezonans | Difraksiya
Tezlik 3 marta ortsa, ko‘tarish kuchi… | 9 marta ortadi | 3 marta ortadi | o‘zgarmaydi | 6 marta ortadi
$v_1 = 100$ m/s, $v_2 = 90$ m/s, $\rho = 1{,}3\ \text{kg/m}^3$. Bosim farqi? | 1235 Pa | 6,5 Pa | 2470 Pa | 130 Pa
8 t samolyot gorizontal tekis uchmoqda. Ko‘tarish kuchi? ($g = 10$) | 80 kN | 8 kN | 800 kN | 0
Karbyuratorda yoqilg‘i nima hisobiga so‘riladi? | Tez havo oqimidagi past bosim hisobiga | Nasos hisobiga | Og‘irlik kuchi hisobiga | Isish hisobiga
Poyga mashinasidagi antiqanot… | mashinani yo‘lga bosadi | mashinani ko‘taradi | tormozlaydi | dvigatelni sovitadi
Pito nayi formulasi? | $v = \sqrt{2\Delta p/\rho}$ | $v = \Delta p/\rho$ | $v = \sqrt{2gh\rho}$ | $v = 2\Delta p\rho$
$\Delta p = 2600$ Pa, $\rho = 1{,}3\ \text{kg/m}^3$. Havo tezligi? | ≈ 63 m/s | 2000 m/s | ≈ 45 m/s | 4000 m/s
Tez o‘tayotgan poyezd yonidagi odam… | poyezd tomon tortiladi | poyezddan itariladi | hech narsa sezmaydi | yuqoriga ko‘tariladi
Kuchli shamolda tomning uchib ketish sababi? | Tom ustida bosim pasayadi | Tom ustida bosim ortadi | Tom og‘irlashadi | Havo zichligi ortadi
Samolyot baland tog‘li aerodromdan uchishi uchun nega uzunroq yo‘lak kerak? | Havo siyrak, ko‘tarish kuchi kichik | Havo zich | Og‘irlik kuchi katta | Dvigatel kuchliroq ishlaydi
Aerodinamika nimani o‘rganadi? | Gazlar harakati va jismlarning gazdagi harakatini | Suyuqliklar muvozanatini | Issiqlik hodisalarini | Tovush tarqalishini
Qanot yuzi 2 marta ortsa (boshqa shartlar o‘zgarmas), ko‘tarish kuchi… | 2 marta ortadi | 4 marta ortadi | o‘zgarmaydi | 2 marta kamayadi
Yonma-yon suzayotgan ikki kema orasida suv bosimi… | pasayadi | ortadi | o‘zgarmaydi | atmosfera bosimiga teng
Futbolda «quruq barg» zarbasi qaysi hodisaga asoslangan? | Magnus effektiga | Rezonansga | Inersiyaga | Vaznsizlikka
"""),
}

L["26"] = {
    "slides": [
        S("title", "Masalalar yechish", ["Fizika · 10-sinf", "Suyuqlik va gazlar harakatiga doir masalalar"]),
        S("formula", "Kerakli formulalar", ["Uzluksizlik: $S_1v_1 = S_2v_2$, sarf $Q = Sv$", "Bernulli: $p + \\dfrac{\\rho v^2}{2} + \\rho gh = \\text{const}$", "Torrichelli: $v = \\sqrt{2gh}$"], "\\Delta p = \\dfrac{\\rho (v_2^2 - v_1^2)}{2}"),
        S("example", "1-masala", ["Quvur diametri 10 sm dan 5 sm ga toraydi, $v_1 = 1$ m/s", "Yuz 4 marta kichraydi: $v_2 = 4$ m/s", "$\\Delta p = 500(16 - 1) = 7{,}5$ kPa"], visual=chart(["v₁", "v₂"], [1, 4], "m/s", "Diametr 2 marta kichraysa, tezlik 4 marta ortadi")),
        S("example", "2-masala", ["Bak balandligi 3,2 m, teshik tubida. Suv qanday tezlikda otiladi?", "$v = \\sqrt{2 \\cdot 10 \\cdot 3{,}2} = 8$ m/s", "Teshik yuzi $1\\ \\text{sm}^2$: sarf $Q = 8 \\cdot 10^{-4}\\ \\text{m}^3/\\text{s} = 0{,}8$ l/s"], visual=plot([("(20*x)^0.5", "v(h)")], [0, 4], "Suv sathi pasaygan sari oqim tezligi kamayadi", "h, m", "v, m/s")),
        S("example", "3-masala", ["Teshik yerdan 1,25 m balandda, suv sathi teshikdan 0,8 m yuqorida", "$v = \\sqrt{16} = 4$ m/s, tushish vaqti $t = \\sqrt{2 \\cdot 1{,}25/10} = 0{,}5$ s", "Oqim yerga $x = vt = 2$ m uzoqlikda tushadi"], visual=scene("projectile", "Teshikdan chiqqan oqim parabola bo‘ylab tushadi")),
        S("question", "O‘zingiz yeching", ["$S_1 = 12\\ \\text{sm}^2$, $v_1 = 0{,}5$ m/s, $S_2 = 3\\ \\text{sm}^2$. $v_2$ va bosim farqi (suv)?", "Qanot: $\\Delta p = 1{,}2$ kPa, $S = 25\\ \\text{m}^2$. Ko‘tarish kuchi?"], note="Javoblar: 2 m/s va 1875 Pa; 30 kN."),
        S("summary", "Xulosa", ["Avval uzluksizlik tenglamasidan tezlik topiladi", "Keyin Bernulli tenglamasidan bosim", "Birliklar: sm² ni m² ga aylantiring"]),
    ],
    "worksheet": [
        B("calc", "Uzluksizlik va sarf", [T("$S_1 = 6\\ \\text{sm}^2$, $v_1 = 2$ m/s, $S_2 = 4\\ \\text{sm}^2$. $v_2 = ?$", "3 m/s"), T("$S = 5\\ \\text{sm}^2$, $v = 4$ m/s. 10 s da oqqan suv hajmi?", "20 litr"), T("Kran 1 minutda 12 l suv beradi, $S = 1\\ \\text{sm}^2$. Tezlik?", "2 m/s")]),
        B("calc", "Bernulli va Torrichelli", [T("Suv, $v_1 = 2$ m/s, $v_2 = 6$ m/s. Bosim farqi?", "16 kPa"), T("$h = 0{,}45$ m. Oqib chiqish tezligi?", "3 m/s"), T("$\\Delta p = 1{,}5$ kPa, $v_1 = 1$ m/s, suv. $v_2 = ?$", "2 m/s")], "$\\rho = 1000\\ \\text{kg/m}^3$, $g = 10\\ \\text{m/s}^2$"),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("$1\\ \\text{sm}^2 = 10^{-4}\\ \\text{m}^2$.", True), TF("Diametr 2 marta kichraysa, tezlik 2 marta ortadi.", False), TF("Bak sathi pasaysa, oqim tezligi kamayadi.", True), TF("1 litr $= 10^{-3}\\ \\text{m}^3$.", True)]),
        B("life", "Hayotiy masalalar", [T("O‘t o‘chirish shlangi: $S_1 = 20\\ \\text{sm}^2$, $v_1 = 2$ m/s, uchlik $S_2 = 2\\ \\text{sm}^2$. Suv qanday tezlikda otiladi?", "20 m/s"), T("Shu oqim tik yuqoriga yo‘naltirilsa, qancha balandlikka yetadi?", "20 m"), T("Suv minorasi 20 m. Pastdagi krandan suv qanday tezlikda chiqadi (yo‘qotishlarsiz)?", "20 m/s")]),
        B("logic", "Mantiqiy savollar", [T("Nega qon tomiri toraygan joyda qon tezroq oqadi?", "Uzluksizlik tenglamasi: kesim kichik, tezlik katta"), T("Bakning qaysi balandligidagi teshikdan suv eng uzoqqa otiladi?", "O‘rta balandlikdagi teshikdan")]),
    ],
    "cards": [C("$1\\ \\text{sm}^2$", "$10^{-4}\\ \\text{m}^2$"), C("1 litr", "$10^{-3}\\ \\text{m}^3$"), C("Sarf", "$Q = Sv$"), C("Bosim farqi", "$\\rho(v_2^2 - v_1^2)/2$"), C("Oqib chiqish tezligi", "$\\sqrt{2gh}$"), C("Diametr 2 marta kichik", "Tezlik 4 marta katta"), C("Suv zichligi", "1000 kg/m³"), C("Fontan balandligi", "$v^2/(2g)$")],
    "terms": ["sarf", "bosim", "quvur", "oqim", "tezlik", "fontan", "kesim", "hajm", "litr", "masala"],
    "questions": QS(r"""
$S_1 = 10\ \text{sm}^2$, $v_1 = 2$ m/s, $S_2 = 5\ \text{sm}^2$. $v_2$? | 4 m/s | 1 m/s | 10 m/s | 2,5 m/s
Quvur diametri 3 marta kichraydi. Tezlik… | 9 marta ortadi | 3 marta ortadi | 6 marta ortadi | 3 marta kamayadi
$S = 2\ \text{sm}^2$, $v = 5$ m/s. Sarf? | 1 l/s | 10 l/s | 0,1 l/s | 2,5 l/s
Suv, $v_1 = 1$ m/s, $v_2 = 5$ m/s, gorizontal nay. Bosim farqi? | 12 kPa | 2 kPa | 24 kPa | 4 kPa
$h = 1{,}25$ m. Oqib chiqish tezligi? ($g = 10$) | 5 m/s | 25 m/s | 12,5 m/s | 2,5 m/s
Oqib chiqish tezligi 10 m/s. Suv balandligi? | 5 m | 10 m | 50 m | 1 m
1 minutda 30 l suv oqdi, $S = 5\ \text{sm}^2$. Tezlik? | 1 m/s | 6 m/s | 0,1 m/s | 60 m/s
$1\ \text{sm}^2$ necha $\text{m}^2$? | $10^{-4}$ | $10^{-2}$ | $10^{-6}$ | $10^{-3}$
1 litr necha $\text{m}^3$? | $10^{-3}$ | $10^{-2}$ | $10^{-6}$ | 1
Suv 8 m/s tezlik bilan tik yuqoriga otildi. Fontan balandligi? | 3,2 m | 6,4 m | 0,8 m | 32 m
Teshik yerdan 0,8 m balandda, suv 3 m/s tezlik bilan gorizontal chiqadi. Qancha uzoqqa tushadi? | 1,2 m | 2,4 m | 0,4 m | 3,8 m
Qanot: $\Delta p = 900$ Pa, $S = 30\ \text{m}^2$. Ko‘tarish kuchi? | 27 kN | 30 N | 2,7 kN | 270 kN
Suv, $\Delta p = 6$ kPa, $v_1 = 2$ m/s. $v_2$? | 4 m/s | 6 m/s | 8 m/s | 3,5 m/s
$Q = 0{,}02\ \text{m}^3/\text{s}$, $v = 4$ m/s. Quvur kesimi? | $50\ \text{sm}^2$ | $80\ \text{sm}^2$ | $5\ \text{sm}^2$ | $200\ \text{sm}^2$
Bakdagi suv balandligi 4 marta kamaydi. Oqib chiqish tezligi… | 2 marta kamayadi | 4 marta kamayadi | 16 marta kamayadi | o‘zgarmaydi
Gorizontal nayda keng qismdagi bosim tor qismdagidan… | katta | kichik | farq qilmaydi | ikki marta kichik
Suv 2 m/s tezlik bilan oqmoqda. Dinamik bosim? | 2 kPa | 1 kPa | 4 kPa | 20 kPa
200 l li bochka $S = 2\ \text{sm}^2$ shlangdan $v = 2$ m/s tezlikda to‘ldirilmoqda. Vaqt? | 500 s | 50 s | 200 s | 1000 s
Shlang uchligi kesimi 10 marta kichik. Suv tezligi uchlikda… | 10 marta katta | 10 marta kichik | 100 marta katta | bir xil
Havo ($\rho = 1{,}3$) 20 m/s tezlikda. Dinamik bosim? | 260 Pa | 26 Pa | 520 Pa | 13 Pa
Uzluksizlik tenglamasi qanday suyuqlik uchun yozilgan? | Siqilmas | Siqiluvchan | Faqat qovushqoq | Faqat gaz
Bernulli tenglamasidagi $\rho gh$ had nimani ifodalaydi? | Gidrostatik bosimni | Dinamik bosimni | Statik bosimni | Sarfni
"""),
}

if __name__ == "__main__":
    data = json.loads(FILE.read_text(encoding="utf-8"))
    data["lessons"].update(L)
    FILE.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print({k: len(v["questions"]) for k, v in L.items()})
