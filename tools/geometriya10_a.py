"""Hand-written materials for Geometriya 10 (uz), lessons 1, 2, 4, 6, 8."""
import json
from pathlib import Path

from fizika10_a import B, C, S, T, TF, chart, plot, scene
from fizika10_b import QS

FILE = Path(__file__).resolve().parent.parent / "backend/materials/demo/geometriya-10-uz.json"


def surface(fn, caption, rng=(-2, 2)):
    return {"type": "surface", "fn": fn, "range": list(rng), "caption": caption}


L = {}

L["1"] = {
    "slides": [
        S("title", "Geometriyaning mantiqiy tuzilishi", ["Geometriya · 10-sinf", "Yevklid 2300 yil oldin butun geometriyani bir nechta oddiy tasdiqdan keltirib chiqargan"]),
        S("content", "Geometriya qanday quriladi?", ["Asosiy (ta’riflanmaydigan) tushunchalar: nuqta, to‘g‘ri chiziq, tekislik", "Ta’riflar: yangi tushuncha avvalgilari orqali tushuntiriladi", "Aksiomalar: isbotsiz qabul qilinadigan tasdiqlar", "Teoremalar: isbotlanadigan tasdiqlar"], visual=chart(["Asosiy tushunchalar", "Aksiomalar", "Ta’riflar", "Teoremalar"], [1, 2, 3, 4], "", "Geometriya binosi poydevordan yuqoriga quriladi")),
        S("content", "Aksioma va teorema", ["Aksioma: «Ixtiyoriy ikki nuqtadan yagona to‘g‘ri chiziq o‘tadi»", "Teorema: shart («agar…») va xulosadan («u holda…») iborat", "Isbot — aksiomalar va avval isbotlangan teoremalarga tayangan mulohazalar zanjiri"]),
        S("content", "To‘g‘ri va teskari teorema", ["To‘g‘ri: agar $A$ bo‘lsa, u holda $B$", "Teskari: agar $B$ bo‘lsa, u holda $A$ — har doim ham to‘g‘ri emas", "Misol: «Vertikal burchaklar teng» to‘g‘ri, «teng burchaklar vertikal» noto‘g‘ri"], visual=scene("triangle", "Pifagor teoremasi va unga teskari teorema ikkalasi ham to‘g‘ri")),
        S("content", "Isbotlash usullari", ["To‘g‘ridan-to‘g‘ri isbot: shartdan xulosaga", "Teskarisini faraz qilish: xulosa noto‘g‘ri deb olinadi va ziddiyatga kelinadi", "Qarshi misol: tasdiqni rad etish uchun bitta misol yetarli"]),
        S("formula", "Planimetriyadan eslatma", ["Uchburchak burchaklari yig‘indisi $180^\\circ$", "Pifagor teoremasi: $c^2 = a^2 + b^2$", "Uchburchak yuzi: $S = \\dfrac12 ah$"], "a^2 + b^2 = c^2", plot([("(25-x^2)^0.5", "c = 5: a² + b² = 25")], [0, 5], "Gipotenuzasi 5 bo‘lgan barcha to‘g‘ri burchakli uchburchaklar katetlari", "a", "b")),
        S("question", "O‘ylab ko‘ring", ["«Har qanday kvadrat romb» — to‘g‘rimi? Teskarisi-chi?", "Nega aksiomalar isbotlanmaydi?"], note="To‘g‘ri; teskarisi noto‘g‘ri. Isbot biror narsaga tayanishi kerak — poydevor aksiomalardir."),
        S("summary", "Xulosa", ["Asosiy tushunchalar → aksiomalar → ta’riflar → teoremalar", "Teskari teorema alohida isbot talab qiladi", "Isbot usullari: to‘g‘ridan-to‘g‘ri va teskarisini faraz qilish"]),
    ],
    "worksheet": [
        B("match", "Juftini toping", [T("Isbotsiz qabul qilinadi", "Aksioma"), T("Isbotlanadi", "Teorema"), T("Tushuncha mazmunini ochadi", "Ta’rif"), T("Teoremadan bevosita kelib chiqadi", "Natija")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Nuqta — ta’riflanmaydigan asosiy tushuncha.", True), TF("Har qanday teoremaning teskarisi ham to‘g‘ri.", False), TF("Tasdiqni rad etish uchun bitta qarshi misol yetarli.", True), TF("Aksiomalar teoremalar yordamida isbotlanadi.", False)]),
        B("logic", "Teskari teoremani tuzing va to‘g‘riligini aniqlang", [T("Agar to‘rtburchak kvadrat bo‘lsa, uning diagonallari teng.", "Teskarisi noto‘g‘ri (to‘g‘ri to‘rtburchak)"), T("Agar uchburchak teng yonli bo‘lsa, asosidagi burchaklari teng.", "Teskarisi to‘g‘ri"), T("Agar son 4 ga bo‘linsa, u juft.", "Teskarisi noto‘g‘ri (6)")]),
        B("calc", "Planimetriyani eslaymiz", [T("Katetlari 6 va 8. Gipotenuza?", "10"), T("Uchburchakning ikki burchagi $50^\\circ$ va $70^\\circ$. Uchinchisi?", "$60^\\circ$"), T("Asosi 10, balandligi 6 bo‘lgan uchburchak yuzi?", "30")]),
        B("create", "Mustaqil ijod", [T("Teskarisini faraz qilish usuli bilan isbotlang: «Bir to‘g‘ri chiziqqa perpendikulyar ikki to‘g‘ri chiziq (tekislikda) kesishmaydi».", "Kesishsa, uchburchakda ikkita to‘g‘ri burchak bo‘lar edi")]),
    ],
    "cards": [C("Isbotsiz qabul qilinadigan tasdiq", "Aksioma"), C("Isbotlanadigan tasdiq", "Teorema"), C("«Negizlar» asari muallifi", "Yevklid"), C("Teorema qismlari", "Shart va xulosa"), C("Tasdiqni rad etuvchi misol", "Qarshi misol"), C("Asosiy tushunchalar", "Nuqta, to‘g‘ri chiziq, tekislik"), C("Tekislikdagi geometriya", "Planimetriya"), C("Fazodagi geometriya", "Stereometriya")],
    "terms": ["aksioma", "teorema", "isbot", "tarif", "nuqta", "tekislik", "yevklid", "xulosa", "mantiq", "shart"],
    "questions": QS(r"""
Isbotsiz qabul qilinadigan tasdiq? | Aksioma | Teorema | Ta’rif | Natija
Isbotlanishi kerak bo‘lgan tasdiq? | Teorema | Aksioma | Ta’rif | Asosiy tushuncha
Geometriyaning asosiy tushunchalari? | Nuqta, to‘g‘ri chiziq, tekislik | Uchburchak, kvadrat, doira | Burchak, kesma, nur | Teorema, aksioma, ta’rif
«Negizlar» asarining muallifi? | Yevklid | Pifagor | Arximed | Fales
Teorema qanday qismlardan iborat? | Shart va xulosa | Ta’rif va aksioma | Chizma va formula | Savol va javob
Teskari teorema qanday hosil qilinadi? | Shart va xulosa o‘rni almashtiriladi | Shart inkor qilinadi | Xulosa inkor qilinadi | Teorema takrorlanadi
«Vertikal burchaklar teng» teoremasining teskarisi… | noto‘g‘ri | to‘g‘ri | aksioma | ta’rif
Teskarisini faraz qilish usulida nima qilinadi? | Xulosa noto‘g‘ri deb faraz qilinib, ziddiyatga kelinadi | Shart o‘zgartiriladi | Chizma o‘lchanadi | Misollar sanab chiqiladi
Tasdiqning noto‘g‘riligini ko‘rsatish uchun nima yetarli? | Bitta qarshi misol | O‘nta misol | Chizma | Aksioma
Tekislikdagi shakllarni o‘rganuvchi bo‘lim? | Planimetriya | Stereometriya | Trigonometriya | Algebra
Fazodagi shakllarni o‘rganuvchi bo‘lim? | Stereometriya | Planimetriya | Topologiya | Arifmetika
Ikki nuqtadan nechta to‘g‘ri chiziq o‘tadi? | Faqat bitta | Ikkita | Cheksiz ko‘p | Hech qancha
Katetlari 5 va 12 bo‘lgan uchburchak gipotenuzasi? | 13 | 17 | 7 | 15
Uchburchak ichki burchaklari yig‘indisi? | $180^\circ$ | $360^\circ$ | $90^\circ$ | $270^\circ$
«Agar to‘rtburchak romb bo‘lsa, diagonallari perpendikulyar». Teskarisi… | noto‘g‘ri | to‘g‘ri | aksioma | ma’nosiz
Teoremadan bevosita kelib chiqadigan tasdiq? | Natija | Aksioma | Ta’rif | Gipoteza
Yordamchi teorema qanday ataladi? | Lemma | Aksioma | Postulat | Natija
Tomonlari 3, 4, 5 bo‘lgan uchburchak… | to‘g‘ri burchakli | o‘tkir burchakli | o‘tmas burchakli | teng yonli
«Har qanday kvadrat to‘g‘ri to‘rtburchak» tasdig‘i… | to‘g‘ri | noto‘g‘ri | teskarisi ham to‘g‘ri | aksioma
Yevklidning beshinchi postulati nima haqida? | Parallel to‘g‘ri chiziqlar | Aylana | To‘g‘ri burchak | Nuqta
"""),
}

L["2"] = {
    "slides": [
        S("title", "Geometrik masalalar va ularni yechish usullari", ["Geometriya · 10-sinf", "Hisoblash, isbotlash va yasash — uch xil masala"]),
        S("content", "Masala turlari", ["Hisoblashga doir: uzunlik, burchak, yuzni topish", "Isbotlashga doir: tasdiqni asoslash", "Yasashga doir: sirkul va chizg‘ich bilan shakl yasash"]),
        S("content", "Yechish bosqichlari", ["1. Shartni tahlil qilish, chizma chizish", "2. Reja tuzish: qaysi teorema, qaysi formula", "3. Yechish va javobni tekshirish"], visual=scene("triangle", "Yaxshi chizma — masalaning yarmi")),
        S("formula", "Asosiy formulalar", ["Sinuslar teoremasi: $\\dfrac{a}{\\sin A} = \\dfrac{b}{\\sin B} = 2R$", "Kosinuslar teoremasi: $c^2 = a^2 + b^2 - 2ab\\cos C$", "Yuz: $S = \\dfrac12 ab\\sin C$, Geron formulasi"], "c^2 = a^2 + b^2 - 2ab\\cos C", plot([("(25-24*cos(x))^0.5", "c(C), a = 3, b = 4")], [0, 3.1416], "Burchak ortsa, qarshisidagi tomon uzayadi: 1 dan 7 gacha", "C, rad", "c")),
        S("content", "Algebraik usul", ["Noma’lum $x$ bilan belgilanadi", "Teoremalar asosida tenglama tuziladi", "Misol: to‘g‘ri to‘rtburchak perimetri 28, diagonali 10 → tomonlari 6 va 8"], visual=plot([("x^2+(14-x)^2", "d² = x² + (14 − x)²"), ("100", "d² = 100")], [0, 14], "Kesishish nuqtalari x = 6 va x = 8", "x", "d²")),
        S("content", "Yuzlar va o‘xshashlik usuli", ["Yuzlar usuli: bir shaklning yuzini ikki xil ifodalash", "O‘xshashlik usuli: o‘xshash uchburchaklar tomonlari proporsional", "Yuzlar nisbati o‘xshashlik koeffitsiyenti kvadratiga teng"], visual=plot([("x^2", "S nisbati = k²")], [0, 4], "Tomonlar 2 marta kattalashsa, yuz 4 marta ortadi", "k", "S")),
        S("example", "Misol", ["Tomonlari 13, 14, 15 bo‘lgan uchburchak yuzi?", "$p = 21$, $S = \\sqrt{21 \\cdot 8 \\cdot 7 \\cdot 6} = 84$", "14 ga tushirilgan balandlik: $h = 2S/14 = 12$"]),
        S("summary", "Xulosa", ["Chizma → reja → yechim → tekshirish", "Usullar: algebraik, yuzlar, o‘xshashlik, koordinatalar, vektorlar", "Sinuslar va kosinuslar teoremasi — asosiy qurol"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("$a = 5$, $b = 8$, $C = 60^\\circ$. $c = ?$", "7"), T("$a = 6$, $b = 10$, $C = 30^\\circ$. Yuz?", "15"), T("Tomonlari 5, 5, 6 bo‘lgan uchburchak yuzi?", "12")]),
        B("find", "Algebraik usul", [T("To‘g‘ri to‘rtburchak yuzi 48, bir tomoni ikkinchisidan 2 ga uzun. Tomonlari?", "6 va 8"), T("To‘g‘ri burchakli uchburchakda gipotenuza 10, bir katet ikkinchisidan 2 ga uzun. Katetlar?", "6 va 8"), T("Romb diagonallari 3 : 4 nisbatda, tomoni 10. Diagonallari?", "12 va 16")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("O‘xshash uchburchaklar yuzlari nisbati $k^2$ ga teng.", True), TF("Kosinuslar teoremasi faqat to‘g‘ri burchakli uchburchak uchun.", False), TF("$C = 90^\\circ$ da kosinuslar teoremasi Pifagor teoremasiga aylanadi.", True), TF("Uchburchak tomonlari 2, 3, 6 bo‘lishi mumkin.", False)]),
        B("life", "Hayotiy masalalar", [T("Daraxt soyasi 12 m, 1,5 m tayoq soyasi 2 m. Daraxt balandligi?", "9 m"), T("Ikki yo‘l $60^\\circ$ burchak ostida ajraladi. Birida 3 km, ikkinchisida 8 km yurgan sayyohlar orasidagi masofa?", "7 km"), T("Narvon 5 m, devordan 3 m uzoqda. Qancha balandlikka yetadi?", "4 m")]),
        B("draw", "Yasang", [T("Sirkul va chizg‘ich yordamida kesmaning o‘rta perpendikulyarini yasang.", ""), T("Berilgan burchak bissektrisasini yasang.", "")]),
    ],
    "cards": [C("Kosinuslar teoremasi", "$c^2 = a^2+b^2-2ab\\cos C$"), C("Sinuslar teoremasi", "$a/\\sin A = 2R$"), C("Yuz (ikki tomon va burchak)", "$\\frac12 ab\\sin C$"), C("Geron formulasi", "$\\sqrt{p(p-a)(p-b)(p-c)}$"), C("O‘xshash shakllar yuzlari nisbati", "$k^2$"), C("Yasash asboblari", "Sirkul va chizg‘ich"), C("13, 14, 15 uchburchak yuzi", "84"), C("Noma’lumni $x$ deb olish", "Algebraik usul")],
    "terms": ["masala", "chizma", "sinus", "kosinus", "yasash", "isbot", "geron", "sirkul", "nisbat", "yuz"],
    "questions": QS(r"""
Geometrik masalalarning uch turi? | Hisoblash, isbotlash, yasash | Oson, o‘rta, qiyin | Og‘zaki, yozma, test | Tekis, fazoviy, aralash
Kosinuslar teoremasi? | $c^2 = a^2 + b^2 - 2ab\cos C$ | $c^2 = a^2 + b^2 + 2ab\cos C$ | $c = a + b - 2ab\cos C$ | $c^2 = a^2 - b^2$
Sinuslar teoremasi? | $\dfrac{a}{\sin A} = \dfrac{b}{\sin B}$ | $a\sin A = b\sin B$ | $\dfrac{a}{\cos A} = \dfrac{b}{\cos B}$ | $a + \sin A = b + \sin B$
$a = 3$, $b = 5$, $C = 120^\circ$. $c$? | 7 | $\sqrt{19}$ | 8 | 4
$a = 4$, $b = 6$, $C = 30^\circ$. Yuz? | 6 | 12 | 24 | $6\sqrt3$
Tomonlari 3, 4, 5 bo‘lgan uchburchak yuzi? | 6 | 12 | 10 | 7,5
Tomonlari 6, 8, 10 bo‘lgan uchburchakka tashqi chizilgan aylana radiusi? | 5 | 4 | 10 | 2
O‘xshash uchburchaklar tomonlari 1 : 3 nisbatda. Yuzlari nisbati? | 1 : 9 | 1 : 3 | 1 : 6 | 1 : 27
Yasashga doir masalalarda qaysi asboblar ishlatiladi? | Sirkul va darajasiz chizg‘ich | Transportir | Kalkulyator | Faqat chizg‘ich
Teng tomonli uchburchak tomoni 4. Yuzi? | $4\sqrt3$ | 8 | 16 | $2\sqrt3$
To‘g‘ri to‘rtburchak tomonlari 5 va 12. Diagonali? | 13 | 17 | 60 | 7
Romb diagonallari 6 va 8. Tomoni? | 5 | 7 | 10 | 14
Romb diagonallari 6 va 8. Yuzi? | 24 | 48 | 14 | 12
$a = 10$, $\sin A = 0{,}5$. Tashqi chizilgan aylana radiusi? | 10 | 5 | 20 | 2,5
Uchburchak tomonlari bo‘la olmaydigan uchlik? | 2, 3, 6 | 3, 4, 5 | 5, 5, 8 | 7, 8, 9
2 m tayoq soyasi 3 m, bino soyasi 18 m. Bino balandligi? | 12 m | 27 m | 9 m | 6 m
Tomonlari 13, 14, 15 uchburchakning yarim perimetri? | 21 | 42 | 14 | 84
Kosinuslar teoremasi $C = 90^\circ$ da qaysi teoremaga aylanadi? | Pifagor teoremasiga | Sinuslar teoremasiga | Fales teoremasiga | Geron formulasiga
Teng yonli uchburchak yon tomoni 10, asosi 12. Asosga tushirilgan balandlik? | 8 | 6 | 10 | $2\sqrt{11}$
To‘g‘ri burchakli uchburchakka ichki chizilgan aylana radiusi (katetlar 3 va 4)? | 1 | 2 | 2,5 | 0,5
"""),
}

L["4"] = {
    "slides": [
        S("title", "Stereometriyaning asosiy tushunchalari", ["Geometriya · 10-sinf", "Tekislikdan fazoga: uchinchi o‘lchov qo‘shiladi"]),
        S("content", "Stereometriya nima?", ["Fazodagi shakllar xossalarini o‘rganadi", "Asosiy tushunchalar: nuqta, to‘g‘ri chiziq, tekislik", "Tekisliklar yunon harflari bilan belgilanadi: $\\alpha$, $\\beta$, $\\gamma$"], visual=surface("0.4*x+0.2*y", "Tekislik fazoda cheksiz davom etadi")),
        S("content", "Stereometriya aksiomalari", ["A1. Bir to‘g‘ri chiziqda yotmagan uch nuqtadan yagona tekislik o‘tadi", "A2. To‘g‘ri chiziqning ikki nuqtasi tekislikda yotsa, butun to‘g‘ri chiziq shu tekislikda yotadi", "A3. Ikki tekislik umumiy nuqtaga ega bo‘lsa, ular shu nuqtadan o‘tuvchi to‘g‘ri chiziq bo‘ylab kesishadi"], visual=surface("abs(x)", "Ikki tekislik to‘g‘ri chiziq bo‘ylab kesishadi")),
        S("content", "Aksiomalardan natijalar", ["To‘g‘ri chiziq va unda yotmagan nuqtadan yagona tekislik o‘tadi", "Kesishuvchi ikki to‘g‘ri chiziqdan yagona tekislik o‘tadi", "Parallel ikki to‘g‘ri chiziqdan yagona tekislik o‘tadi"]),
        S("content", "Hayotdan misollar", ["Uch oyoqli kursi liqillamaydi: uch nuqta — bitta tekislik", "To‘rt oyoqli stol liqillashi mumkin: to‘rtinchi nuqta tekislikda yotmasligi mumkin", "Eshik ikki oshiq-moshiq va qulf bilan mahkamlanadi"], visual=chart(["1 nuqta", "2 nuqta", "3 nuqta (bir chiziqda emas)"], [0, 0, 1], "", "Faqat uch nuqta tekislikni yagona aniqlaydi (1 = ha)")),
        S("content", "Belgilashlar", ["$A \\in \\alpha$ — nuqta tekislikda yotadi", "$a \\subset \\alpha$ — to‘g‘ri chiziq tekislikda yotadi", "$\\alpha \\cap \\beta = c$ — tekisliklar $c$ to‘g‘ri chiziq bo‘ylab kesishadi"]),
        S("question", "O‘ylab ko‘ring", ["To‘rt nuqta doim bir tekislikda yotadimi?", "Uchta to‘g‘ri chiziq juft-juft kesishsa, ular bir tekislikda yotadimi?"], note="Yo‘q (tetraedr uchlari). Kesishish nuqtalari har xil bo‘lsa — ha; bir nuqtada kesishsa — shart emas."),
        S("summary", "Xulosa", ["Uch nuqta → yagona tekislik", "Ikki nuqtasi tekislikda → to‘g‘ri chiziq tekislikda", "Ikki tekislik to‘g‘ri chiziq bo‘ylab kesishadi"]),
    ],
    "worksheet": [
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Ixtiyoriy uch nuqtadan yagona tekislik o‘tadi.", False), TF("Ikki tekislik faqat bitta umumiy nuqtaga ega bo‘lishi mumkin.", False), TF("Kesishuvchi ikki to‘g‘ri chiziq yagona tekislikni aniqlaydi.", True), TF("To‘rt nuqta har doim bir tekislikda yotadi.", False)]),
        B("match", "Belgilarni o‘qing", [T("$A \\in \\alpha$", "A nuqta α tekislikda yotadi"), T("$a \\subset \\alpha$", "a to‘g‘ri chiziq α da yotadi"), T("$\\alpha \\cap \\beta = c$", "Tekisliklar c bo‘ylab kesishadi"), T("$B \\notin \\alpha$", "B nuqta α da yotmaydi")]),
        B("logic", "Mantiqiy savollar", [T("Bir to‘g‘ri chiziqda yotgan uch nuqtadan nechta tekislik o‘tadi?", "Cheksiz ko‘p"), T("To‘g‘ri chiziqning bir nuqtasi tekislikda yotadi, ikkinchisi yotmaydi. Umumiy nuqtalar soni?", "Bitta"), T("Bir tekislikda yotmagan 4 nuqta nechta tekislikni aniqlaydi?", "4 ta (tetraedr yoqlari)")]),
        B("life", "Hayotiy masalalar", [T("Fotoapparat shtativi nega uch oyoqli?", "Uch nuqta har doim bitta tekislikda yotadi, liqillamaydi"), T("Duradgor taxta tekisligini qanday tekshiradi?", "To‘g‘ri chizg‘ichni turli yo‘nalishda qo‘yib: A2 aksioma"), T("Xona devori va poli qanday shakl bo‘ylab kesishadi?", "To‘g‘ri chiziq bo‘ylab")]),
        B("draw", "Chizing", [T("Kesishuvchi ikki tekislikni va ularning kesishish chizig‘ini chizing.", ""), T("Kub chizing va uning bitta yog‘ida yotuvchi 4 nuqtani belgilang.", "")]),
    ],
    "cards": [C("Fazodagi geometriya", "Stereometriya"), C("Tekislikni aniqlovchi nuqtalar soni", "Uchta (bir chiziqda emas)"), C("Ikki tekislik kesishmasi", "To‘g‘ri chiziq"), C("$\\in$", "Tegishli"), C("$\\subset$", "Yotadi (qism to‘plam)"), C("$\\cap$", "Kesishma"), C("Tekisliklar belgilanishi", "Yunon harflari"), C("Liqillamaydigan kursi", "Uch oyoqli")],
    "terms": ["tekislik", "fazo", "nuqta", "aksioma", "kesishma", "stereometriya", "chiziq", "tetraedr", "kub", "yotadi"],
    "questions": QS(r"""
Stereometriya nimani o‘rganadi? | Fazodagi shakllarni | Tekislikdagi shakllarni | Sonlarni | Funksiyalarni
Yagona tekislik o‘tishi uchun uch nuqta qanday bo‘lishi kerak? | Bir to‘g‘ri chiziqda yotmasligi kerak | Bir to‘g‘ri chiziqda yotishi kerak | Ustma-ust tushishi kerak | Ixtiyoriy
Ikki tekislik umumiy nuqtaga ega bo‘lsa, ular… | to‘g‘ri chiziq bo‘ylab kesishadi | bir nuqtada kesishadi | ustma-ust tushadi | kesishmaydi
To‘g‘ri chiziqning ikki nuqtasi tekislikda yotsa… | butun to‘g‘ri chiziq tekislikda yotadi | faqat shu ikki nuqta yotadi | to‘g‘ri chiziq tekislikni kesadi | to‘g‘ri chiziq parallel
Bir to‘g‘ri chiziqda yotgan uch nuqtadan nechta tekislik o‘tadi? | Cheksiz ko‘p | Bitta | Uchta | Hech qancha
Kesishuvchi ikki to‘g‘ri chiziqdan nechta tekislik o‘tadi? | Bitta | Ikkita | Cheksiz ko‘p | Hech qancha
To‘g‘ri chiziq va unda yotmagan nuqtadan nechta tekislik o‘tadi? | Bitta | Ikkita | Cheksiz ko‘p | Hech qancha
$A \in \alpha$ yozuvi nimani bildiradi? | A nuqta α tekislikda yotadi | A nuqta α da yotmaydi | A tekislik α ga parallel | A va α kesishadi
Tekisliklar odatda qanday belgilanadi? | Yunon harflari bilan | Raqamlar bilan | Katta lotin harflari bilan | Rim raqamlari bilan
Bir tekislikda yotmagan to‘rt nuqta nechta tekislik aniqlaydi? | 4 | 1 | 3 | 6
Uch oyoqli kursi nega liqillamaydi? | Uch nuqtadan doim tekislik o‘tadi | U og‘ir | Oyoqlari qisqa | Pol tekis
To‘g‘ri chiziq tekislik bilan nechta umumiy nuqtaga ega bo‘lishi mumkin? | 0, 1 yoki cheksiz ko‘p | Faqat 1 | Faqat 2 | 0 yoki 2
Parallel ikki to‘g‘ri chiziqdan nechta tekislik o‘tadi? | Bitta | Ikkita | Cheksiz ko‘p | Hech qancha
Bitta to‘g‘ri chiziqdan nechta tekislik o‘tadi? | Cheksiz ko‘p | Bitta | Ikkita | Hech qancha
Kubning nechta yog‘i bor? | 6 | 8 | 12 | 4
Kubning nechta qirrasi bor? | 12 | 6 | 8 | 10
Kubning nechta uchi bor? | 8 | 6 | 12 | 4
$\alpha \cap \beta = c$ yozuvi? | Tekisliklar c to‘g‘ri chiziq bo‘ylab kesishadi | Tekisliklar parallel | c nuqta ikkala tekislikda | Tekisliklar teng
Fazoning asosiy shakllari? | Nuqta, to‘g‘ri chiziq, tekislik | Kub, shar, silindr | Kesma, nur, burchak | Uchburchak, doira
Uch tekislik eng ko‘pi bilan fazoni nechta qismga bo‘ladi? | 8 | 6 | 4 | 7
"""),
}

L["6"] = {
    "slides": [
        S("title", "Fazoda to‘g‘ri chiziqlar va tekisliklar", ["Geometriya · 10-sinf", "Ikki to‘g‘ri chiziq kesishmaydi ham, parallel ham emas — shunday bo‘lishi mumkinmi?"]),
        S("content", "Ikki to‘g‘ri chiziqning o‘zaro vaziyati", ["Kesishadi: bitta umumiy nuqta, bir tekislikda", "Parallel: bir tekislikda yotadi va kesishmaydi", "Ayqash: bir tekislikda yotmaydi (ko‘prik va uning ostidagi yo‘l)"], visual=chart(["Kesishuvchi", "Parallel", "Ayqash"], [1, 0, 0], "", "Umumiy nuqtalar soni")),
        S("content", "To‘g‘ri chiziq va tekislik", ["Tekislikda yotadi: cheksiz ko‘p umumiy nuqta", "Kesadi: bitta umumiy nuqta", "Parallel: umumiy nuqta yo‘q"], visual=surface("0.3*x", "Tekislik va unga nisbatan to‘g‘ri chiziqlar")),
        S("content", "Parallellik alomati", ["Agar tekislikda yotmagan to‘g‘ri chiziq shu tekislikdagi biror to‘g‘ri chiziqqa parallel bo‘lsa", "u holda u tekislikning o‘ziga ham parallel", "$a \\parallel b$, $b \\subset \\alpha$, $a \\not\\subset \\alpha \\Rightarrow a \\parallel \\alpha$"]),
        S("content", "Ikki tekislikning o‘zaro vaziyati", ["Kesishadi: to‘g‘ri chiziq bo‘ylab", "Parallel: umumiy nuqtasi yo‘q (pol va shift)", "Alomat: bir tekislikdagi kesishuvchi ikki to‘g‘ri chiziq ikkinchisidagi ikki to‘g‘ri chiziqqa parallel bo‘lsa"], visual=surface("1", "Parallel tekisliklar: pol va shift kabi")),
        S("content", "Kubda ko‘ramiz", ["$AB \\parallel DC \\parallel A_1B_1 \\parallel D_1C_1$", "$AB$ va $CC_1$ — ayqash", "$AB \\parallel$ tekislik $A_1B_1C_1D_1$"], visual=chart(["Yoqlar", "Uchlar", "Qirralar"], [6, 8, 12], "", "Kub elementlari")),
        S("content", "Ayqash to‘g‘ri chiziqlar orasidagi burchak", ["Bir nuqtadan ularga parallel to‘g‘ri chiziqlar o‘tkaziladi", "Shu to‘g‘ri chiziqlar orasidagi burchak izlangan burchak", "Kubda $AB$ va $B_1C_1$ orasidagi burchak $90^\\circ$"]),
        S("summary", "Xulosa", ["To‘g‘ri chiziqlar: kesishuvchi, parallel, ayqash", "To‘g‘ri chiziq va tekislik: yotadi, kesadi, parallel", "Tekisliklar: kesishadi yoki parallel"]),
    ],
    "worksheet": [
        B("find", "Kubda aniqlang ($ABCDA_1B_1C_1D_1$)", [T("$AB$ va $C_1D_1$", "Parallel"), T("$AA_1$ va $BC$", "Ayqash"), T("$AB$ va $BC$", "Kesishuvchi"), T("$AC$ va $B_1D_1$", "Ayqash")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Fazoda kesishmaydigan to‘g‘ri chiziqlar har doim parallel.", False), TF("Ayqash to‘g‘ri chiziqlar bir tekislikda yotmaydi.", True), TF("Parallel tekisliklarning umumiy nuqtasi yo‘q.", True), TF("Tekislikka parallel to‘g‘ri chiziq shu tekislikdagi har qanday to‘g‘ri chiziqqa parallel.", False)]),
        B("calc", "Burchakni toping (kubda)", [T("$AB$ va $A_1D_1$ orasidagi burchak", "$90^\\circ$"), T("$AB$ va $A_1C_1$ orasidagi burchak", "$45^\\circ$"), T("$AB_1$ va $BC_1$ orasidagi burchak", "$60^\\circ$")]),
        B("life", "Hayotdan misollar", [T("Parallel tekisliklarga misol keltiring.", "Pol va shift, kitob muqovalari"), T("Ayqash to‘g‘ri chiziqlarga misol keltiring.", "Ko‘prik va uning ostidan o‘tgan yo‘l"), T("Tekislikka parallel to‘g‘ri chiziqqa misol keltiring.", "Shiftdagi lampa trubkasi va pol")]),
        B("draw", "Chizing", [T("Kub chizing, bir juft parallel, bir juft kesishuvchi va bir juft ayqash qirrani turli rangda ajrating.", "")]),
        B("logic", "Mantiqiy savollar", [T("$a \\parallel b$ va $b \\parallel c$. $a$ va $c$ haqida nima deyish mumkin?", "$a \\parallel c$"), T("Ikki to‘g‘ri chiziq uchinchisiga ayqash bo‘lsa, ular o‘zaro qanday bo‘lishi mumkin?", "Istalgan: kesishuvchi, parallel yoki ayqash")]),
    ],
    "cards": [C("Bir tekislikda yotmaydigan to‘g‘ri chiziqlar", "Ayqash"), C("Bir tekislikda, kesishmaydi", "Parallel"), C("Pol va shift", "Parallel tekisliklar"), C("To‘g‘ri chiziq va tekislik, 1 umumiy nuqta", "Kesadi"), C("Umumiy nuqtasi yo‘q tekisliklar", "Parallel"), C("Kub qirralari soni", "12"), C("$a \\parallel b$, $b \\parallel c$", "$a \\parallel c$"), C("Ko‘prik va ostidagi yo‘l", "Ayqash")],
    "terms": ["parallel", "ayqash", "tekislik", "kesishadi", "kub", "qirra", "burchak", "fazo", "alomat", "yoq"],
    "questions": QS(r"""
Bir tekislikda yotmaydigan to‘g‘ri chiziqlar? | Ayqash | Parallel | Kesishuvchi | Perpendikulyar
Fazoda ikki to‘g‘ri chiziqning nechta o‘zaro vaziyati bor? | 3 | 2 | 4 | 1
Parallel to‘g‘ri chiziqlar… | bir tekislikda yotadi va kesishmaydi | bir tekislikda yotmaydi | bir nuqtada kesishadi | ustma-ust tushadi
To‘g‘ri chiziq tekislikka parallel bo‘lsa, umumiy nuqtalari soni? | 0 | 1 | 2 | Cheksiz ko‘p
Ikki tekislik qanday joylashishi mumkin? | Kesishadi yoki parallel | Faqat kesishadi | Ayqash | Faqat parallel
To‘g‘ri chiziq va tekislik parallelligi alomati? | To‘g‘ri chiziq tekislikdagi biror to‘g‘ri chiziqqa parallel | To‘g‘ri chiziq tekislikni kesadi | To‘g‘ri chiziq tekislikda yotadi | To‘g‘ri chiziq tekislikka perpendikulyar
Kub $ABCDA_1B_1C_1D_1$ da $AB$ va $CC_1$… | ayqash | parallel | kesishadi | ustma-ust
Kubda $AB$ va $D_1C_1$… | parallel | ayqash | kesishadi | perpendikulyar
Kubda $AB$ va $AD$… | kesishadi | parallel | ayqash | ustma-ust
Kubda $AB$ qirra qaysi tekislikka parallel? | $A_1B_1C_1D_1$ | $ABCD$ | $ABB_1A_1$ | $ADD_1A_1$
Kubning qarama-qarshi yoqlari… | parallel | kesishadi | ayqash | perpendikulyar
$a \parallel b$, $b \parallel c$ bo‘lsa… | $a \parallel c$ | $a \perp c$ | $a$ va $c$ ayqash | $a$ va $c$ kesishadi
Ayqash to‘g‘ri chiziqlar orasidagi burchak qanday topiladi? | Bir nuqtadan ularga parallel to‘g‘ri chiziqlar o‘tkazib | Ular kesishgan nuqtada | Transportir bilan bevosita | Topib bo‘lmaydi
Kubda $AB$ va $B_1C_1$ orasidagi burchak? | $90^\circ$ | $45^\circ$ | $60^\circ$ | $0^\circ$
Kubda $AB$ va $A_1C_1$ orasidagi burchak? | $45^\circ$ | $90^\circ$ | $60^\circ$ | $30^\circ$
Kubda $AB_1$ va $BC_1$ orasidagi burchak? | $60^\circ$ | $90^\circ$ | $45^\circ$ | $30^\circ$
Parallel ikki tekislikni uchinchi tekislik kessa, kesishish chiziqlari… | parallel | kesishadi | ayqash | perpendikulyar
Kubda bitta qirraga nechta qirra parallel? | 3 | 4 | 2 | 7
Kubda bitta qirraga nechta qirra ayqash? | 4 | 3 | 8 | 2
Tekislikda yotmagan nuqtadan shu tekislikka parallel nechta tekislik o‘tadi? | Bitta | Cheksiz ko‘p | Ikkita | Hech qancha
"""),
}

L["8"] = {
    "slides": [
        S("title", "Fazoviy geometrik shakllar. Ko‘pyoqlar", ["Geometriya · 10-sinf", "Piramidalar, kristallar, futbol to‘pi — barchasi ko‘pyoq"]),
        S("content", "Ko‘pyoq nima?", ["Sirti chekli sondagi ko‘pburchaklardan iborat jism", "Yoqlar — ko‘pburchaklar, qirralar — ularning tomonlari, uchlar", "Qavariq ko‘pyoq har bir yog‘i tekisligining bir tomonida yotadi"], visual=chart(["Tetraedr", "Kub", "Oktaedr", "Dodekaedr", "Ikosaedr"], [4, 6, 8, 12, 20], "", "Muntazam ko‘pyoqlarning yoqlari soni")),
        S("formula", "Eyler formulasi", ["Har qanday qavariq ko‘pyoq uchun o‘rinli", "$U$ — uchlar, $Q$ — qirralar, $Y$ — yoqlar soni", "Kub: $8 - 12 + 6 = 2$"], "U - Q + Y = 2", chart(["Uchlar", "Qirralar", "Yoqlar"], [8, 12, 6], "", "Kub: 8 − 12 + 6 = 2")),
        S("content", "Prizma", ["Ikki asosi teng ko‘pburchak, yon yoqlari parallelogramm", "To‘g‘ri prizma: yon qirralari asosga perpendikulyar", "$n$ burchakli prizma: $2n$ uch, $3n$ qirra, $n + 2$ yoq"], visual=plot([("2*x", "uchlar"), ("3*x", "qirralar"), ("x+2", "yoqlar")], [3, 10], "n burchakli prizma elementlari soni", "n", "")),
        S("content", "Piramida", ["Asosi ko‘pburchak, yon yoqlari umumiy uchli uchburchaklar", "Muntazam piramida: asosi muntazam ko‘pburchak, balandligi asos markaziga tushadi", "$n$ burchakli piramida: $n + 1$ uch, $2n$ qirra, $n + 1$ yoq"], visual=surface("2-abs(x)-abs(y)", "Piramida shakli: uchdan asosga tomon kengayadi")),
        S("content", "Muntazam ko‘pyoqlar", ["Barcha yoqlari teng muntazam ko‘pburchak, har uchida bir xil sonda qirra", "Faqat 5 ta: tetraedr, kub (geksaedr), oktaedr, dodekaedr, ikosaedr", "Ular Platon jismlari deb ataladi"], visual=chart(["Tetraedr", "Kub", "Oktaedr", "Dodekaedr", "Ikosaedr"], [6, 12, 12, 30, 30], "", "Muntazam ko‘pyoqlarning qirralari soni")),
        S("example", "Misol", ["Olti burchakli prizma: $U = 12$, $Q = 18$, $Y = 8$", "Tekshirish: $12 - 18 + 8 = 2$", "Kub diagonali: $d = a\\sqrt{3}$; $a = 2$ da $d \\approx 3{,}46$"]),
        S("summary", "Xulosa", ["Ko‘pyoq: yoqlar, qirralar, uchlar", "Eyler: $U - Q + Y = 2$", "5 ta muntazam ko‘pyoq mavjud"]),
    ],
    "worksheet": [
        B("calc", "Elementlarni sanang", [T("Uchburchakli prizma: uchlar, qirralar, yoqlar?", "6, 9, 5"), T("To‘rtburchakli piramida: uchlar, qirralar, yoqlar?", "5, 8, 5"), T("Besh burchakli prizma: qirralar soni?", "15")]),
        B("find", "Eyler formulasidan toping", [T("$U = 10$, $Y = 7$. $Q = ?$", "15"), T("$Q = 30$, $Y = 20$. $U = ?$", "12"), T("$U = 20$, $Q = 30$. $Y = ?$", "12")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Muntazam ko‘pyoqlar 5 ta.", True), TF("Piramidaning yon yoqlari to‘rtburchak.", False), TF("Kub — to‘g‘ri prizma.", True), TF("Tetraedrning 6 ta yog‘i bor.", False)]),
        B("calc", "Kub va parallelepiped", [T("Kub qirrasi 3. Diagonali?", "$3\\sqrt3$"), T("O‘lchamlari 2, 3, 6 bo‘lgan to‘g‘ri burchakli parallelepiped diagonali?", "7"), T("Kub qirrasi 4. To‘la sirti?", "96")]),
        B("life", "Hayotiy masalalar", [T("Misr piramidalari qanday ko‘pyoq?", "To‘rtburchakli muntazam piramida"), T("Osh tuzi kristali qanday shaklda?", "Kub"), T("Gugurt qutisi qanday ko‘pyoq?", "To‘g‘ri burchakli parallelepiped")]),
        B("create", "Mustaqil ijod", [T("Qog‘ozdan kub yoki tetraedr yoyilmasini chizib, qirqib, yelimlang.", "")]),
    ],
    "cards": [C("Eyler formulasi", "$U - Q + Y = 2$"), C("Muntazam ko‘pyoqlar soni", "5 ta"), C("4 ta uchburchak yoqli", "Tetraedr"), C("8 ta uchburchak yoqli", "Oktaedr"), C("12 ta beshburchak yoqli", "Dodekaedr"), C("20 ta uchburchak yoqli", "Ikosaedr"), C("Kub diagonali", "$a\\sqrt3$"), C("Yon yoqlari uchburchak", "Piramida")],
    "terms": ["prizma", "piramida", "tetraedr", "oktaedr", "kub", "qirra", "yoq", "eyler", "uch", "diagonal"],
    "questions": QS(r"""
Eyler formulasi? | $U - Q + Y = 2$ | $U + Q + Y = 2$ | $U - Q - Y = 2$ | $U + Q - Y = 2$
Muntazam ko‘pyoqlar nechta? | 5 | 4 | 6 | Cheksiz ko‘p
Tetraedrning yoqlari soni? | 4 | 6 | 3 | 8
Tetraedrning qirralari soni? | 6 | 4 | 8 | 12
Oktaedrning yoqlari soni? | 8 | 6 | 12 | 4
Kubning boshqa nomi? | Geksaedr | Oktaedr | Tetraedr | Dodekaedr
Dodekaedrning yoqlari qanday ko‘pburchak? | Muntazam beshburchak | Uchburchak | Kvadrat | Oltiburchak
Ikosaedrning yoqlari soni? | 20 | 12 | 30 | 8
Uchburchakli prizmaning qirralari soni? | 9 | 6 | 5 | 12
Olti burchakli piramidaning uchlari soni? | 7 | 6 | 12 | 8
$n$ burchakli prizmaning yoqlari soni? | $n + 2$ | $2n$ | $n + 1$ | $3n$
$n$ burchakli piramidaning qirralari soni? | $2n$ | $n + 1$ | $3n$ | $n$
Qavariq ko‘pyoqda $U = 6$, $Y = 8$. $Q$? | 12 | 14 | 10 | 16
Kub qirrasi 2. Diagonali? | $2\sqrt3$ | $2\sqrt2$ | 4 | 6
O‘lchamlari 1, 2, 2 bo‘lgan to‘g‘ri burchakli parallelepiped diagonali? | 3 | 5 | $\sqrt5$ | 9
Kub qirrasi 5. To‘la sirti? | 150 | 125 | 100 | 25
Prizmaning yon yoqlari qanday shakl? | Parallelogramm | Uchburchak | Trapetsiya | Doira
Piramidaning yon yoqlari qanday shakl? | Uchburchak | To‘rtburchak | Parallelogramm | Beshburchak
Muntazam ko‘pyoqlar yana qanday ataladi? | Platon jismlari | Arximed jismlari | Yevklid jismlari | Eyler jismlari
Sakkiz burchakli prizmaning uchlari soni? | 16 | 8 | 24 | 10
Kub yog‘ining diagonali ($a = 3$)? | $3\sqrt2$ | $3\sqrt3$ | 6 | 9
To‘g‘ri prizmada yon qirralar asosga nisbatan… | perpendikulyar | parallel | qiya | ayqash
"""),
}

if __name__ == "__main__":
    doc = {"subject": "geometriya", "grade": 10, "language": "uz", "lessons": L}
    FILE.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print({k: len(v["questions"]) for k, v in L.items()})
