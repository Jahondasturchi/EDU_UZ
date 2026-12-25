"""Hand-written materials for Fizika 10 (uz), lessons 4-9. Run to merge into the demo file."""
import json
from pathlib import Path

FILE = Path(__file__).resolve().parent.parent / "backend/materials/demo/fizika-10-uz.json"


def S(kind, title, points, formula="", visual=None, note=""):
    return {"kind": kind, "title": title, "points": points, "formula": formula, "note": note, "visual": visual}


def T(task, answer=""):
    return {"task": task, "answer": answer}


def TF(task, truth):
    return {"task": task, "answer": "", "truth": truth}


def B(kind, title, items, intro=""):
    return {"kind": kind, "title": title, "intro": intro, "items": items}


def Q(text, options, answer, explanation=""):
    return {"text": text, "options": options, "answer": answer, "explanation": explanation}


def C(q, a):
    return {"q": q, "a": a}


def scene(name, caption):
    return {"type": "scene", "name": name, "caption": caption}


def plot(curves, x, caption, xlabel="x", ylabel="y", y=None):
    v = {"type": "plot", "curves": [{"fn": f, "label": l} for f, l in curves], "x": x, "xlabel": xlabel, "ylabel": ylabel, "caption": caption}
    if y:
        v["y"] = y
    return v


def chart(labels, values, unit, caption):
    return {"type": "chart", "labels": labels, "values": values, "unit": unit, "caption": caption}


L = {}

L["4"] = {
    "slides": [
        S("title", "Masalalar yechish", ["Fizika · 10-sinf", "Kuchlarni qo‘shish, markazga intilma kuch va gravitatsiya maydonidagi harakatga doir masalalar"]),
        S("content", "Masala yechish tartibi", ["Shartni o‘qing, berilgan va topilishi kerak kattaliklarni yozing", "Birliklarni SI ga keltiring", "Chizma chizing, kuchlarni ko‘rsating", "Formulani yozing, hisoblang, javobni tekshiring"]),
        S("formula", "Kerakli formulalar", ["Teng ta’sir etuvchi: $R = \\sqrt{F_1^2 + F_2^2 + 2F_1F_2\\cos\\alpha}$", "Markazga intilma kuch: $F = \\dfrac{mv^2}{R}$", "Erkin tushish: $h = \\dfrac{gt^2}{2}$, $v = gt$"], "\\vec{R} = m\\vec{a}", scene("vectors", "Kuchlar vektor sifatida qo‘shiladi")),
        S("example", "1-masala", ["Berilgan: $m = 4$ kg, $F_1 = 12$ N, $F_2 = 16$ N, kuchlar perpendikulyar", "$R = \\sqrt{12^2 + 16^2} = 20$ N", "$a = R/m = 20/4 = 5\\ \\text{m/s}^2$"], visual=chart(["F₁", "F₂", "R"], [12, 16, 20], "N", "Perpendikulyar kuchlar va ularning teng ta’sir etuvchisi")),
        S("example", "2-masala", ["Berilgan: $m = 800$ kg, $v = 20$ m/s, $R = 50$ m", "$F = \\dfrac{mv^2}{R} = \\dfrac{800 \\cdot 400}{50}$", "Javob: $F = 6400$ N"], visual=scene("circular", "Burilishda kuch markazga yo‘nalgan")),
        S("example", "3-masala", ["Jism 20 m balandlikdan 15 m/s tezlik bilan gorizontal otildi", "$t = \\sqrt{2h/g} = \\sqrt{4} = 2$ s", "$x = v_0 t = 15 \\cdot 2 = 30$ m"], visual=scene("projectile", "Gorizontal otilgan jism parabola bo‘ylab harakatlanadi")),
        S("question", "O‘zingiz yeching", ["60 N va 80 N perpendikulyar kuchlar 20 kg jismga qanday tezlanish beradi?", "Radiusi 2 m aylanada 6 m/s tezlik bilan harakatlanayotgan jismning tezlanishi qancha?"], note="Javoblar: 5 m/s² va 18 m/s²."),
        S("summary", "Xulosa", ["Har bir masalada avval chizma va kuchlar", "Birliklar SI da bo‘lishi shart", "Javobni mantiqan tekshiring: qiymat real bo‘lsinmi?"]),
    ],
    "worksheet": [
        B("calc", "Kuchlarni qo‘shish", [T("9 N va 12 N perpendikulyar kuchlarning teng ta’sir etuvchisini toping.", "15 N"), T("30 N va 18 N qarama-qarshi kuchlar 4 kg jismga qanday tezlanish beradi?", "$a = 12/4 = 3\\ \\text{m/s}^2$"), T("Har biri 20 N bo‘lgan, orasidagi burchak $60^\\circ$ bo‘lgan ikki kuchning teng ta’sir etuvchisi?", "$20\\sqrt{3} \\approx 34{,}6$ N")]),
        B("calc", "Aylana bo‘ylab harakat", [T("$v = 10$ m/s, $R = 25$ m. Markazga intilma tezlanish?", "4 m/s²"), T("$m = 2$ kg, $v = 3$ m/s, $R = 0{,}5$ m. Markazga intilma kuch?", "36 N"), T("$a = 8\\ \\text{m/s}^2$, $R = 2$ m. Tezlik?", "4 m/s")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Erkin tushayotgan jismning tezligi har soniyada taxminan 10 m/s ga ortadi.", True), TF("Gorizontal otilgan jismning tushish vaqti boshlang‘ich tezlikka bog‘liq.", False), TF("Markazga intilma kuch tezlik kvadratiga to‘g‘ri proporsional.", True), TF("Ikki kuchning teng ta’sir etuvchisi har doim ularning yig‘indisiga teng.", False)]),
        B("life", "Hayotiy masalalar", [T("Bola 5 m balandlikdagi ko‘prikdan toshni tashlab yubordi. Tosh suvga qancha vaqtda yetadi?", "1 s"), T("Velosipedchi radiusi 20 m burilishdan 10 m/s tezlikda o‘tmoqda. Uning tezlanishi?", "5 m/s²"), T("Samolyotdan 2000 m balandlikda yuk tashlandi. Yuk qancha vaqtda yerga tushadi (havo qarshiligisiz)?", "20 s")], "$g = 10\\ \\text{m/s}^2$"),
        B("logic", "Mantiqiy savollar", [T("Jism 45 m dan erkin tushdi. Oxirgi soniyada qancha yo‘l bosdi?", "25 m (3 s da 45 m, 2 s da 20 m)"), T("Tezlik 3 marta ortsa, markazga intilma kuch necha marta ortadi?", "9 marta")]),
    ],
    "cards": [C("Teng ta’sir etuvchi nolga teng bo‘lsa", "Tezlanish nolga teng"), C("Markazga intilma tezlanish formulasi", "$a = v^2/R$"), C("Erkin tushishda yo‘l formulasi", "$h = gt^2/2$"), C("Perpendikulyar 6 N va 8 N", "10 N"), C("Erkin tushish tezlanishi", "$10\\ \\text{m/s}^2$"), C("Gorizontal otilgan jism trayektoriyasi", "Parabola"), C("Kuch birligi", "Nyuton"), C("Nyutonning ikkinchi qonuni", "$F = ma$")],
    "terms": ["masala", "formula", "tezlanish", "kuch", "radius", "parabola", "tezlik", "balandlik", "chizma", "birlik"],
    "questions": [
        Q("5 N va 12 N perpendikulyar kuchlar 13 kg jismga qanday tezlanish beradi?", ["1 m/s²", "17/13 m/s²", "7/13 m/s²", "13 m/s²"], 0, "R = 13 N, a = 13/13 = 1 m/s²."),
        Q("Jism 80 m balandlikdan erkin tushadi. Tushish vaqti? ($g = 10\\ \\text{m/s}^2$)", ["4 s", "8 s", "2 s", "16 s"], 0, "$t = \\sqrt{2h/g} = \\sqrt{16} = 4$ s."),
        Q("$m = 3$ kg, $v = 4$ m/s, $R = 2$ m. Markazga intilma kuch?", ["24 N", "6 N", "12 N", "48 N"], 0, "$F = 3 \\cdot 16 / 2 = 24$ N."),
        Q("Jism 10 m/s tezlik bilan gorizontal otildi va 3 s da yerga tushdi. Uchish uzoqligi?", ["30 m", "45 m", "15 m", "90 m"], 0, "$x = v_0 t = 30$ m."),
        Q("Shu jism qanday balandlikdan otilgan?", ["45 m", "30 m", "15 m", "90 m"], 0, "$h = gt^2/2 = 45$ m."),
        Q("Qarama-qarshi 40 N va 25 N kuchlarning teng ta’sir etuvchisi?", ["15 N", "65 N", "47 N", "1000 N"], 0, "40 − 25 = 15 N."),
        Q("Aylana radiusi 2 marta kamaytirilsa (tezlik o‘zgarmasa), markazga intilma tezlanish…", ["2 marta ortadi", "2 marta kamayadi", "4 marta ortadi", "o‘zgarmaydi"], 0, "$a = v^2/R$."),
        Q("Tik yuqoriga 30 m/s tezlik bilan otilgan jism qancha balandlikka ko‘tariladi?", ["45 m", "90 m", "30 m", "15 m"], 0, "$H = v_0^2/(2g) = 900/20 = 45$ m."),
    ],
}

L["5"] = {
    "slides": [
        S("title", "Jism og‘irligining harakat turiga bog‘liqligi", ["Fizika · 10-sinf", "Liftda nega goh og‘irlashamiz, goh yengillashamiz?"]),
        S("question", "O‘ylab ko‘ring", ["Lift yuqoriga qo‘zg‘alganda oyoqlaringizga nima seziladi?", "Kosmonavtlar nega kemada suzib yuradi? U yerda tortishish yo‘qmi?"]),
        S("content", "Og‘irlik kuchi va og‘irlik", ["Og‘irlik kuchi $mg$ — Yer jismni tortadigan kuch, jismga qo‘yilgan", "Og‘irlik $P$ — jism tayanchni bosadigan yoki osmani tortadigan kuch", "Tinch holatda va tekis harakatda $P = mg$"], visual=scene("spring", "Tarozi prujinasi jism og‘irligini ko‘rsatadi")),
        S("formula", "Tezlanish yuqoriga yo‘nalgan", ["Lift yuqoriga tezlanib ko‘tariladi yoki pastga sekinlashib tushadi", "Og‘irlik ortadi: yuklanish", "$n = P/(mg)$ — yuklanish koeffitsiyenti"], "P = m(g + a)", plot([("10+x", "P/m, yuqoriga tezlanish"), ("10-x", "P/m, pastga tezlanish")], [0, 10], "Tezlanish ortgan sari og‘irlik qanday o‘zgaradi", "a, m/s²", "P/m")),
        S("formula", "Tezlanish pastga yo‘nalgan", ["Lift pastga tezlanib tushadi yoki yuqoriga sekinlashadi", "Og‘irlik kamayadi", "$a = g$ bo‘lsa, $P = 0$ — vaznsizlik"], "P = m(g - a)", scene("freefall", "Erkin tushayotgan jism tayanchni bosmaydi")),
        S("content", "Vaznsizlik", ["Jism faqat og‘irlik kuchi ta’sirida harakatlansa, og‘irligi nolga teng", "Orbitadagi kema doimo «tushib» boradi, shuning uchun ichida vaznsizlik", "Tortishish kuchi yo‘qolmaydi, faqat tayanchga bosim yo‘qoladi"], visual=scene("orbit", "Kema Yer atrofida erkin tushish holatida aylanadi")),
        S("example", "Masala", ["$m = 60$ kg odam liftda, lift $a = 2\\ \\text{m/s}^2$ tezlanish bilan yuqoriga ko‘tarilmoqda", "$P = m(g + a) = 60 \\cdot 12 = 720$ N", "Pastga shu tezlanish bilan: $P = 60 \\cdot 8 = 480$ N"], visual=chart(["Pastga a", "Tinch", "Yuqoriga a"], [480, 600, 720], "N", "60 kg odamning og‘irligi liftda")),
        S("summary", "Xulosa", ["Og‘irlik — tayanchga ta’sir kuchi, u harakatga bog‘liq", "Tezlanish yuqoriga: $P = m(g+a)$, pastga: $P = m(g-a)$", "Erkin tushishda vaznsizlik: $P = 0$"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("50 kg jism tinch turibdi. Og‘irligi?", "500 N"), T("70 kg odam $a = 3\\ \\text{m/s}^2$ bilan yuqoriga tezlanayotgan liftda. Og‘irligi?", "$70 \\cdot 13 = 910$ N"), T("Shu odam $a = 3\\ \\text{m/s}^2$ bilan pastga tezlanayotgan liftda. Og‘irligi?", "$70 \\cdot 7 = 490$ N")], "$g = 10\\ \\text{m/s}^2$"),
        B("find", "Yetishmayotganini toping", [T("$m = 40$ kg, $P = 480$ N. Liftning tezlanishi va yo‘nalishi?", "2 m/s², yuqoriga"), T("$P = 300$ N, $a = 5\\ \\text{m/s}^2$ pastga. $m = ?$", "60 kg"), T("Yuklanish $n = 3$, $m = 80$ kg. $P = ?$", "2400 N")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Og‘irlik kuchi va og‘irlik bitta jismga qo‘yilgan.", False), TF("Tekis ko‘tarilayotgan liftda og‘irlik $mg$ ga teng.", True), TF("Vaznsizlikda jismga tortishish kuchi ta’sir qilmaydi.", False), TF("Lift pastga tezlanib tushsa, og‘irlik kamayadi.", True)]),
        B("life", "Hayotiy masalalar", [T("Attraksionda kabina $a = 15\\ \\text{m/s}^2$ bilan yuqoriga tezlanadi. 50 kg bolaning og‘irligi necha marta ortadi?", "2,5 marta (1250 N)"), T("Arqon uzilib, lift erkin tusha boshladi. Ichidagi tarozi nimani ko‘rsatadi?", "Nol"), T("Raketa uchirilganda kosmonavtning yuklanishi 4 ga teng. 75 kg kosmonavtning og‘irligi?", "3000 N")]),
        B("logic", "Mantiqiy savollar", [T("Lift yuqoriga harakatlanib, to‘xtash oldidan sekinlashmoqda. Og‘irlik ortadimi, kamayadimi?", "Kamayadi: tezlanish pastga yo‘nalgan"), T("Nima uchun sakrab turgan odam havoda bo‘lganida vaznsiz bo‘ladi?", "U faqat og‘irlik kuchi ta’sirida harakatlanadi")]),
        B("match", "Juftini toping", [T("Tezlanish yuqoriga", "$P = m(g+a)$"), T("Tezlanish pastga", "$P = m(g-a)$"), T("Tekis harakat", "$P = mg$"), T("Erkin tushish", "$P = 0$")]),
    ],
    "cards": [C("Jism tayanchni bosadigan kuch", "Og‘irlik"), C("Yer jismni tortadigan kuch", "Og‘irlik kuchi"), C("$P = 0$ bo‘lgan holat", "Vaznsizlik"), C("Og‘irlikning ortishi", "Yuklanish"), C("Tezlanish yuqoriga bo‘lganda", "$P = m(g+a)$"), C("Tezlanish pastga bo‘lganda", "$P = m(g-a)$"), C("Og‘irlikni o‘lchaydigan asbob", "Dinamometr"), C("Tekis harakatda og‘irlik", "$P = mg$")],
    "terms": ["ogirlik", "vaznsizlik", "yuklanish", "lift", "tayanch", "tezlanish", "massa", "orbita", "tarozi", "kosmonavt"],
    "questions": [
        Q("Og‘irlik deb nimaga aytiladi?", ["Jismning tayanchga yoki osmaga ta’sir kuchiga", "Yerning jismni tortish kuchiga", "Jismdagi modda miqdoriga", "Jismning hajmiga"], 0, "Og‘irlik tayanchga qo‘yilgan."),
        Q("80 kg odam $2\\ \\text{m/s}^2$ tezlanish bilan yuqoriga ko‘tarilayotgan liftda. Og‘irligi? ($g = 10$)", ["960 N", "800 N", "640 N", "160 N"], 0, "$P = 80 \\cdot 12$."),
        Q("Shu lift $2\\ \\text{m/s}^2$ bilan pastga tezlansa, og‘irlik?", ["640 N", "960 N", "800 N", "0"], 0, "$P = 80 \\cdot 8$."),
        Q("Vaznsizlik qachon kuzatiladi?", ["Jism erkin tushganda", "Jism tekis ko‘tarilganda", "Jism tinch turganda", "Jism tekis tushganda"], 0, "$a = g$ bo‘lganda $P = 0$."),
        Q("Lift tekis harakatlanganda 50 kg jismning og‘irligi?", ["500 N", "0", "550 N", "450 N"], 0, "Tezlanish yo‘q, $P = mg$."),
        Q("Yuklanish koeffitsiyenti 2 bo‘lsa, lift tezlanishi?", ["$g$ ga teng, yuqoriga", "$2g$, yuqoriga", "$g$ ga teng, pastga", "nol"], 0, "$m(g+a) = 2mg$, $a = g$."),
        Q("Orbital stansiyada kosmonavtga tortishish kuchi…", ["ta’sir qiladi, lekin og‘irligi nol", "ta’sir qilmaydi", "ikki marta ortadi", "itarish kuchiga aylanadi"], 0, "Stansiya erkin tushish holatida."),
        Q("Lift yuqoriga harakatlanib sekinlashmoqda. Og‘irlik…", ["kamayadi", "ortadi", "o‘zgarmaydi", "nolga teng"], 0, "Tezlanish pastga yo‘nalgan."),
    ],
}

L["6"] = {
    "slides": [
        S("title", "Jismning bir necha kuch ta’siridagi harakati", ["Fizika · 10-sinf", "Jismga bir vaqtda bir necha kuch ta’sir qilsa, u qanday harakatlanadi?"]),
        S("content", "Qanday kuchlar ta’sir qiladi?", ["Og‘irlik kuchi $mg$ — pastga", "Tayanch reaksiyasi $N$ — sirtga tik", "Ishqalanish kuchi $F_{ishq} = \\mu N$ — harakatga qarshi", "Tortish kuchi $F$, ipning tarangligi $T$"], visual=scene("incline", "Jismga ta’sir etuvchi kuchlar")),
        S("formula", "Dinamikaning asosiy tenglamasi", ["Barcha kuchlar vektor ko‘rinishida qo‘shiladi", "Tenglama o‘qlarga proyeksiyalab yoziladi", "$Ox$: harakat yo‘nalishi, $Oy$: unga tik"], "m\\vec{a} = \\vec{F}_1 + \\vec{F}_2 + \\dots + \\vec{F}_n", scene("vectors", "Teng ta’sir etuvchi tezlanish yo‘nalishini belgilaydi")),
        S("content", "Gorizontal sirtdagi harakat", ["$Oy$: $N = mg$", "$Ox$: $ma = F - \\mu mg$", "$F > \\mu mg$ bo‘lsa, jism tezlanadi; teng bo‘lsa, tekis harakat"], visual=plot([("(x-8)/4", "a(F), m = 4 kg, μ = 0,2")], [8, 40], "Tortish kuchi 8 N dan oshgach jism tezlana boshlaydi", "F, N", "a, m/s²")),
        S("example", "1-masala", ["$m = 5$ kg, $F = 30$ N, $\\mu = 0{,}2$, $g = 10\\ \\text{m/s}^2$", "$F_{ishq} = \\mu mg = 10$ N", "$a = (30 - 10)/5 = 4\\ \\text{m/s}^2$"], visual=chart(["F", "F ishq", "ma"], [30, 10, 20], "N", "Tortish kuchi, ishqalanish va teng ta’sir etuvchi")),
        S("content", "Bog‘langan jismlar", ["Ip cho‘zilmas: jismlar tezlanishi bir xil", "Har bir jism uchun alohida tenglama yoziladi", "Blokdan o‘tgan ipdagi ikki yuk: $a = \\dfrac{(m_1 - m_2)g}{m_1 + m_2}$"], visual=scene("collision", "Jismlar tizimi umumiy tezlanish bilan harakatlanadi")),
        S("example", "2-masala", ["Blokka $m_1 = 3$ kg va $m_2 = 2$ kg yuklar osilgan", "$a = \\dfrac{(3-2)\\cdot 10}{5} = 2\\ \\text{m/s}^2$", "$T = m_2(g + a) = 2 \\cdot 12 = 24$ N"]),
        S("summary", "Xulosa", ["Barcha kuchlarni chizmada ko‘rsating", "$m\\vec{a} = \\sum \\vec{F}$ ni o‘qlarga proyeksiyalang", "Bog‘langan jismlarda tezlanish umumiy"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("$m = 10$ kg, $\\mu = 0{,}3$. Gorizontal sirtdagi ishqalanish kuchi?", "30 N"), T("$m = 2$ kg jismni 14 N kuch tortmoqda, $\\mu = 0{,}2$. Tezlanish?", "$(14-4)/2 = 5\\ \\text{m/s}^2$"), T("$m = 4$ kg jism 12 N kuch ta’sirida tekis harakatlanmoqda. $\\mu = ?$", "0,3")], "$g = 10\\ \\text{m/s}^2$"),
        B("find", "Yetishmayotganini toping", [T("$a = 2\\ \\text{m/s}^2$, $m = 6$ kg, $F_{ishq} = 6$ N. $F = ?$", "18 N"), T("$F = 50$ N, $a = 3\\ \\text{m/s}^2$, $m = 10$ kg. $F_{ishq} = ?$", "20 N"), T("Blokda $m_1 = 6$ kg, $m_2 = 4$ kg. $a = ?$", "2 m/s²")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Ishqalanish kuchi doimo harakatga qarshi yo‘nalgan.", True), TF("Tekis harakatda jismga hech qanday kuch ta’sir qilmaydi.", False), TF("Cho‘zilmas ip bilan bog‘langan jismlarning tezlanishi bir xil.", True), TF("Gorizontal sirtda tayanch reaksiyasi har doim $mg$ dan katta.", False)]),
        B("life", "Hayotiy masalalar", [T("20 kg chanani bola 60 N gorizontal kuch bilan tortmoqda, $\\mu = 0{,}1$. Chananing tezlanishi?", "$(60-20)/20 = 2\\ \\text{m/s}^2$"), T("1000 kg avtomobil tormozlanmoqda, $\\mu = 0{,}5$. Sekinlashish tezlanishi?", "5 m/s²"), T("Shkafni surish uchun kamida qanday kuch kerak? $m = 80$ kg, $\\mu = 0{,}4$.", "320 N")]),
        B("draw", "Chizing", [T("Gorizontal sirtda tortilayotgan jismni chizing va unga ta’sir etuvchi to‘rtta kuchni ko‘rsating.", "mg, N, F, F ishq")]),
        B("logic", "Mantiqiy savollar", [T("Nima uchun muz ustida yurish qiyin?", "Ishqalanish kichik, itaruvchi kuch yetarli emas"), T("Blokdagi ikki yuk massalari teng bo‘lsa, tizim qanday harakatlanadi?", "Tinch turadi yoki tekis harakatlanadi")]),
    ],
    "cards": [C("Sirtga tik yo‘nalgan kuch", "Tayanch reaksiyasi"), C("Harakatga qarshi kuch", "Ishqalanish"), C("Ishqalanish kuchi formulasi", "$F = \\mu N$"), C("Dinamikaning asosiy tenglamasi", "$m\\vec{a} = \\sum\\vec{F}$"), C("Ipdagi kuch", "Taranglik"), C("$\\mu$ nima?", "Ishqalanish koeffitsiyenti"), C("Teng ta’sir etuvchi nol bo‘lsa", "Tekis harakat"), C("Bog‘langan jismlarda umumiy kattalik", "Tezlanish")],
    "terms": ["ishqalanish", "reaksiya", "taranglik", "proyeksiya", "tezlanish", "dinamika", "blok", "koeffitsiyent", "tayanch", "kuch"],
    "questions": [
        Q("$m = 4$ kg jismni 20 N kuch tortmoqda, $\\mu = 0{,}25$. Tezlanish? ($g = 10$)", ["2,5 m/s²", "5 m/s²", "7,5 m/s²", "0"], 0, "$(20-10)/4$."),
        Q("Ishqalanish kuchi qaysi formula bilan topiladi?", ["$F = \\mu N$", "$F = mg$", "$F = ma$", "$F = kx$"], 0),
        Q("Jism tekis harakatlanmoqda. Tortish kuchi 15 N. Ishqalanish kuchi?", ["15 N", "0", "30 N", "7,5 N"], 0, "Teng ta’sir etuvchi nolga teng."),
        Q("Blokka 5 kg va 3 kg yuklar osilgan. Tezlanish?", ["2,5 m/s²", "10 m/s²", "5 m/s²", "1,25 m/s²"], 0, "$(5-3)\\cdot10/8$."),
        Q("Gorizontal sirtda tayanch reaksiyasi nimaga teng?", ["$mg$", "$\\mu mg$", "$ma$", "nol"], 0),
        Q("$\\mu = 0{,}4$ bo‘lgan yo‘lda tormozlanayotgan avtomobilning tezlanishi?", ["4 m/s²", "0,4 m/s²", "10 m/s²", "40 m/s²"], 0, "$a = \\mu g$."),
        Q("Dinamika masalasini yechishda birinchi qadam?", ["Kuchlarni chizmada ko‘rsatish", "Javobni yozish", "Tezlikni topish", "Massani o‘lchash"], 0),
        Q("10 kg jismga 50 N tortish va 20 N ishqalanish kuchi ta’sir qiladi. Tezlanish?", ["3 m/s²", "5 m/s²", "7 m/s²", "2 m/s²"], 0, "$(50-20)/10$."),
    ],
}

L["7"] = {
    "slides": [
        S("title", "Masalalar yechish", ["Fizika · 10-sinf", "Og‘irlik, yuklanish va bir necha kuch ta’siridagi harakatga doir masalalar"]),
        S("formula", "Eslab olamiz", ["Og‘irlik: $P = m(g \\pm a)$", "Ishqalanish: $F_{ishq} = \\mu N$", "Blokdagi yuklar: $a = \\dfrac{(m_1 - m_2)g}{m_1 + m_2}$"], "m\\vec{a} = \\sum \\vec{F}", scene("vectors", "Avval kuchlar chizmasi, keyin tenglama")),
        S("example", "1-masala: lift", ["$m = 50$ kg, tarozi 600 N ko‘rsatmoqda", "$P = m(g + a) \\Rightarrow a = P/m - g = 12 - 10$", "Javob: $a = 2\\ \\text{m/s}^2$, yuqoriga yo‘nalgan"], visual=plot([("50*(10+x)", "P(a), m = 50 kg")], [0, 6], "Liftning tezlanishi ortsa, tarozi ko‘rsatishi ortadi", "a, m/s²", "P, N")),
        S("example", "2-masala: ishqalanish", ["$m = 8$ kg, $F = 40$ N, $a = 3\\ \\text{m/s}^2$. $\\mu = ?$", "$F_{ishq} = F - ma = 40 - 24 = 16$ N", "$\\mu = 16/80 = 0{,}2$"], visual=chart(["F", "ma", "F ishq"], [40, 24, 16], "N", "Tortish kuchi tezlanish va ishqalanishga sarflanadi")),
        S("example", "3-masala: tormoz yo‘li", ["$v_0 = 20$ m/s, $\\mu = 0{,}5$", "$a = \\mu g = 5\\ \\text{m/s}^2$", "$s = \\dfrac{v_0^2}{2a} = \\dfrac{400}{10} = 40$ m"], visual=plot([("20*x-2.5*x^2", "s(t), m"), ("20-5*x", "v(t), m/s")], [0, 4], "Tormozlanishda tezlik chiziqli kamayadi", "t, s", "")),
        S("question", "O‘zingiz yeching", ["70 kg odam liftda, og‘irligi 560 N. Lift qanday harakatlanmoqda?", "6 kg jismni 30 N kuch tortmoqda, $\\mu = 0{,}3$. Tezlanishni toping."], note="Javoblar: 2 m/s² pastga yo‘nalgan tezlanish; 2 m/s²."),
        S("summary", "Xulosa", ["Og‘irlik tezlanish yo‘nalishiga bog‘liq", "Ishqalanish hisobga olinsa, $ma = F - \\mu mg$", "Tormoz yo‘li tezlik kvadratiga proporsional"]),
    ],
    "worksheet": [
        B("calc", "Lift masalalari", [T("60 kg odam, lift $1{,}5\\ \\text{m/s}^2$ bilan yuqoriga tezlanadi. $P = ?$", "690 N"), T("Tarozi 450 N ko‘rsatmoqda, $m = 50$ kg. Tezlanish?", "1 m/s², pastga"), T("Yuk 2 marta og‘irlashishi uchun lift qanday tezlanish bilan ko‘tarilishi kerak?", "$a = g = 10\\ \\text{m/s}^2$")], "$g = 10\\ \\text{m/s}^2$"),
        B("calc", "Ishqalanishli harakat", [T("$m = 5$ kg, $F = 25$ N, $\\mu = 0{,}1$. $a = ?$", "4 m/s²"), T("$v_0 = 10$ m/s, $\\mu = 0{,}2$. To‘xtaguncha yo‘l?", "25 m"), T("$v_0 = 15$ m/s, $\\mu = 0{,}3$. To‘xtash vaqti?", "5 s")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Tezlik 2 marta ortsa, tormoz yo‘li 4 marta ortadi.", True), TF("Yuqoriga tekis harakatlanayotgan liftda og‘irlik ortadi.", False), TF("Ishqalanish koeffitsiyenti birliksiz kattalik.", True), TF("Og‘irroq jismning tormoz yo‘li har doim uzunroq.", False)]),
        B("life", "Hayotiy masalalar", [T("Yomg‘irda $\\mu$ 0,6 dan 0,3 ga tushdi. Tormoz yo‘li qanday o‘zgaradi?", "2 marta ortadi"), T("Avtomobil 72 km/soat tezlikda, $\\mu = 0{,}4$. Tormoz yo‘li?", "$400/8 = 50$ m"), T("Lift 3 s da 0 dan 6 m/s gacha tezlandi. 80 kg yo‘lovchining og‘irligi?", "$80 \\cdot 12 = 960$ N")]),
        B("create", "Mustaqil ijod", [T("Liftga doir o‘z masalangizni tuzing va yeching.", "")]),
    ],
    "cards": [C("Tormoz yo‘li formulasi", "$s = v_0^2/(2a)$"), C("Tormozlanish tezlanishi", "$a = \\mu g$"), C("Yuqoriga tezlanishda og‘irlik", "Ortadi"), C("Pastga tezlanishda og‘irlik", "Kamayadi"), C("72 km/soat necha m/s?", "20 m/s"), C("To‘xtash vaqti", "$t = v_0/a$"), C("Tekis harakatda teng ta’sir etuvchi", "Nol"), C("Ishqalanish koeffitsiyenti belgisi", "$\\mu$")],
    "terms": ["tormoz", "ogirlik", "lift", "ishqalanish", "tezlanish", "masala", "tarozi", "tezlik", "koeffitsiyent", "yuklanish"],
    "questions": [
        Q("$v_0 = 30$ m/s, $\\mu = 0{,}5$. Tormoz yo‘li? ($g = 10$)", ["90 m", "45 m", "180 m", "60 m"], 0, "$900/10$."),
        Q("50 kg jismning liftdagi og‘irligi 400 N. Lift tezlanishi?", ["2 m/s², pastga", "2 m/s², yuqoriga", "8 m/s², pastga", "nol"], 0, "$g - a = 8$."),
        Q("$m = 3$ kg, $F = 21$ N, $\\mu = 0{,}2$. Tezlanish?", ["5 m/s²", "7 m/s²", "2 m/s²", "3 m/s²"], 0, "$(21-6)/3$."),
        Q("Tezlik 3 marta ortsa, tormoz yo‘li…", ["9 marta ortadi", "3 marta ortadi", "o‘zgarmaydi", "6 marta ortadi"], 0),
        Q("54 km/soat necha m/s?", ["15", "54", "5,4", "150"], 0, "54 / 3,6."),
        Q("$\\mu = 0{,}25$ da 10 m/s tezlikdagi jism qancha vaqtda to‘xtaydi?", ["4 s", "2,5 s", "25 s", "0,4 s"], 0, "$t = 10/2{,}5$."),
        Q("Lift tekis tushmoqda. 60 kg odamning og‘irligi?", ["600 N", "0", "540 N", "660 N"], 0),
        Q("Jism 12 N kuch bilan tekis tortilmoqda, $m = 6$ kg. $\\mu = ?$", ["0,2", "0,5", "2", "0,12"], 0, "$12/60$."),
    ],
}

L["8"] = {
    "slides": [
        S("title", "Jismning qiya tekislikdagi harakati", ["Fizika · 10-sinf", "Nima uchun tik qiyalikdan chana tezroq tushadi?"]),
        S("question", "O‘ylab ko‘ring", ["Og‘ir yukni mashinaga ko‘tarish uchun nega taxta qo‘yiladi?", "Qiyalik burchagi ortsa, sirpanayotgan jism tezlanishi qanday o‘zgaradi?"]),
        S("content", "Qiya tekislikdagi kuchlar", ["Og‘irlik kuchi $mg$ — tik pastga", "Tayanch reaksiyasi $N$ — tekislikka tik", "Ishqalanish kuchi — tekislik bo‘ylab, harakatga qarshi"], visual=scene("incline", "Jismga uchta kuch ta’sir qiladi")),
        S("formula", "Og‘irlik kuchining tashkil etuvchilari", ["Tekislik bo‘ylab: $mg\\sin\\alpha$ — jismni pastga tortadi", "Tekislikka tik: $mg\\cos\\alpha$ — jismni sirtga bosadi", "$N = mg\\cos\\alpha$"], "F_{\\parallel} = mg\\sin\\alpha, \\quad F_{\\perp} = mg\\cos\\alpha", plot([("10*sin(x)", "g·sin α"), ("10*cos(x)", "g·cos α")], [0, 1.5708], "Burchak ortsa, tortuvchi tashkil etuvchi ortadi, bosuvchi kamayadi", "α, rad", "m/s²")),
        S("formula", "Sirpanib tushish tezlanishi", ["Ishqalanishsiz: $a = g\\sin\\alpha$", "Ishqalanish bilan: $F_{ishq} = \\mu mg\\cos\\alpha$", "$\\mu = \\tan\\alpha$ bo‘lsa, jism tekis sirpanadi"], "a = g(\\sin\\alpha - \\mu\\cos\\alpha)", {"type": "surface", "fn": "10*(sin(x)-y*cos(x))", "range": [0, 1.5], "caption": "Tezlanishning burchak (x) va ishqalanish koeffitsiyentiga (y) bog‘liqligi"}),
        S("example", "Masala", ["$\\alpha = 30^\\circ$, $\\mu = 0{,}2$, $g = 10\\ \\text{m/s}^2$", "$a = 10(0{,}5 - 0{,}2 \\cdot 0{,}87)$", "Javob: $a \\approx 3{,}3\\ \\text{m/s}^2$"], visual=chart(["15°", "30°", "45°", "60°"], [2.6, 5, 7.1, 8.7], "m/s²", "Ishqalanishsiz qiyalikda tezlanish")),
        S("content", "Yuqoriga tortish", ["Jismni tekis ko‘tarish uchun: $F = mg(\\sin\\alpha + \\mu\\cos\\alpha)$", "Qiyalik qancha yotiq bo‘lsa, kuch shuncha kichik", "Kuchdan yutamiz, yo‘ldan yutqazamiz"]),
        S("summary", "Xulosa", ["$mg$ ikki tashkil etuvchiga ajraladi: $mg\\sin\\alpha$ va $mg\\cos\\alpha$", "$a = g(\\sin\\alpha - \\mu\\cos\\alpha)$", "Qiya tekislik — kuchdan yutuq beruvchi oddiy mexanizm"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("$m = 2$ kg, $\\alpha = 30^\\circ$. Og‘irlik kuchining tekislik bo‘ylab tashkil etuvchisi?", "$20 \\cdot 0{,}5 = 10$ N"), T("Ishqalanishsiz $30^\\circ$ li qiyalikda tezlanish?", "5 m/s²"), T("$m = 10$ kg, $\\alpha = 60^\\circ$. Tayanch reaksiyasi?", "$100 \\cdot 0{,}5 = 50$ N")], "$g = 10\\ \\text{m/s}^2$, $\\sin 30^\\circ = 0{,}5$, $\\cos 30^\\circ \\approx 0{,}87$"),
        B("find", "Yetishmayotganini toping", [T("Ishqalanishsiz qiyalikda $a = 5\\ \\text{m/s}^2$. $\\alpha = ?$", "$30^\\circ$"), T("Jism $45^\\circ$ li qiyalikda tekis sirpanmoqda. $\\mu = ?$", "1"), T("$\\alpha = 30^\\circ$, jism tekis sirpanadi. $\\mu = ?$", "$\\tan 30^\\circ \\approx 0{,}58$")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Qiyalik burchagi ortsa, tayanch reaksiyasi kamayadi.", True), TF("Ishqalanishsiz qiyalikda tezlanish massaga bog‘liq.", False), TF("$\\mu = \\tan\\alpha$ bo‘lsa, jism tekis sirpanadi.", True), TF("Qiya tekislikda tayanch reaksiyasi $mg$ ga teng.", False)]),
        B("life", "Hayotiy masalalar", [T("Chana $30^\\circ$ li tepalikdan ishqalanishsiz tushmoqda. 4 s da qancha yo‘l bosadi?", "$s = at^2/2 = 5 \\cdot 16/2 = 40$ m"), T("50 kg yukni $30^\\circ$ li taxta bo‘ylab ishqalanishsiz tekis ko‘tarish uchun qanday kuch kerak?", "250 N"), T("Nega tog‘ yo‘llari ilon izi qilib quriladi?", "Qiyalik burchagi kichrayadi, kerakli tortish kuchi kamayadi")]),
        B("draw", "Chizing", [T("Qiya tekislikdagi jismni chizing, $mg$, $N$, $F_{ishq}$ kuchlarini va $mg$ ning ikki tashkil etuvchisini ko‘rsating.", "")]),
        B("logic", "Mantiqiy savollar", [T("$\\alpha = 90^\\circ$ bo‘lsa, formula qanday tezlanish beradi?", "$a = g$: erkin tushish"), T("Burchak ortganda ishqalanish kuchi nega kamayadi?", "$N = mg\\cos\\alpha$ kamayadi")]),
    ],
    "cards": [C("Tekislik bo‘ylab tashkil etuvchi", "$mg\\sin\\alpha$"), C("Tekislikka tik tashkil etuvchi", "$mg\\cos\\alpha$"), C("Ishqalanishsiz tezlanish", "$g\\sin\\alpha$"), C("Tekis sirpanish sharti", "$\\mu = \\tan\\alpha$"), C("Qiyalikdagi tayanch reaksiyasi", "$mg\\cos\\alpha$"), C("$\\sin 30^\\circ$", "0,5"), C("Qiya tekislik nimadan yutuq beradi?", "Kuchdan"), C("Ishqalanish kuchi qiyalikda", "$\\mu mg\\cos\\alpha$")],
    "terms": ["qiyalik", "tekislik", "burchak", "sinus", "kosinus", "ishqalanish", "reaksiya", "tezlanish", "sirpanish", "mexanizm"],
    "questions": [
        Q("Ishqalanishsiz $30^\\circ$ li qiyalikda jism tezlanishi? ($g = 10$)", ["5 m/s²", "10 m/s²", "8,7 m/s²", "3 m/s²"], 0, "$g\\sin 30^\\circ$."),
        Q("Qiya tekislikda tayanch reaksiyasi nimaga teng?", ["$mg\\cos\\alpha$", "$mg\\sin\\alpha$", "$mg$", "$mg\\tan\\alpha$"], 0),
        Q("Jismni tekislik bo‘ylab pastga tortuvchi kuch?", ["$mg\\sin\\alpha$", "$mg\\cos\\alpha$", "$\\mu mg$", "$N$"], 0),
        Q("Jism tekis sirpanishi uchun shart?", ["$\\mu = \\tan\\alpha$", "$\\mu = \\sin\\alpha$", "$\\mu = 0$", "$\\mu = \\cos\\alpha$"], 0),
        Q("Burchak ortsa, ishqalanishsiz qiyalikda tezlanish…", ["ortadi", "kamayadi", "o‘zgarmaydi", "nolga teng bo‘ladi"], 0),
        Q("4 kg jism $30^\\circ$ li qiyalikda. Og‘irlik kuchining tekislik bo‘ylab tashkil etuvchisi?", ["20 N", "40 N", "34,8 N", "10 N"], 0, "$40 \\cdot 0{,}5$."),
        Q("Ishqalanishsiz qiyalikda tezlanish massaga…", ["bog‘liq emas", "to‘g‘ri proporsional", "teskari proporsional", "kvadratiga proporsional"], 0),
        Q("$\\alpha = 45^\\circ$, $\\mu = 0{,}5$. Tezlanish? ($\\sin 45^\\circ = \\cos 45^\\circ \\approx 0{,}7$)", ["3,5 m/s²", "7 m/s²", "10,5 m/s²", "0"], 0, "$10(0{,}7 - 0{,}35)$."),
    ],
}

L["9"] = {
    "slides": [
        S("title", "Qiya tekislikda bajarilgan ish. Qiya tekislikning FIK", ["Fizika · 10-sinf", "Qiya tekislik kuchdan yutuq beradi. Ishdan-chi?"]),
        S("content", "Foydali va to‘liq ish", ["Foydali ish — yukni $h$ balandlikka ko‘tarish: $A_f = mgh$", "To‘liq ish — tortish kuchining $l$ yo‘ldagi ishi: $A_t = Fl$", "Ishqalanish tufayli $A_t > A_f$"], visual=scene("incline", "Yuk l uzunlikdagi qiyalik bo‘ylab h balandlikka ko‘tariladi")),
        S("formula", "Mexanikaning oltin qoidasi", ["Hech bir oddiy mexanizm ishdan yutuq bermaydi", "Kuchdan necha marta yutsak, yo‘ldan shuncha marta yutqazamiz", "Ishqalanishsiz: $Fl = mgh$"], "\\dfrac{F}{mg} = \\dfrac{h}{l}", plot([("100/x", "F(l), mg = 100 N, h = 1 m")], [1, 10], "Qiyalik uzunroq bo‘lsa, kerakli kuch kichikroq", "l, m", "F, N")),
        S("formula", "Foydali ish koeffitsiyenti", ["FIK foydali ishning to‘liq ishga nisbati", "Har doim 100 % dan kichik", "Ishqalanish kamaysa, FIK ortadi"], "\\eta = \\dfrac{A_f}{A_t} \\cdot 100\\% = \\dfrac{mgh}{Fl} \\cdot 100\\%", chart(["Foydali ish", "Ishqalanishga", "To‘liq ish"], [600, 200, 800], "J", "To‘liq ish foydali ish va yo‘qotishlardan iborat")),
        S("formula", "FIK burchak orqali", ["$F = mg(\\sin\\alpha + \\mu\\cos\\alpha)$ ekanini hisobga olsak", "Burchak ortsa, FIK ortadi", "$\\mu = 0$ da $\\eta = 100\\%$"], "\\eta = \\dfrac{\\sin\\alpha}{\\sin\\alpha + \\mu\\cos\\alpha}", plot([("sin(x)/(sin(x)+0.2*cos(x))", "μ = 0,2"), ("sin(x)/(sin(x)+0.5*cos(x))", "μ = 0,5")], [0.1, 1.5], "FIK burchak ortishi bilan ortadi", "α, rad", "η", [0, 1])),
        S("example", "Masala", ["$m = 40$ kg yuk $l = 5$ m, $h = 1{,}5$ m qiyalik bo‘ylab $F = 160$ N kuch bilan ko‘tarildi", "$A_f = mgh = 600$ J, $A_t = Fl = 800$ J", "$\\eta = 600/800 = 75\\%$"]),
        S("question", "O‘ylab ko‘ring", ["FIK ni oshirish uchun nima qilish mumkin?", "Nega FIK hech qachon 100 % dan katta bo‘lmaydi?"], note="G‘ildiraklar, moylash, silliq sirt; energiya saqlanish qonuni."),
        S("summary", "Xulosa", ["$A_f = mgh$, $A_t = Fl$", "$\\eta = \\dfrac{mgh}{Fl} \\cdot 100\\%$", "Oddiy mexanizmlar ishdan yutuq bermaydi"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("$m = 20$ kg, $h = 2$ m. Foydali ish?", "400 J"), T("$F = 150$ N, $l = 4$ m. To‘liq ish?", "600 J"), T("$A_f = 450$ J, $A_t = 600$ J. FIK?", "75 %")], "$g = 10\\ \\text{m/s}^2$"),
        B("find", "Yetishmayotganini toping", [T("$\\eta = 80\\%$, $A_t = 500$ J. $A_f = ?$", "400 J"), T("$\\eta = 60\\%$, $A_f = 300$ J. $A_t = ?$", "500 J"), T("$m = 50$ kg, $h = 1$ m, $l = 5$ m, ishqalanish yo‘q. $F = ?$", "100 N")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Qiya tekislik ishdan yutuq beradi.", False), TF("FIK har doim 100 % dan kichik.", True), TF("Ishqalanish kamaysa, FIK ortadi.", True), TF("To‘liq ish foydali ishdan kichik bo‘lishi mumkin.", False)]),
        B("life", "Hayotiy masalalar", [T("Ishchi 60 kg bochkani 3 m uzunlikdagi taxta bo‘ylab 1 m balandlikka 250 N kuch bilan dumalatib chiqardi. FIK?", "$600/750 = 80\\%$"), T("Pandus uzunligi 6 m, balandligi 1 m. Ishqalanishsiz 90 kg aravachani ko‘tarish uchun qanday kuch kerak?", "150 N"), T("Yuqoridagi pandusda aslida 200 N kuch kerak bo‘ldi. FIK?", "$900/1200 = 75\\%$")]),
        B("logic", "Mantiqiy savollar", [T("Bir xil balandlikka ikki xil uzunlikdagi qiyalikdan ko‘tarildi. Foydali ish farq qiladimi?", "Yo‘q, $mgh$ bir xil"), T("FIK 100 % bo‘lishi uchun qanday shart kerak?", "Ishqalanish umuman bo‘lmasligi kerak")]),
        B("create", "Mustaqil ijod", [T("Uyingiz yoki maktabingizdagi qiya tekislikka misol toping, uning uzunligi va balandligini chamalab, kuchdan yutuqni hisoblang.", "")]),
    ],
    "cards": [C("Foydali ish", "$mgh$"), C("To‘liq ish", "$Fl$"), C("FIK formulasi", "$\\eta = A_f/A_t$"), C("Ishning birligi", "Joul"), C("Oddiy mexanizmlar nimadan yutuq bermaydi?", "Ishdan"), C("FIK ni kamaytiruvchi kuch", "Ishqalanish"), C("Kuchdan yutuq", "$l/h$"), C("FIK ning eng katta qiymati", "100 % dan kichik")],
    "terms": ["foydali", "ish", "joul", "mexanizm", "qiyalik", "balandlik", "uzunlik", "ishqalanish", "energiya", "koeffitsiyent"],
    "questions": [
        Q("30 kg yukni 2 m balandlikka ko‘tarishdagi foydali ish? ($g = 10$)", ["600 J", "60 J", "300 J", "15 J"], 0, "$mgh$."),
        Q("$A_f = 300$ J, $A_t = 400$ J. FIK?", ["75 %", "133 %", "25 %", "70 %"], 0),
        Q("Mexanikaning oltin qoidasi nima deydi?", ["Mexanizmlar ishdan yutuq bermaydi", "Kuch doimo saqlanadi", "FIK 100 % ga teng", "Ishqalanish foydali"], 0),
        Q("FIK nima uchun 100 % dan kichik?", ["Ishqalanishni yengishga ish sarflanadi", "Og‘irlik kuchi kamayadi", "Yo‘l qisqaradi", "Massa ortadi"], 0),
        Q("$l = 4$ m, $h = 1$ m, ishqalanish yo‘q. Kuchdan yutuq?", ["4 marta", "2 marta", "1 marta", "0,25 marta"], 0, "$l/h$."),
        Q("$F = 200$ N, $l = 5$ m. To‘liq ish?", ["1000 J", "40 J", "205 J", "100 J"], 0),
        Q("$\\eta = 50\\%$, $A_t = 800$ J. Foydali ish?", ["400 J", "1600 J", "800 J", "50 J"], 0),
        Q("Qiyalik burchagi ortsa (μ o‘zgarmasa), FIK…", ["ortadi", "kamayadi", "o‘zgarmaydi", "nolga teng bo‘ladi"], 0),
    ],
}

if __name__ == "__main__":
    data = json.loads(FILE.read_text(encoding="utf-8"))
    data["lessons"].update(L)
    FILE.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("lessons:", sorted(data["lessons"], key=int))
