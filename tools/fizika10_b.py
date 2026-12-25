"""Hand-written materials for Fizika 10 (uz), lessons 11, 13, 14, 15, 18, 19."""
import json

from fizika10_a import B, C, FILE, S, T, TF, chart, plot, scene


def QS(block):
    out = []
    for line in block.strip().splitlines():
        p = [x.strip() for x in line.split(" | ")]
        assert len(p) == 5 and len(set(p[1:])) == 4, line
        out.append({"text": p[0], "options": p[1:], "answer": 0, "explanation": ""})
    return out


L = {}

L["11"] = {
    "slides": [
        S("title", "Masalalar yechish", ["Fizika · 10-sinf", "Qiya tekislikdagi harakat, bajarilgan ish va FIK ga doir masalalar"]),
        S("formula", "Eslab olamiz", ["Tezlanish: $a = g(\\sin\\alpha - \\mu\\cos\\alpha)$", "Tayanch reaksiyasi: $N = mg\\cos\\alpha$", "FIK: $\\eta = \\dfrac{mgh}{Fl}\\cdot 100\\%$"], "F = mg(\\sin\\alpha + \\mu\\cos\\alpha)", scene("incline", "Qiya tekislikdagi kuchlar")),
        S("example", "1-masala", ["Chana $30^\\circ$ li silliq qiyalikdan tinch holatdan sirpanadi, yo‘l 40 m", "$a = g\\sin 30^\\circ = 5\\ \\text{m/s}^2$", "$t = \\sqrt{2s/a} = 4$ s, $v = at = 20$ m/s"], visual=plot([("2.5*x^2", "s(t), m"), ("5*x", "v(t), m/s")], [0, 4], "Silliq qiyalikda yo‘l va tezlik", "t, s", "")),
        S("example", "2-masala", ["$m = 10$ kg, $\\alpha = 30^\\circ$, $\\mu = 0{,}2$. Tekis ko‘tarish kuchi?", "$F = mg(\\sin\\alpha + \\mu\\cos\\alpha) = 100(0{,}5 + 0{,}174)$", "Javob: $F \\approx 67$ N"], visual=chart(["mg·sin α", "Ishqalanish", "F"], [50, 17, 67], "N", "Tortish kuchi ikki qismdan iborat")),
        S("example", "3-masala", ["80 kg yuk $l = 5$ m, $h = 2$ m qiyalikdan 400 N kuch bilan ko‘tarildi", "$A_f = 1600$ J, $A_t = 2000$ J", "$\\eta = 80\\%$, ishqalanish kuchi $= (2000 - 1600)/5 = 80$ N"], visual=chart(["Foydali", "Yo‘qotish", "To‘liq"], [1600, 400, 2000], "J", "Ishning taqsimlanishi")),
        S("question", "O‘zingiz yeching", ["$45^\\circ$ li qiyalikda $\\mu = 0{,}2$. Sirpanish tezlanishi? ($\\sin 45^\\circ \\approx 0{,}7$)", "$\\eta = 75\\%$, $A_t = 1200$ J. Foydali ish?"], note="Javoblar: 5,6 m/s² va 900 J."),
        S("summary", "Xulosa", ["Og‘irlik kuchini ikki tashkil etuvchiga ajrating", "Ishqalanish $N = mg\\cos\\alpha$ orqali topiladi", "FIK doimo 100 % dan kichik"]),
    ],
    "worksheet": [
        B("calc", "Qiyalikdagi harakat", [T("Silliq $30^\\circ$ li qiyalik, yo‘l 10 m. Oxirgi tezlik?", "10 m/s"), T("$\\alpha = 30^\\circ$, $\\mu = 0{,}4$. Tezlanish? ($\\cos 30^\\circ \\approx 0{,}87$)", "$\\approx 1{,}5\\ \\text{m/s}^2$"), T("$m = 5$ kg, $\\alpha = 60^\\circ$. Tayanch reaksiyasi?", "25 N")], "$g = 10\\ \\text{m/s}^2$"),
        B("calc", "Ish va FIK", [T("$m = 60$ kg, $h = 3$ m. Foydali ish?", "1800 J"), T("$F = 250$ N, $l = 8$ m, $A_f = 1500$ J. FIK?", "75 %"), T("$\\eta = 80\\%$, $m = 40$ kg, $h = 2$ m. To‘liq ish?", "1000 J")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Silliq qiyalik pastidagi tezlik faqat balandlikka bog‘liq.", True), TF("Qiyalik uzunroq bo‘lsa, foydali ish ortadi.", False), TF("Ishqalanish ortsa, FIK kamayadi.", True), TF("Qiyalikda tayanch reaksiyasi ish bajaradi.", False)]),
        B("life", "Hayotiy masalalar", [T("Nogironlar aravachasi uchun pandus: $h = 0{,}5$ m, $l = 6$ m. 90 kg aravachani ishqalanishsiz ko‘tarish kuchi?", "75 N"), T("Yuk mashinasiga 120 kg bochka 4 m taxta orqali 1 m balandlikka 400 N kuch bilan chiqarildi. FIK?", "75 %"), T("Chang‘ichi 20 m balandlikdagi tepalikdan ishqalanishsiz tushdi. Pastdagi tezligi?", "20 m/s")]),
        B("logic", "Mantiqiy savollar", [T("Bir xil balandlikdagi tik va yotiq silliq qiyalikdan tushgan jismlarning pastdagi tezligi farq qiladimi?", "Yo‘q, bir xil; faqat vaqt farq qiladi"), T("Nima uchun vint ham qiya tekislik hisoblanadi?", "Uning rezbasi silindrga o‘ralgan qiya tekislik")]),
    ],
    "cards": [C("Silliq qiyalikda tezlanish", "$g\\sin\\alpha$"), C("Qiyalik pastidagi tezlik", "$\\sqrt{2gh}$"), C("FIK", "$mgh/(Fl)$"), C("Tekis ko‘tarish kuchi", "$mg(\\sin\\alpha+\\mu\\cos\\alpha)$"), C("Kuchdan yutuq", "$l/h$"), C("$\\cos 30^\\circ$", "≈ 0,87"), C("Yo‘qotilgan ish", "$A_t - A_f$"), C("Tekis sirpanish", "$\\mu = \\tan\\alpha$")],
    "terms": ["qiyalik", "pandus", "foydali", "tezlanish", "ishqalanish", "balandlik", "masala", "sinus", "kosinus", "joul"],
    "questions": QS(r"""
Silliq $30^\circ$ li qiyalikdan jism tinch holatdan 2 s sirpandi. Tezligi? ($g = 10$) | 10 m/s | 20 m/s | 5 m/s | 17 m/s
Silliq qiyalik balandligi 20 m. Pastdagi tezlik? | 20 m/s | 10 m/s | 40 m/s | 200 m/s
$\alpha = 30^\circ$, $\mu = 0{,}2$. Sirpanish tezlanishi? ($\cos 30^\circ \approx 0{,}87$) | ≈ 3,3 m/s² | 5 m/s² | ≈ 6,7 m/s² | 2 m/s²
6 kg jism $30^\circ$ li qiyalikda. Tayanch reaksiyasi? ($\cos 30^\circ \approx 0{,}87$) | ≈ 52 N | 30 N | 60 N | ≈ 35 N
100 kg yuk $l = 5$ m, $h = 1$ m silliq qiyalikdan tekis ko‘tariladi. Kuch? | 200 N | 500 N | 1000 N | 100 N
$A_f = 900$ J, $A_t = 1200$ J. FIK? | 75 % | 133 % | 25 % | 80 %
$\eta = 60\%$, $A_t = 2000$ J. Foydali ish? | 1200 J | 800 J | 3333 J | 1400 J
$\eta = 80\%$, $A_f = 1600$ J. Yo‘qotilgan ish? | 400 J | 320 J | 2000 J | 1280 J
50 kg yuk $l = 4$ m, $h = 1$ m qiyalikdan 200 N kuch bilan ko‘tarildi. FIK? | 62,5 % | 80 % | 50 % | 160 %
Shunday qiyalikda ($m = 50$ kg, $l = 4$ m, $h = 1$ m, $F = 200$ N) ishqalanish kuchi? | 75 N | 200 N | 125 N | 50 N
Jism $\alpha = 45^\circ$ da tekis sirpanadi. $\mu$? | 1 | 0,5 | 0,71 | 0
Jism qiyalik bo‘ylab yuqoriga otildi. Ishqalanish kuchi qayerga yo‘nalgan? | Qiyalik bo‘ylab pastga | Qiyalik bo‘ylab yuqoriga | Tik pastga | Sirtga tik
Silliq qiyalikda tezlanish 5 m/s². 4 s da bosilgan yo‘l (boshida tinch)? | 40 m | 20 m | 80 m | 10 m
Qiyalik burchagi 2 marta kichraytirilsa, silliq qiyalik pastidagi tezlik (balandlik o‘zgarmas)… | o‘zgarmaydi | 2 marta kamayadi | 2 marta ortadi | $\sqrt{2}$ marta kamayadi
Kuchdan 5 marta yutuq beruvchi silliq qiyalik balandligi 1 m. Uzunligi? | 5 m | 0,2 m | 6 m | 25 m
2 kg jism $30^\circ$ li qiyalikda tinch turibdi. Tinchlikdagi ishqalanish kuchi? | 10 N | 20 N | 17,4 N | 0
40 kg yukni 2 m balandlikka FIK 80 % bo‘lgan qiyalik orqali ko‘tarishda to‘liq ish? | 1000 J | 800 J | 640 J | 1600 J
FIK ni topish uchun qaysi kattaliklarni o‘lchash kerak? | $m$, $h$, $F$, $l$ | faqat $m$ va $h$ | faqat $F$ va $l$ | $\mu$ va $g$
Silliq $30^\circ$ li qiyalik bo‘ylab 10 m/s tezlik bilan yuqoriga otilgan jism qancha yo‘l bosib to‘xtaydi? | 10 m | 5 m | 20 m | 100 m
Qiyalikda $mg\sin\alpha < \mu mg\cos\alpha$ bo‘lsa, tinch qo‘yilgan jism… | tinch qoladi | pastga tezlanadi | yuqoriga harakatlanadi | tekis sirpanadi
$\alpha = 30^\circ$, $\mu = 0{,}2$ qiyalikning FIK? ($\cos 30^\circ \approx 0{,}87$) | ≈ 74 % | 80 % | 50 % | ≈ 87 %
Vint, pona va pandus qaysi oddiy mexanizm turiga kiradi? | Qiya tekislik | Richag | Blok | Chig‘ir
"""),
}

L["13"] = {
    "slides": [
        S("title", "Massa markazi. Muvozanat turlari. Kuch momenti", ["Fizika · 10-sinf", "Nima uchun qo‘g‘irchoq «Vanka-vstanka» yiqilmaydi?"]),
        S("content", "Massa markazi", ["Jismning butun massasi to‘plangan deb hisoblash mumkin bo‘lgan nuqta", "Bir jinsli simmetrik jismlarda geometrik markazda joylashgan", "Ikki jism uchun: $x_c = \\dfrac{m_1x_1 + m_2x_2}{m_1 + m_2}$"], visual=chart(["x₁ (2 kg)", "x_c", "x₂ (6 kg)"], [0, 3, 4], "m", "Massa markazi og‘irroq jismga yaqinroq")),
        S("formula", "Kuch momenti", ["Kuchning aylantiruvchi ta’sirini ifodalaydi", "$d$ — kuch yelkasi: aylanish o‘qidan kuch ta’sir chizig‘igacha eng qisqa masofa", "Birligi: N·m"], "M = F \\cdot d", plot([("20/x", "F(d), M = 20 N·m")], [0.2, 2], "Yelka uzun bo‘lsa, shu momentni kichik kuch hosil qiladi", "d, m", "F, N")),
        S("content", "Muvozanat shartlari", ["1-shart: kuchlarning vektor yig‘indisi nolga teng", "2-shart: kuch momentlarining yig‘indisi nolga teng", "Soat strelkasi bo‘yicha va unga qarshi momentlar teng: $M_1 = M_2$"], visual=scene("vectors", "Kuchlar muvozanatlashganda teng ta’sir etuvchi nol")),
        S("content", "Muvozanat turlari", ["Turg‘un: jism chetlatilsa, qaytib keladi; massa markazi eng pastda", "Turg‘unmas: chetlatilsa, uzoqlashadi; massa markazi eng yuqorida", "Farqsiz: har qanday holatda muvozanatda (tekislikdagi shar)"], visual=plot([("x^2", "turg‘un: chuqurlik"), ("-x^2", "turg‘unmas: do‘nglik")], [-2, 2], "Potensial energiya shakli muvozanat turini belgilaydi", "x", "E")),
        S("example", "Masala", ["Richagning chap yelkasi 0,4 m, unga 30 N yuk osilgan", "O‘ng yelka 0,6 m. Muvozanat uchun kuch?", "$F_2 = \\dfrac{F_1 d_1}{d_2} = \\dfrac{30\\cdot 0{,}4}{0{,}6} = 20$ N"]),
        S("content", "Tayanch yuzali jismlar", ["Massa markazidan o‘tgan tik chiziq tayanch yuzasidan chiqmasa, jism ag‘darilmaydi", "Tayanch yuzasi keng va massa markazi past bo‘lsa, turg‘unlik katta", "Poyga mashinalari shuning uchun past va keng"]),
        S("summary", "Xulosa", ["$M = Fd$ — kuch momenti", "Muvozanat: $\\sum\\vec F = 0$ va $\\sum M = 0$", "Turg‘un, turg‘unmas va farqsiz muvozanat"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("$F = 15$ N, $d = 0{,}4$ m. Kuch momenti?", "6 N·m"), T("$M = 12$ N·m, $d = 0{,}3$ m. Kuch?", "40 N"), T("2 kg ($x = 0$) va 3 kg ($x = 5$ m) jismlarning massa markazi?", "$x_c = 3$ m")]),
        B("find", "Yetishmayotganini toping", [T("$F_1 = 60$ N, $d_1 = 0{,}2$ m, $d_2 = 0{,}8$ m. $F_2 = ?$", "15 N"), T("$F_1 = 10$ N, $d_1 = 0{,}9$ m, $F_2 = 30$ N. $d_2 = ?$", "0,3 m"), T("$M = 50$ N·m, $F = 100$ N. $d = ?$", "0,5 m")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Kuch yelkasi ortsa, kuch momenti ortadi.", True), TF("Massa markazi har doim jism ichida joylashgan.", False), TF("Turg‘un muvozanatda massa markazi eng past holatda.", True), TF("Aylanish o‘qidan o‘tuvchi kuchning momenti maksimal.", False)]),
        B("life", "Hayotiy masalalar", [T("Eshik dastasi nega oshiq-moshiqdan eng uzoqda o‘rnatiladi?", "Yelka uzun, kichik kuch yetarli"), T("Arg‘imchoqda 30 kg bola o‘qdan 2 m, otasi 80 kg. Ota qayerga o‘tirishi kerak?", "0,75 m masofaga"), T("Gayka kalitining dastasi 0,25 m, kuch 80 N. Moment?", "20 N·m")]),
        B("draw", "Chizing", [T("Turg‘un, turg‘unmas va farqsiz muvozanatdagi sharni chizing (chuqurlikda, do‘nglikda, tekislikda).", "")]),
        B("match", "Juftini toping", [T("Chuqurlikdagi shar", "Turg‘un muvozanat"), T("Do‘nglik ustidagi shar", "Turg‘unmas muvozanat"), T("Tekis stoldagi shar", "Farqsiz muvozanat"), T("$M = Fd$", "Kuch momenti")]),
    ],
    "cards": [C("Kuch momenti", "$M = Fd$"), C("Moment birligi", "N·m"), C("O‘qdan kuch chizig‘igacha masofa", "Kuch yelkasi"), C("Chetlatilsa qaytadi", "Turg‘un muvozanat"), C("Chetlatilsa uzoqlashadi", "Turg‘unmas muvozanat"), C("Tekislikdagi shar", "Farqsiz muvozanat"), C("Momentlar qoidasi", "$F_1d_1 = F_2d_2$"), C("Halqaning massa markazi", "Markazida, jismdan tashqarida")],
    "terms": ["moment", "yelka", "muvozanat", "markaz", "massa", "richag", "tayanch", "aylanish", "kuch", "tarozi"],
    "questions": QS(r"""
Kuch momenti formulasi? | $M = Fd$ | $M = F/d$ | $M = md$ | $M = Fv$
Kuch momentining birligi? | N·m | N/m | J/s | kg·m
Kuch yelkasi nima? | Aylanish o‘qidan kuch ta’sir chizig‘igacha eng qisqa masofa | Kuch qo‘yilgan nuqtadan jism uchigacha masofa | Jism uzunligi | Kuch moduli
$F = 20$ N, $d = 0{,}5$ m. Moment? | 10 N·m | 40 N·m | 20,5 N·m | 2,5 N·m
$M = 30$ N·m, $F = 60$ N. Yelka? | 0,5 m | 2 m | 1800 m | 0,2 m
Richag muvozanatda: $F_1 = 40$ N, $d_1 = 0{,}3$ m, $d_2 = 0{,}6$ m. $F_2$? | 20 N | 80 N | 12 N | 24 N
Chetlatilganda jism dastlabki holatiga qaytsa, bu qanday muvozanat? | Turg‘un | Turg‘unmas | Farqsiz | Dinamik
Do‘nglik ustidagi shar qanday muvozanatda? | Turg‘unmas | Turg‘un | Farqsiz | Muvozanatda emas
Gorizontal tekislikdagi shar qanday muvozanatda? | Farqsiz | Turg‘un | Turg‘unmas | Muvozanatda emas
Bir jinsli sterjenning massa markazi qayerda? | O‘rtasida | Bir uchida | Uchdan bir qismida | Sterjendan tashqarida
1 kg ($x = 0$) va 3 kg ($x = 4$ m) jismlarning massa markazi? | 3 m | 1 m | 2 m | 4 m
Muvozanatning ikkinchi sharti? | Momentlar yig‘indisi nolga teng | Kuchlar yig‘indisi nolga teng | Tezlik nolga teng | Massa o‘zgarmas
Aylanish o‘qidan o‘tuvchi kuchning momenti? | Nolga teng | Maksimal | $F$ ga teng | Manfiy
Turg‘unlikni oshirish uchun nima qilinadi? | Tayanch yuzasi kengaytiriladi, massa markazi pasaytiriladi | Massa markazi ko‘tariladi | Tayanch yuzasi kichraytiriladi | Massa kamaytiriladi
Jism ag‘darilmasligi uchun massa markazidan o‘tgan tik chiziq… | tayanch yuzasi ichidan o‘tishi kerak | tayanch yuzasidan tashqarida bo‘lishi kerak | gorizontal bo‘lishi kerak | jismdan chiqib ketishi kerak
Arg‘imchoqda 40 kg bola o‘qdan 1,5 m da. 60 kg bola qayerga o‘tirsa muvozanat bo‘ladi? | 1 m | 2,25 m | 1,5 m | 0,5 m
Yelka 3 marta uzaytirilsa, shu kuchning momenti… | 3 marta ortadi | 3 marta kamayadi | 9 marta ortadi | o‘zgarmaydi
Halqaning massa markazi qayerda? | Halqa markazida | Halqa chetida | Halqa ustida | Aniqlab bo‘lmaydi
Bir jinsli uchburchak plastinaning massa markazi? | Medianalar kesishgan nuqtada | Balandliklar asosida | Eng katta burchak uchida | Tomon o‘rtasida
2 m uzunlikdagi 10 kg bir jinsli to‘sin bir uchidan oshiq-moshiqqa mahkamlangan. Og‘irlik kuchining o‘qqa nisbatan momenti? ($g = 10$) | 100 N·m | 200 N·m | 20 N·m | 50 N·m
Turg‘un muvozanatda potensial energiya… | minimal | maksimal | nolga teng | o‘zgarmas
Kanatda yuruvchi nega uzun tayoq ushlaydi? | Muvozanatni saqlashni osonlashtirish uchun | Og‘irligini kamaytirish uchun | Tezroq yurish uchun | Kanatni taranglash uchun
"""),
}

L["14"] = {
    "slides": [
        S("title", "Momentlar qoidasiga asoslangan oddiy mexanizmlar", ["Fizika · 10-sinf", "«Menga tayanch nuqtasi bering, Yerni ko‘taraman» — Arximed"]),
        S("content", "Richag", ["Qo‘zg‘almas tayanch atrofida aylana oladigan qattiq jism", "Muvozanat sharti: $F_1 d_1 = F_2 d_2$", "Kuchdan yutuq: $\\dfrac{F_2}{F_1} = \\dfrac{d_1}{d_2}$"], visual=plot([("600/x", "F(d₁), yuk 600 N, d₂ = 1 m")], [1, 10], "Yelka uzaygan sari kerakli kuch kamayadi", "d₁, m", "F, N")),
        S("content", "Bloklar", ["Qo‘zg‘almas blok: kuchdan yutuq bermaydi, yo‘nalishni o‘zgartiradi", "Qo‘zg‘aluvchan blok: kuchdan 2 marta yutuq, yo‘ldan 2 marta yutqiziq", "Polispast: $n$ ta qo‘zg‘aluvchan blok kuchdan $2n$ marta yutuq beradi"], visual=chart(["Qo‘zg‘almas", "Qo‘zg‘aluvchan", "Polispast (2)"], [400, 200, 100], "N", "400 N yukni ko‘tarish uchun kerakli kuch")),
        S("content", "Chig‘ir va tishli uzatma", ["Chig‘ir: dasta radiusi $R$, val radiusi $r$", "$F \\cdot R = P \\cdot r$, yutuq $R/r$", "Velosiped pedali, quduq chig‘iri, rul shu qoidada ishlaydi"], visual=scene("circular", "Katta radiusdagi kichik kuch kichik radiusda katta kuch beradi")),
        S("formula", "Oltin qoida va FIK", ["Kuchdan necha marta yutsak, yo‘ldan shuncha yutqazamiz", "Ishdan yutuq yo‘q: $F_1 s_1 = F_2 s_2$", "Real mexanizmda $\\eta = \\dfrac{A_f}{A_t} < 100\\%$"], "\\dfrac{F_2}{F_1} = \\dfrac{s_1}{s_2}"),
        S("example", "Masala", ["Lom yordamida 1200 N toshni ko‘tarish kerak. Qisqa yelka 0,2 m, uzun yelka 1,2 m", "$F = \\dfrac{1200 \\cdot 0{,}2}{1{,}2} = 200$ N", "Kuchdan 6 marta yutuq"]),
        S("question", "Atrofga qarang", ["Qaychi, ombur, tarozi, eshik, belkurak — qaysi biri richag?", "Tanamizdagi richaglarga misol keltiring"], note="Hammasi richag; bilak, jag‘, oyoq panjasi."),
        S("summary", "Xulosa", ["Richag: $F_1d_1 = F_2d_2$", "Qo‘zg‘aluvchan blok 2 marta yutuq beradi", "Hech bir mexanizm ishdan yutuq bermaydi"]),
    ],
    "worksheet": [
        B("calc", "Richag", [T("$F_1 = 300$ N, $d_1 = 0{,}1$ m, $d_2 = 0{,}5$ m. $F_2 = ?$", "60 N"), T("Yelkalar 0,2 m va 1 m. Kuchdan yutuq?", "5 marta"), T("500 N yukni 100 N kuch bilan ko‘tarish uchun yelkalar nisbati?", "1 : 5")]),
        B("calc", "Bloklar va chig‘ir", [T("Qo‘zg‘aluvchan blok bilan 600 N yukni ko‘tarish kuchi (blok vaznsiz)?", "300 N"), T("Yukni 3 m ko‘tarish uchun qo‘zg‘aluvchan blokda arqon qancha tortiladi?", "6 m"), T("Chig‘ir: $R = 0{,}4$ m, $r = 0{,}1$ m, yuk 200 N. Kuch?", "50 N")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Qo‘zg‘almas blok kuchdan 2 marta yutuq beradi.", False), TF("Richag ishdan yutuq bermaydi.", True), TF("Qaychi — richagga misol.", True), TF("Qo‘zg‘aluvchan blokda yo‘ldan 2 marta yutamiz.", False)]),
        B("life", "Hayotiy masalalar", [T("Qo‘l aravachasi: yuk 600 N, o‘qdan 0,3 m; dasta o‘qdan 1,2 m. Ko‘tarish kuchi?", "150 N"), T("Quduq chig‘iri: dasta 0,5 m, val 0,1 m, chelak 120 N. Kuch?", "24 N"), T("Qo‘zg‘aluvchan blok bilan 400 N yuk 220 N kuch bilan ko‘tarildi. FIK?", "≈ 91 %")]),
        B("match", "Juftini toping", [T("Qaychi", "Richag"), T("Bayroq ustuni tepasidagi g‘ildirak", "Qo‘zg‘almas blok"), T("Ko‘tarma kran ilgagi", "Qo‘zg‘aluvchan blok"), T("Quduq dastasi", "Chig‘ir")]),
        B("create", "Mustaqil ijod", [T("Uyingizdan uchta oddiy mexanizm toping va qaysi turga kirishini yozing.", "")]),
    ],
    "cards": [C("Richag muvozanati", "$F_1d_1 = F_2d_2$"), C("Qo‘zg‘almas blok", "Yo‘nalishni o‘zgartiradi"), C("Qo‘zg‘aluvchan blok yutug‘i", "2 marta"), C("Chig‘ir yutug‘i", "$R/r$"), C("Oltin qoida", "Ishdan yutuq yo‘q"), C("Bloklar tizimi", "Polispast"), C("Richagning tayanch nuqtasi atrofida", "Aylanadi"), C("Kuchdan yutuq", "Yo‘ldan yutqiziq")],
    "terms": ["richag", "blok", "polispast", "mexanizm", "yelka", "tayanch", "yutuq", "arqon", "moment", "qaychi"],
    "questions": QS(r"""
Richagning muvozanat sharti? | $F_1d_1 = F_2d_2$ | $F_1/d_1 = F_2/d_2$ | $F_1 + d_1 = F_2 + d_2$ | $F_1 = F_2$
Qo‘zg‘almas blok nimadan yutuq beradi? | Hech nimadan, faqat kuch yo‘nalishini o‘zgartiradi | Kuchdan 2 marta | Yo‘ldan 2 marta | Ishdan
Qo‘zg‘aluvchan blok kuchdan necha marta yutuq beradi? | 2 marta | 4 marta | 1 marta | 3 marta
Richag yelkalari 0,5 m va 2 m. Kuchdan yutuq? | 4 marta | 2,5 marta | 1 marta | 0,25 marta
$F_1 = 200$ N, $d_1 = 0{,}3$ m, $d_2 = 1{,}5$ m. $F_2$? | 40 N | 1000 N | 90 N | 60 N
Qo‘zg‘aluvchan blok bilan 500 N yukni ko‘tarish uchun kuch (ishqalanishsiz, blok vaznsiz)? | 250 N | 500 N | 1000 N | 125 N
Qo‘zg‘aluvchan blokda yuk 2 m ko‘tarildi. Arqonning erkin uchi qancha siljiydi? | 4 m | 2 m | 1 m | 8 m
Mexanikaning oltin qoidasi? | Kuchdan necha marta yutilsa, yo‘ldan shuncha yutqiziladi | Kuch doimo saqlanadi | FIK 100 % | Yo‘l doimo saqlanadi
Chig‘ir: $R = 0{,}6$ m, $r = 0{,}15$ m. Kuchdan yutuq? | 4 marta | 0,25 marta | 9 marta | 0,75 marta
«Menga tayanch nuqtasi bering, Yerni ko‘taraman» so‘zlari kimga tegishli? | Arximed | Nyuton | Galiley | Paskal
Qaysi biri richag emas? | Pandus | Qaychi | Ombur | Pallali tarozi
Ikki qo‘zg‘aluvchan blokli polispast kuchdan necha marta yutuq beradi? | 4 marta | 2 marta | 8 marta | 3 marta
Richag bilan 900 N yuk 0,1 m ko‘tarildi, kuch qo‘yilgan uchi 0,6 m tushdi. Kuch (ishqalanishsiz)? | 150 N | 5400 N | 90 N | 540 N
Qo‘zg‘aluvchan blok bilan 300 N yuk 180 N kuch bilan ko‘tarildi. FIK? | ≈ 83 % | 60 % | 120 % | 50 %
Pallali tarozi qanday richag? | Teng yelkali | Uzun yelkali | Bir yelkali | Richag emas
Velosiped pedali va tishli g‘ildiragi qaysi mexanizm? | Chig‘ir | Qiya tekislik | Qo‘zg‘almas blok | Pona
Oddiy mexanizmlarning real FIK i… | 100 % dan kichik | 100 % ga teng | 100 % dan katta | nolga teng
Blok og‘irligi 20 N bo‘lgan qo‘zg‘aluvchan blok bilan 380 N yukni ko‘tarish kuchi? | 200 N | 190 N | 400 N | 180 N
Eshikni oshiq-moshiq yonidan itarish nega qiyin? | Kuch yelkasi kichik | Eshik og‘irlashadi | Ishqalanish ortadi | Kuch yo‘qoladi
Inson bilagi qanday mexanizm? | Richag | Blok | Chig‘ir | Qiya tekislik
Richag bilan 60 J foydali ish bajarildi, to‘liq ish 75 J. FIK? | 80 % | 125 % | 15 % | 45 %
Kuchdan 3 marta yutuq beruvchi richagda yuk 5 sm ko‘tarilishi uchun kuch qo‘yilgan uchi qancha siljiydi? | 15 sm | 5 sm | 1,7 sm | 8 sm
"""),
}

L["15"] = {
    "slides": [
        S("title", "Masalalar yechish", ["Fizika · 10-sinf", "Kuch momenti, muvozanat va oddiy mexanizmlarga doir masalalar"]),
        S("formula", "Eslab olamiz", ["Kuch momenti: $M = Fd$", "Momentlar qoidasi: $F_1d_1 = F_2d_2$", "Massa markazi: $x_c = \\dfrac{m_1x_1 + m_2x_2}{m_1 + m_2}$"], "\\sum M = 0, \\quad \\sum \\vec{F} = 0"),
        S("example", "1-masala: to‘sin", ["4 m uzunlikdagi yengil to‘sin uchlaridan tayanchlarga qo‘yilgan, chap uchidan 1 m da 800 N yuk", "O‘ng tayanch: $N_2 \\cdot 4 = 800 \\cdot 1 \\Rightarrow N_2 = 200$ N", "Chap tayanch: $N_1 = 800 - 200 = 600$ N"], visual=chart(["Chap tayanch", "O‘ng tayanch", "Yuk"], [600, 200, 800], "N", "Yuk yaqin turgan tayanchga ko‘proq kuch tushadi")),
        S("example", "2-masala: richag", ["Richag uzunligi 1,5 m, uchlariga 20 N va 40 N yuklar osilgan", "$20 \\cdot x = 40 \\cdot (1{,}5 - x)$", "$x = 1$ m: tayanch yengil yukdan 1 m masofada"], visual=plot([("20*x", "chap moment"), ("40*(1.5-x)", "o‘ng moment")], [0, 1.5], "Chiziqlar kesishgan nuqta tayanch o‘rnini beradi", "x, m", "M, N·m")),
        S("example", "3-masala: blok", ["Qo‘zg‘aluvchan blok (og‘irligi 40 N) bilan 360 N yuk ko‘tarilmoqda", "$F = (360 + 40)/2 = 200$ N", "$\\eta = \\dfrac{360 \\cdot h}{200 \\cdot 2h} = 90\\%$"]),
        S("question", "O‘zingiz yeching", ["Arg‘imchoq: 25 kg bola o‘qdan 2 m da, 50 kg bola qayerda o‘tirishi kerak?", "Chig‘ir $R = 0{,}5$ m, $r = 0{,}1$ m. 300 N yukni ko‘tarish kuchi?"], note="Javoblar: 1 m; 60 N."),
        S("summary", "Xulosa", ["Aylanish o‘qini qulay tanlang: noma’lum kuch o‘qdan o‘tsin", "Momentlar tenglamasi + kuchlar tenglamasi", "Mexanizm og‘irligi va ishqalanish FIK ni kamaytiradi"]),
    ],
    "worksheet": [
        B("calc", "Momentlar", [T("$F = 50$ N, $d = 0{,}6$ m. $M = ?$", "30 N·m"), T("Richag: 80 N kuch 0,5 m da. 0,2 m dagi kuch?", "200 N"), T("3 kg ($x = 1$ m) va 1 kg ($x = 5$ m). Massa markazi?", "2 m")]),
        B("calc", "To‘sin va tayanchlar", [T("6 m yengil to‘sin o‘rtasida 900 N yuk. Har bir tayanchga tushadigan kuch?", "450 N"), T("Shu to‘sinda yuk chap uchdan 2 m da. O‘ng tayanch kuchi?", "300 N"), T("5 m bir jinsli 200 N to‘sin bir uchidan ko‘tarilmoqda. Ko‘tarish kuchi?", "100 N")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Yuk tayanchga yaqin bo‘lsa, o‘sha tayanchga ko‘proq kuch tushadi.", True), TF("Muvozanatda faqat kuchlar yig‘indisi nolga teng bo‘lishi yetarli.", False), TF("Blok og‘irligi FIK ni kamaytiradi.", True), TF("Richag yelkalari teng bo‘lsa, kuchdan 2 marta yutamiz.", False)]),
        B("life", "Hayotiy masalalar", [T("Ikki kishi 3 m uzunlikdagi xodada 600 N yuk ko‘tarmoqda, yuk birinchi kishidan 1 m da. Har biriga tushadigan kuch?", "400 N va 200 N"), T("Belkurak: qo‘llar orasi 0,5 m, tuproq (50 N) pastki qo‘ldan 0,25 m narida. Yuqori qo‘l kuchi?", "25 N"), T("Kran strelasida 2 t yuk o‘qdan 10 m da. 5 m dagi posangi massasi?", "4 t")]),
        B("logic", "Mantiqiy savollar", [T("Nima uchun yuk mashinasi baland ortilganda burilishda ag‘darilishi mumkin?", "Massa markazi ko‘tariladi, turg‘unlik kamayadi"), T("Qo‘zg‘almas va qo‘zg‘aluvchan blokni birga ishlatishdan maqsad?", "Kuchdan yutish va qulay yo‘nalishda tortish")]),
    ],
    "cards": [C("Momentlar qoidasi", "$F_1d_1 = F_2d_2$"), C("O‘rtadagi yuk", "Tayanchlarga teng bo‘linadi"), C("Posangi", "Muvozanatlovchi yuk"), C("Blokli FIK", "$P/(2F)$"), C("Massa markazi", "$\\dfrac{m_1x_1+m_2x_2}{m_1+m_2}$"), C("Muvozanat shartlari soni", "Ikkita"), C("Moment birligi", "N·m"), C("Chig‘ir qoidasi", "$FR = Pr$")],
    "terms": ["moment", "richag", "tayanch", "muvozanat", "blok", "posangi", "yelka", "masala", "kran", "markaz"],
    "questions": QS(r"""
$F = 25$ N, $d = 0{,}8$ m. Kuch momenti? | 20 N·m | 31 N·m | 25,8 N·m | 3,2 N·m
Richag: 120 N kuch 0,3 m yelkada. 0,9 m yelkadagi muvozanatlovchi kuch? | 40 N | 360 N | 108 N | 30 N
4 m yengil to‘sin o‘rtasida 1000 N yuk. Bir tayanchga tushadigan kuch? | 500 N | 1000 N | 250 N | 2000 N
5 m yengil to‘sinda yuk 500 N chap uchdan 1 m da. O‘ng tayanch kuchi? | 100 N | 400 N | 250 N | 500 N
Shu holda (5 m to‘sin, 500 N yuk chap uchdan 1 m da) chap tayanch kuchi? | 400 N | 100 N | 250 N | 500 N
2 kg ($x = 0$) va 2 kg ($x = 6$ m). Massa markazi? | 3 m | 6 m | 0 | 2 m
4 kg ($x = 0$) va 1 kg ($x = 10$ m). Massa markazi? | 2 m | 5 m | 8 m | 2,5 m
Arg‘imchoq: 20 kg bola 3 m da. 60 kg kattalar qayerda o‘tirishi kerak? | 1 m | 9 m | 3 m | 0,5 m
Qo‘zg‘aluvchan blok (20 N) bilan 180 N yukni ko‘tarish kuchi? | 100 N | 90 N | 200 N | 80 N
Yuqoridagi blokning FIK ($P = 180$ N, $F = 100$ N)? | 90 % | 180 % | 55 % | 80 %
Chig‘ir: $R = 0{,}5$ m, $r = 0{,}1$ m, yuk 400 N. Kuch? | 80 N | 2000 N | 40 N | 200 N
3 m bir jinsli 300 N to‘sin bir uchidan ko‘tarilmoqda. Kuch? | 150 N | 300 N | 100 N | 900 N
Momentlar tenglamasida o‘qni qayerdan tanlash qulay? | Noma’lum kuch qo‘yilgan nuqtadan | Faqat massa markazidan | Faqat jism uchidan | Farqi yo‘q, natija o‘zgaradi
Kuchdan 4 marta yutuq beradigan richagda 800 N yukni ko‘tarish kuchi? | 200 N | 3200 N | 400 N | 804 N
Richagda 150 N kuch 0,8 m yo‘l bosib, 500 N yukni 0,2 m ko‘tardi. FIK? | ≈ 83 % | 120 % | 30 % | 60 %
Kran: 3 t yuk 8 m da. 6 m dagi posangi massasi? | 4 t | 2,25 t | 3 t | 24 t
Massa markazi pasaysa, jism turg‘unligi… | ortadi | kamayadi | o‘zgarmaydi | yo‘qoladi
Uch kuch momenti: +12 N·m, −5 N·m va −7 N·m. Jism… | muvozanatda | soat strelkasi bo‘yicha aylanadi | soat strelkasiga qarshi aylanadi | ilgarilanma tezlanadi
Ombur dastasi 12 sm, jag‘i 2 sm. 30 N siqish kuchi jag‘da qancha kuch beradi? | 180 N | 5 N | 60 N | 360 N
Yengil sterjen uchlariga 10 N va 30 N yuklar osilgan, uzunlik 2 m. Tayanch 10 N yukdan qancha masofada? | 1,5 m | 0,5 m | 1 m | 0,67 m
Polispast kuchdan 6 marta yutuq beradi. Yukni 1 m ko‘tarish uchun arqon qancha tortiladi? | 6 m | 1 m | 3 m | 12 m
1200 N yuk kuchdan 4 marta yutuq beruvchi mexanizm bilan 400 N kuch sarflab ko‘tarildi. FIK? | 75 % | 100 % | 33 % | 133 %
"""),
}

L["18"] = {
    "slides": [
        S("title", "Mexanik tebranishlar", ["Fizika · 10-sinf", "Arg‘imchoq, soat mayatnigi, gitara tori — ularni nima birlashtiradi?"]),
        S("content", "Tebranish nima?", ["Vaqt o‘tishi bilan takrorlanuvchi harakat", "Erkin tebranish: tizim muvozanatdan chiqarilgach o‘z holicha tebranadi", "Majburiy tebranish: tashqi davriy kuch ta’sirida"], visual=scene("pendulum", "Mayatnik muvozanat holati atrofida tebranadi")),
        S("content", "Tebranish kattaliklari", ["Amplituda $A$ — muvozanatdan eng katta chetlanish", "Davr $T$ — bitta to‘liq tebranish vaqti", "Chastota $\\nu = 1/T$ (Hz), siklik chastota $\\omega = 2\\pi\\nu$"], visual=plot([("2*sin(x)", "A = 2"), ("sin(2*x)", "chastota 2 marta katta")], [0, 12.57], "Amplituda va chastota grafikda", "t", "x")),
        S("formula", "Garmonik tebranish tenglamasi", ["Chetlanish sinus yoki kosinus qonuni bo‘yicha o‘zgaradi", "$\\omega t + \\varphi_0$ — tebranish fazasi", "Tezlik amplitudasi $A\\omega$, tezlanish amplitudasi $A\\omega^2$"], "x = A\\cos(\\omega t + \\varphi_0)", scene("unitcircle", "Aylana bo‘ylab tekis harakat proyeksiyasi garmonik tebranish beradi")),
        S("content", "Chetlanish, tezlik, tezlanish", ["Chetda: chetlanish va tezlanish maksimal, tezlik nol", "Muvozanat nuqtasida: tezlik maksimal, tezlanish nol", "Tezlanish doimo muvozanat holatiga yo‘nalgan: $a = -\\omega^2 x$"], visual=plot([("cos(x)", "x(t)"), ("-sin(x)", "v(t)"), ("-cos(x)", "a(t)")], [0, 12.57], "Uchta kattalik fazalari bilan farq qiladi", "t", "")),
        S("content", "Energiya va so‘nish", ["Kinetik va potensial energiya bir-biriga aylanadi", "To‘liq energiya $E \\sim A^2$", "Ishqalanish tufayli tebranish so‘nadi"], visual=plot([("exp(-0.2*x)*cos(3*x)", "so‘nuvchi tebranish")], [0, 15], "Amplituda vaqt o‘tishi bilan kamayadi", "t", "x")),
        S("content", "Rezonans", ["Majburiy kuch chastotasi xususiy chastotaga teng bo‘lsa, amplituda keskin ortadi", "Foydali: musiqa asboblari, radio", "Zararli: ko‘priklar, binolar, dvigatel titrashi"], visual=plot([("1/((1-x^2)^2+0.04*x^2)^0.5", "amplituda")], [0, 2.5], "Rezonans egri chizig‘i: cho‘qqi xususiy chastotada", "ν/ν₀", "A")),
        S("summary", "Xulosa", ["$T = 1/\\nu$, $\\omega = 2\\pi/T$", "$x = A\\cos(\\omega t + \\varphi_0)$", "Rezonans: chastotalar tenglashganda amplituda ortadi"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("Jism 20 s da 40 marta tebrandi. Davr va chastota?", "0,5 s; 2 Hz"), T("$\\nu = 5$ Hz. Siklik chastota?", "$10\\pi \\approx 31{,}4$ rad/s"), T("$T = 0{,}2$ s. 1 minutdagi tebranishlar soni?", "300")]),
        B("find", "Tenglamadan toping", [T("$x = 0{,}05\\cos(4\\pi t)$. Amplituda?", "0,05 m"), T("Shu tenglamada chastota?", "2 Hz"), T("Shu tenglamada davr?", "0,5 s")], "$x = 0{,}05\\cos(4\\pi t)$ (SI)"),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Muvozanat nuqtasidan o‘tayotganda tezlik maksimal.", True), TF("Davr ortsa, chastota ham ortadi.", False), TF("Amplituda 2 marta ortsa, energiya 4 marta ortadi.", True), TF("Rezonans faqat zararli hodisa.", False)]),
        B("life", "Hayotiy masalalar", [T("Yurak 1 minutda 75 marta uradi. Davri?", "0,8 s"), T("Nima uchun askarlar ko‘prikdan saf tortib, bir maromda o‘tmaydi?", "Rezonans yuz berib, ko‘prik buzilishi mumkin"), T("Arg‘imchoqni qachon itarish kerak, amplituda ortishi uchun?", "Uning xususiy chastotasi bilan bir maromda")]),
        B("draw", "Chizing", [T("Amplitudasi 3 sm, davri 2 s bo‘lgan tebranishning $x(t)$ grafigini 4 s uchun chizing.", "Ikki to‘liq kosinusoida")]),
        B("match", "Juftini toping", [T("Amplituda", "Eng katta chetlanish"), T("Davr", "Bir tebranish vaqti"), T("Chastota", "1 s dagi tebranishlar soni"), T("Rezonans", "Amplitudaning keskin ortishi")]),
    ],
    "cards": [C("Eng katta chetlanish", "Amplituda"), C("Bir tebranish vaqti", "Davr"), C("Chastota birligi", "Gers"), C("$\\nu$ va $T$", "$\\nu = 1/T$"), C("Siklik chastota", "$\\omega = 2\\pi\\nu$"), C("Garmonik tebranish", "$x = A\\cos\\omega t$"), C("Amplitudaning keskin ortishi", "Rezonans"), C("Ishqalanish tufayli", "So‘nuvchi tebranish")],
    "terms": ["tebranish", "amplituda", "davr", "chastota", "rezonans", "faza", "mayatnik", "gers", "garmonik", "energiya"],
    "questions": QS(r"""
Tebranish davri nima? | Bitta to‘liq tebranish vaqti | 1 s dagi tebranishlar soni | Eng katta chetlanish | Tebranish fazasi
Chastota birligi? | Gers | Sekund | Metr | Radian
Davr 0,25 s. Chastota? | 4 Hz | 0,25 Hz | 2,5 Hz | 40 Hz
Jism 10 s da 50 marta tebrandi. Davr? | 0,2 s | 5 s | 500 s | 2 s
Amplituda nima? | Muvozanat holatidan eng katta chetlanish | Tebranishlar soni | Tebranish vaqti | Tebranish tezligi
Siklik chastota formulasi? | $\omega = 2\pi\nu$ | $\omega = \nu/2\pi$ | $\omega = 2\pi T$ | $\omega = 1/\nu$
$x = 0{,}1\cos(2\pi t)$. Amplituda? | 0,1 m | $2\pi$ m | 1 m | 0,2 m
$x = 0{,}1\cos(2\pi t)$. Davr? | 1 s | $2\pi$ s | 0,1 s | 0,5 s
$x = 0{,}2\cos(10\pi t)$. Chastota? | 5 Hz | 10 Hz | $10\pi$ Hz | 0,2 Hz
Tebranayotgan jism tezligi qayerda maksimal? | Muvozanat nuqtasida | Chetki nuqtalarda | Hamma joyda bir xil | Amplitudaning yarmida
Tebranayotgan jism tezlanishi qayerda maksimal? | Chetki nuqtalarda | Muvozanat nuqtasida | Hamma joyda bir xil | Hech qayerda
Bir davr ichida jism qancha yo‘l bosadi? | $4A$ | $2A$ | $A$ | 0
Bir davr ichida jismning ko‘chishi? | 0 | $4A$ | $2A$ | $A$
Amplituda 3 marta ortsa, tebranish energiyasi… | 9 marta ortadi | 3 marta ortadi | o‘zgarmaydi | 6 marta ortadi
Rezonans qachon yuz beradi? | Majburiy kuch chastotasi xususiy chastotaga teng bo‘lganda | Amplituda nolga teng bo‘lganda | Ishqalanish katta bo‘lganda | Davr cheksiz bo‘lganda
Tashqi davriy kuch ta’sirida yuz beradigan tebranish? | Majburiy | Erkin | So‘nuvchi | Avtotebranish
So‘nuvchi tebranishda nima kamayadi? | Amplituda | Massa | Bikrlik | Erkin tushish tezlanishi
Garmonik tebranishda tezlik amplitudasi? | $A\omega$ | $A/\omega$ | $A\omega^2$ | $A^2\omega$
$A = 0{,}1$ m, $\omega = 20$ rad/s. Maksimal tezlik? | 2 m/s | 200 m/s | 0,005 m/s | 40 m/s
$A = 0{,}1$ m, $\omega = 20$ rad/s. Maksimal tezlanish? | 40 m/s² | 2 m/s² | 400 m/s² | 0,2 m/s²
Chastota 2 marta ortsa, davr… | 2 marta kamayadi | 2 marta ortadi | 4 marta kamayadi | o‘zgarmaydi
Muvozanat nuqtasidan chetki nuqtagacha borish vaqti? | $T/4$ | $T/2$ | $T$ | $T/8$
Garmonik tebranishda tezlanish va chetlanish bog‘lanishi? | $a = -\omega^2 x$ | $a = \omega x$ | $a = -\omega x^2$ | $a = x/\omega^2$
"""),
}

L["19"] = {
    "slides": [
        S("title", "Prujinali va matematik mayatniklar", ["Fizika · 10-sinf", "Soat mayatnigining davri nimaga bog‘liq: massagami, uzunlikkami?"]),
        S("content", "Prujinali mayatnik", ["Bikrligi $k$ prujinaga mahkamlangan $m$ massali yuk", "Qaytaruvchi kuch: $F = -kx$ (Guk qonuni)", "Davr amplitudaga bog‘liq emas"], visual=scene("spring", "Yuk prujinada garmonik tebranadi")),
        S("formula", "Prujinali mayatnik davri", ["Massa ortsa, davr ortadi", "Prujina bikrroq bo‘lsa, davr kamayadi", "$\\omega = \\sqrt{k/m}$"], "T = 2\\pi\\sqrt{\\dfrac{m}{k}}", plot([("6.283*(x/100)^0.5", "T(m), k = 100 N/m")], [0, 4], "Davr massaning kvadrat ildiziga proporsional", "m, kg", "T, s")),
        S("content", "Matematik mayatnik", ["Vaznsiz, cho‘zilmas ipga osilgan moddiy nuqta", "Kichik burchaklarda (taxminan $10^\\circ$ gacha) tebranish garmonik", "Davr massaga va amplitudaga bog‘liq emas"], visual=scene("pendulum", "Ipga osilgan sharcha — matematik mayatnik modeli")),
        S("formula", "Matematik mayatnik davri", ["Ip uzunroq bo‘lsa, davr katta", "$g$ katta bo‘lsa, davr kichik: Oyda mayatnik sekinroq tebranadi", "Bu formuladan $g$ ni o‘lchashda foydalaniladi"], "T = 2\\pi\\sqrt{\\dfrac{l}{g}}", plot([("6.283*(x/9.8)^0.5", "Yerda"), ("6.283*(x/1.6)^0.5", "Oyda")], [0, 4], "Bir xil uzunlikda Oyda davr taxminan 2,5 marta katta", "l, m", "T, s")),
        S("content", "Energiya almashinuvi", ["Chetda: potensial energiya maksimal, kinetik nol", "Muvozanat nuqtasida: kinetik maksimal", "Prujinali: $\\dfrac{kA^2}{2} = \\dfrac{mv_{max}^2}{2}$"], visual=plot([("cos(x)^2", "potensial"), ("sin(x)^2", "kinetik")], [0, 6.283], "Energiyalar yig‘indisi o‘zgarmaydi", "t", "E")),
        S("example", "Masala", ["$m = 0{,}4$ kg, $k = 40$ N/m: $T = 2\\pi\\sqrt{0{,}01} \\approx 0{,}63$ s", "$l = 1$ m, $g = 9{,}8\\ \\text{m/s}^2$: $T \\approx 2$ s", "«Sekund mayatnigi» uzunligi taxminan 1 m"]),
        S("summary", "Xulosa", ["$T = 2\\pi\\sqrt{m/k}$ — prujinali", "$T = 2\\pi\\sqrt{l/g}$ — matematik", "Ikkalasida ham davr amplitudaga bog‘liq emas"]),
    ],
    "worksheet": [
        B("calc", "Prujinali mayatnik", [T("$m = 1$ kg, $k = 100$ N/m. Davr?", "$\\approx 0{,}63$ s"), T("$m = 0{,}1$ kg, $k = 10$ N/m. Siklik chastota?", "10 rad/s"), T("$k = 200$ N/m, $A = 0{,}1$ m. To‘liq energiya?", "1 J")]),
        B("calc", "Matematik mayatnik", [T("$l = 2{,}5$ m, $g = 10\\ \\text{m/s}^2$. Davr?", "$\\approx 3{,}14$ s"), T("$T = 2$ s, $g = 9{,}8\\ \\text{m/s}^2$. Uzunlik?", "$\\approx 1$ m"), T("Uzunlik 4 marta ortsa, davr qanday o‘zgaradi?", "2 marta ortadi")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Matematik mayatnik davri yuk massasiga bog‘liq.", False), TF("Prujina bikrligi ortsa, davr kamayadi.", True), TF("Oyda matematik mayatnik sekinroq tebranadi.", True), TF("Prujinali mayatnik davri $g$ ga bog‘liq.", False)]),
        B("life", "Hayotiy masalalar", [T("Mayatnikli soat tog‘ga olib chiqilsa, oldinga ketadimi, orqada qoladimi?", "Orqada qoladi: $g$ kamayadi, davr ortadi"), T("Yozda metall mayatnik uzayadi. Soat qanday yuradi?", "Sekinlashadi"), T("Avtomobil ressorlari: yuk ortilganda tebranish davri qanday o‘zgaradi?", "Ortadi")]),
        B("find", "Yetishmayotganini toping", [T("$T = 0{,}628$ s, $m = 0{,}5$ kg. $k = ?$", "50 N/m"), T("$T = 1$ s, $k = 40$ N/m. $m = ?$ ($\\pi^2 \\approx 10$)", "1 kg"), T("$l = 0{,}4$ m, $T = 1{,}256$ s. $g = ?$", "10 m/s²")]),
        B("logic", "Mantiqiy savollar", [T("Vaznsizlikda qaysi mayatnik ishlaydi?", "Prujinali; matematik mayatnik ishlamaydi"), T("Massa 4 marta, bikrlik ham 4 marta ortdi. Davr?", "O‘zgarmaydi")]),
    ],
    "cards": [C("Prujinali mayatnik davri", "$2\\pi\\sqrt{m/k}$"), C("Matematik mayatnik davri", "$2\\pi\\sqrt{l/g}$"), C("Guk qonuni", "$F = -kx$"), C("Bikrlik birligi", "N/m"), C("Prujina energiyasi", "$kx^2/2$"), C("Sekund mayatnigi uzunligi", "≈ 1 m"), C("Vaznsizlikda ishlaydi", "Prujinali mayatnik"), C("Davr bog‘liq emas", "Amplitudaga")],
    "terms": ["mayatnik", "prujina", "bikrlik", "davr", "uzunlik", "tebranish", "amplituda", "energiya", "soat", "massa"],
    "questions": QS(r"""
Prujinali mayatnik davri formulasi? | $T = 2\pi\sqrt{m/k}$ | $T = 2\pi\sqrt{k/m}$ | $T = 2\pi\sqrt{l/g}$ | $T = 2\pi mk$
Matematik mayatnik davri formulasi? | $T = 2\pi\sqrt{l/g}$ | $T = 2\pi\sqrt{g/l}$ | $T = 2\pi\sqrt{m/k}$ | $T = 2\pi lg$
Matematik mayatnik davri nimaga bog‘liq emas? | Yuk massasiga | Ip uzunligiga | Erkin tushish tezlanishiga | Sayyoraga
Ip uzunligi 4 marta ortsa, matematik mayatnik davri… | 2 marta ortadi | 4 marta ortadi | 2 marta kamayadi | o‘zgarmaydi
Yuk massasi 9 marta ortsa, prujinali mayatnik davri… | 3 marta ortadi | 9 marta ortadi | 3 marta kamayadi | o‘zgarmaydi
Bikrlik 4 marta ortsa, prujinali mayatnik davri… | 2 marta kamayadi | 2 marta ortadi | 4 marta kamayadi | o‘zgarmaydi
$m = 0{,}25$ kg, $k = 100$ N/m. Siklik chastota? | 20 rad/s | 400 rad/s | 25 rad/s | 0,05 rad/s
$l = 10$ m, $g = 10\ \text{m/s}^2$. Davr? | ≈ 6,28 s | 1 s | ≈ 3,14 s | 10 s
$m = 4$ kg, $k = 100$ N/m. Davr? | ≈ 1,26 s | ≈ 0,2 s | ≈ 31 s | 5 s
Oyda ($g$ taxminan 6 marta kichik) matematik mayatnik davri… | ≈ 2,45 marta ortadi | 6 marta ortadi | 6 marta kamayadi | o‘zgarmaydi
Oyda prujinali mayatnik davri… | o‘zgarmaydi | ortadi | kamayadi | nolga teng bo‘ladi
Bikrlik birligi? | N/m | N·m | kg/s | J
Guk qonuni? | $F = -kx$ | $F = ma$ | $F = \mu N$ | $F = mg$
$k = 400$ N/m, $A = 0{,}05$ m. Tebranish energiyasi? | 0,5 J | 10 J | 1 J | 20 J
$k = 100$ N/m, $A = 0{,}1$ m, $m = 1$ kg. Maksimal tezlik? | 1 m/s | 10 m/s | 0,1 m/s | 100 m/s
Matematik mayatnik eng pastki nuqtada qaysi energiyaga ega? | Maksimal kinetik | Maksimal potensial | Nol | Faqat ichki
Mayatnik 0,2 m balandlikka ko‘tarilib qo‘yib yuborildi. Pastdagi tezlik? ($g = 10$) | 2 m/s | 4 m/s | 0,2 m/s | 1 m/s
Matematik mayatnik formulasi qaysi burchaklarda o‘rinli? | Kichik burchaklarda | Faqat $90^\circ$ da | Har qanday burchakda | Faqat $45^\circ$ da
Mayatnikli soat issiqda nega orqada qoladi? | Mayatnik uzayadi, davr ortadi | Mayatnik qisqaradi | Massa ortadi | $g$ ortadi
Vaznsizlikda matematik mayatnik… | tebranmaydi | tezroq tebranadi | sekinroq tebranadi | o‘zgarishsiz tebranadi
Prujinaga osilgan yuk uni 2,5 sm cho‘zdi. Shu tizimning tebranish davri? ($g = 10$) | ≈ 0,31 s | ≈ 3,1 s | 0,025 s | ≈ 1 s
Mayatnik yordamida $g$ ni topish formulasi? | $g = 4\pi^2 l/T^2$ | $g = 2\pi l/T$ | $g = T^2/(4\pi^2 l)$ | $g = l/T$
Matematik mayatnik 1 minutda 30 marta tebrandi. Uzunligi taxminan? ($g \approx \pi^2$) | 1 m | 0,25 m | 4 m | 2 m
"""),
}

if __name__ == "__main__":
    data = json.loads(FILE.read_text(encoding="utf-8"))
    data["lessons"].update(L)
    FILE.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print({k: len(v["questions"]) for k, v in L.items()})
