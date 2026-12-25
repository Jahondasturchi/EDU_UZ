"""Hand-written materials for Algebra 10 (uz), lessons 1, 3, 5, 7, 8, 9."""
import json
from pathlib import Path

from fizika10_a import B, C, S, T, TF, chart, plot, scene
from fizika10_b import QS

FILE = Path(__file__).resolve().parent.parent / "backend/materials/demo/algebra-10-uz.json"
L = {}

L["1"] = {
    "slides": [
        S("title", "Kvadrat funksiya va uning grafigi", ["Algebra · 10-sinf · Takrorlash", "Favvora suvi, otilgan to‘p, ko‘prik arkasi — barchasi parabola"]),
        S("content", "Ta’rif", ["$y = ax^2 + bx + c$, bu yerda $a \\ne 0$", "Grafigi — parabola", "$a > 0$: tarmoqlari yuqoriga, $a < 0$: pastga"], visual=plot([("x^2", "a = 1"), ("-x^2", "a = −1"), ("0.3*x^2", "a = 0,3")], [-4, 4], "a koeffitsiyenti parabola yo‘nalishi va kengligini belgilaydi", "x", "y", [-8, 8])),
        S("formula", "Parabola uchi", ["Uchining abssissasi: $x_0 = -\\dfrac{b}{2a}$", "Ordinatasi: $y_0 = y(x_0) = -\\dfrac{D}{4a}$", "Simmetriya o‘qi: $x = x_0$"], "x_0 = -\\dfrac{b}{2a}, \\quad y_0 = c - \\dfrac{b^2}{4a}", plot([("x^2-4*x+3", "y = x² − 4x + 3")], [-1, 5], "Uchi (2; −1), simmetriya o‘qi x = 2", "x", "y")),
        S("content", "Nollari va diskriminant", ["$D = b^2 - 4ac$", "$D > 0$: ikki nol, $D = 0$: bitta, $D < 0$: nollar yo‘q", "$x_{1,2} = \\dfrac{-b \\pm \\sqrt{D}}{2a}$"], visual=plot([("x^2-1", "D > 0"), ("x^2", "D = 0"), ("x^2+1", "D < 0")], [-3, 3], "Diskriminant ishorasi Ox o‘qi bilan kesishishlar sonini belgilaydi", "x", "y", [-2, 6])),
        S("content", "Grafikni siljitish", ["$y = a(x - m)^2 + n$ — uchi $(m; n)$ nuqtada", "$m$ — o‘ngga/chapga, $n$ — yuqoriga/pastga siljish", "To‘la kvadrat ajratish orqali shu ko‘rinishga keltiriladi"], visual=plot([("x^2", "y = x²"), ("(x-2)^2", "o‘ngga 2"), ("(x-2)^2-3", "va pastga 3")], [-3, 5], "Parabolani parallel ko‘chirish", "x", "y", [-4, 8])),
        S("example", "Misol", ["$y = x^2 - 6x + 5$", "$x_0 = 3$, $y_0 = 9 - 18 + 5 = -4$; nollari $x = 1$ va $x = 5$", "$Oy$ bilan kesishish: $(0; 5)$. Eng kichik qiymat: $-4$"], visual=plot([("x^2-6*x+5", "y = x² − 6x + 5")], [-1, 7], "Uchi (3; −4), nollari 1 va 5", "x", "y")),
        S("content", "Xossalari ($a > 0$)", ["$x < x_0$ da kamayadi, $x > x_0$ da o‘sadi", "Eng kichik qiymati $y_0$, eng kattasi yo‘q", "Qiymatlar sohasi: $[y_0; +\\infty)$"], visual={"type": "surface", "fn": "x^2+y^2", "range": [-2, 2], "caption": "Paraboloid: parabolaning fazodagi «qarindoshi»"}),
        S("summary", "Xulosa", ["Uchi: $x_0 = -b/(2a)$", "$D$ nollar sonini belgilaydi", "$a$ ishorasi tarmoqlar yo‘nalishini belgilaydi"]),
    ],
    "worksheet": [
        B("calc", "Parabola uchini toping", [T("$y = x^2 - 4x + 1$", "$(2; -3)$"), T("$y = -x^2 + 6x - 5$", "$(3; 4)$"), T("$y = 2x^2 + 8x$", "$(-2; -8)$")]),
        B("calc", "Nollarini toping", [T("$y = x^2 - 5x + 6$", "2 va 3"), T("$y = x^2 - 9$", "$\\pm 3$"), T("$y = x^2 + 2x + 5$", "Nollari yo‘q ($D = -16$)")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("$y = -3x^2 + 1$ parabolasining tarmoqlari pastga yo‘nalgan.", True), TF("$D < 0$ bo‘lsa, parabola $Ox$ o‘qini ikki nuqtada kesadi.", False), TF("$y = (x-1)^2 + 2$ ning uchi $(1; 2)$.", True), TF("$y = x^2 + 4$ ning eng kichik qiymati 0.", False)]),
        B("draw", "Grafik chizing", [T("$y = x^2 - 2x - 3$ grafigini chizing: uchi, nollari, $Oy$ bilan kesishish nuqtasini belgilang.", "Uchi (1; −4), nollari −1 va 3, (0; −3)")]),
        B("life", "Hayotiy masalalar", [T("To‘p balandligi $h = 20t - 5t^2$. Eng katta balandlik?", "20 m ($t = 2$ s da)"), T("Perimetri 40 m to‘g‘ri to‘rtburchak maydonning eng katta yuzi?", "100 m² (kvadrat)"), T("Foyda $P = -x^2 + 10x - 9$ (ming so‘m). Qaysi $x$ da foyda eng katta?", "$x = 5$, $P = 16$")]),
        B("logic", "Mantiqiy savollar", [T("Parabola $(1; 0)$ va $(5; 0)$ dan o‘tadi. Simmetriya o‘qi?", "$x = 3$"), T("$y = x^2 + bx + 4$ $Ox$ ga urinadi. $b = ?$", "$\\pm 4$")]),
    ],
    "cards": [C("Kvadrat funksiya grafigi", "Parabola"), C("Uch abssissasi", "$-b/(2a)$"), C("Diskriminant", "$b^2 - 4ac$"), C("$a < 0$ bo‘lsa", "Tarmoqlar pastga"), C("$D = 0$", "Bitta nol"), C("$y = a(x-m)^2+n$ uchi", "$(m; n)$"), C("$Oy$ bilan kesishish", "$(0; c)$"), C("Simmetriya o‘qi", "$x = x_0$")],
    "terms": ["parabola", "funksiya", "grafik", "diskriminant", "simmetriya", "koeffitsiyent", "kvadrat", "abssissa", "ordinata", "ildiz"],
    "questions": QS(r"""
$y = x^2 - 6x + 8$ parabolasining uchi? | $(3; -1)$ | $(-3; 35)$ | $(6; 8)$ | $(3; 1)$
$y = x^2 - 7x + 10$ funksiyaning nollari? | 2 va 5 | −2 va −5 | 1 va 10 | 3 va 4
$y = -2x^2 + 3$ parabolasining tarmoqlari qayerga yo‘nalgan? | Pastga | Yuqoriga | O‘ngga | Chapga
$y = x^2 + 2x + 3$ ning diskriminanti? | −8 | 16 | 8 | −16
$D < 0$ bo‘lsa, parabola $Ox$ o‘qini necha nuqtada kesadi? | Kesmaydi | 1 | 2 | 3
$y = (x + 2)^2 - 5$ ning uchi? | $(-2; -5)$ | $(2; -5)$ | $(-2; 5)$ | $(2; 5)$
$y = x^2 - 4x + 7$ ning eng kichik qiymati? | 3 | 7 | −4 | 2
$y = -x^2 + 4x$ ning eng katta qiymati? | 4 | 2 | 0 | 8
$y = 3x^2 - 12x + 1$ ning simmetriya o‘qi? | $x = 2$ | $x = -2$ | $x = 4$ | $x = 12$
$y = x^2 - 5x + 6$ grafigi $Oy$ o‘qini qaysi nuqtada kesadi? | $(0; 6)$ | $(6; 0)$ | $(0; -5)$ | $(0; 1)$
$y = x^2 - 2x - 8$ qaysi oraliqda kamayadi? | $(-\infty; 1]$ | $[1; +\infty)$ | $[-2; 4]$ | $(-\infty; -8]$
$y = x^2$ grafigini 3 birlik o‘ngga siljitsak? | $y = (x - 3)^2$ | $y = (x + 3)^2$ | $y = x^2 - 3$ | $y = x^2 + 3$
$y = x^2$ grafigini 2 birlik pastga siljitsak? | $y = x^2 - 2$ | $y = x^2 + 2$ | $y = (x - 2)^2$ | $y = (x + 2)^2$
$y = x^2 + 6x + 9$ ning nechta noli bor? | 1 ta | 2 ta | Yo‘q | 3 ta
$y = 2x^2 - 8$ ning nollari? | $\pm 2$ | $\pm 4$ | 0 va 4 | $\pm 8$
Parabola nollari −1 va 5. Uchining abssissasi? | 2 | 3 | 4 | −3
$y = x^2 - 4x + 3$ ning qiymatlar sohasi? | $[-1; +\infty)$ | $[3; +\infty)$ | $(-\infty; -1]$ | $[2; +\infty)$
$y = ax^2 + bx + c$ da $a$ ning moduli ortsa, parabola… | torayadi | kengayadi | o‘zgarmaydi | pastga siljiydi
$y = -x^2 + 2x + 3$ funksiya qaysi oraliqda musbat? | $(-1; 3)$ | $(-\infty; -1)$ | $(3; +\infty)$ | $(-3; 1)$
$h = 30t - 5t^2$ bo‘lsa, eng katta balandlik? | 45 m | 30 m | 90 m | 15 m
"""),
}

L["3"] = {
    "slides": [
        S("title", "Kvadrat tengsizlik va uning yechimi", ["Algebra · 10-sinf · Takrorlash", "Parabola qayerda $Ox$ o‘qidan yuqorida, qayerda pastda?"]),
        S("content", "Ta’rif", ["$ax^2 + bx + c > 0$ ($<$, $\\ge$, $\\le$), $a \\ne 0$", "Yechish — tengsizlikni qanoatlantiruvchi barcha $x$ larni topish", "Javob oraliq yoki oraliqlar birlashmasi ko‘rinishida yoziladi"]),
        S("content", "Grafik usul", ["1. Ildizlarni toping", "2. Parabola tarmoqlari yo‘nalishini aniqlang", "3. Grafik $Ox$ dan yuqorida ($>0$) yoki pastda ($<0$) bo‘lgan oraliqni yozing"], visual=plot([("x^2-4*x+3", "y = x² − 4x + 3")], [-1, 5], "y < 0: (1; 3) oralig‘ida; y > 0: undan tashqarida", "x", "y")),
        S("content", "Oraliqlar usuli", ["Ko‘paytuvchilarga ajrating: $a(x - x_1)(x - x_2)$", "Ildizlarni sonlar o‘qida belgilang", "Har bir oraliqda ishorani aniqlang: o‘ngdan boshlab $+\\,-\\,+$ ($a > 0$)"], visual={"type": "numberline", "range": [-1, 5], "marks": [{"at": 1, "label": "1"}, {"at": 3, "label": "3"}], "intervals": [[1, 3]], "caption": "Ildizlar sonlar o‘qini uch oraliqqa bo‘ladi: +, −, +"}),
        S("content", "Diskriminantga ko‘ra holatlar ($a > 0$)", ["$D > 0$: $ax^2+bx+c > 0$ yechimi $(-\\infty; x_1) \\cup (x_2; +\\infty)$", "$D = 0$: $> 0$ yechimi $x \\ne x_0$; $< 0$ yechimi yo‘q", "$D < 0$: $> 0$ barcha $x$ uchun; $< 0$ yechimi yo‘q"], visual=plot([("x^2-1", "D > 0"), ("x^2", "D = 0"), ("x^2+1", "D < 0")], [-3, 3], "Uch holat grafikda", "x", "y", [-2, 6])),
        S("example", "1-misol", ["$x^2 - 5x + 6 \\le 0$", "Ildizlar: 2 va 3, tarmoqlar yuqoriga", "Javob: $[2; 3]$"], visual=plot([("x^2-5*x+6", "y = x² − 5x + 6")], [0, 5], "Parabola [2; 3] kesmada Ox dan pastda", "x", "y")),
        S("example", "2-misol", ["$-x^2 + 2x + 8 > 0$", "$-1$ ga ko‘paytiramiz: $x^2 - 2x - 8 < 0$, ildizlar $-2$ va $4$", "Javob: $(-2; 4)$"], note="−1 ga ko‘paytirganda tengsizlik belgisi almashadi."),
        S("summary", "Xulosa", ["Ildizlar + parabola yo‘nalishi = yechim", "Qat’iy tengsizlikda qavs yumaloq, noqat’iyda kvadrat", "$D < 0$ da yechim yo hamma son, yo bo‘sh to‘plam"]),
    ],
    "worksheet": [
        B("calc", "Tengsizlikni yeching", [T("$x^2 - 9 < 0$", "$(-3; 3)$"), T("$x^2 - 3x - 4 \\ge 0$", "$(-\\infty; -1] \\cup [4; +\\infty)$"), T("$x^2 - 6x + 9 > 0$", "$x \\ne 3$")]),
        B("calc", "Yana yeching", [T("$-x^2 + 4x - 3 \\ge 0$", "$[1; 3]$"), T("$x^2 + x + 1 > 0$", "Barcha haqiqiy sonlar"), T("$2x^2 - 8x \\le 0$", "$[0; 4]$")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("$x^2 + 4 < 0$ tengsizlikning yechimi yo‘q.", True), TF("$x^2 > 4$ ning yechimi $x > 2$.", False), TF("$(x-1)(x-5) < 0$ ning yechimi $(1; 5)$.", True), TF("Tengsizlikni manfiy songa ko‘paytirganda belgisi saqlanadi.", False)]),
        B("find", "Butun yechimlar", [T("$x^2 - 4x < 0$ ning butun yechimlari soni?", "3 ta (1, 2, 3)"), T("$x^2 \\le 16$ ning eng katta butun yechimi?", "4"), T("$x^2 - 7x + 10 < 0$ ning butun yechimlari yig‘indisi?", "7 (3 + 4)")]),
        B("life", "Hayotiy masalalar", [T("To‘p balandligi $h = 20t - 5t^2$. Qachon to‘p 15 m dan balandda bo‘ladi?", "$1 < t < 3$"), T("To‘g‘ri to‘rtburchakning bo‘yi enidan 2 m uzun, yuzi 24 m² dan kichik. Eni qanday bo‘lishi mumkin?", "$0 < x < 4$")]),
        B("logic", "Mantiqiy savollar", [T("$x^2 + bx + 9 > 0$ barcha $x$ uchun o‘rinli bo‘ladigan $b$ lar?", "$-6 < b < 6$"), T("Yechimi $(-2; 5)$ bo‘lgan kvadrat tengsizlik tuzing.", "$(x+2)(x-5) < 0$")]),
    ],
    "cards": [C("$x^2 < a^2$ yechimi", "$(-a; a)$"), C("$x^2 > a^2$ yechimi", "$|x| > a$"), C("Qat’iy tengsizlik", "Yumaloq qavs"), C("Noqat’iy tengsizlik", "Kvadrat qavs"), C("$D < 0$, $a > 0$, $> 0$", "Barcha sonlar"), C("$D < 0$, $a > 0$, $< 0$", "Yechim yo‘q"), C("−1 ga ko‘paytirsak", "Belgi almashadi"), C("Ishoralarni aniqlash usuli", "Oraliqlar usuli")],
    "terms": ["tengsizlik", "oraliq", "yechim", "ildiz", "parabola", "ishora", "qavs", "diskriminant", "kesma", "birlashma"],
    "questions": QS(r"""
$x^2 - 4 < 0$ tengsizlikning yechimi? | $(-2; 2)$ | $(-\infty; -2) \cup (2; +\infty)$ | $(2; +\infty)$ | $[-2; 2]$
$x^2 - 5x + 4 > 0$ ning yechimi? | $(-\infty; 1) \cup (4; +\infty)$ | $(1; 4)$ | $[1; 4]$ | $(4; +\infty)$
$x^2 - 2x - 3 \le 0$ ning yechimi? | $[-1; 3]$ | $(-1; 3)$ | $(-\infty; -1] \cup [3; +\infty)$ | $[-3; 1]$
$x^2 + 1 > 0$ ning yechimi? | Barcha haqiqiy sonlar | Yechim yo‘q | $x > 1$ | $x > -1$
$x^2 + 2x + 5 < 0$ ning yechimi? | Yechim yo‘q | Barcha haqiqiy sonlar | $(-5; 1)$ | $x < -1$
$(x - 2)^2 > 0$ ning yechimi? | $x \ne 2$ | Barcha haqiqiy sonlar | $x > 2$ | Yechim yo‘q
$(x - 2)^2 \le 0$ ning yechimi? | $x = 2$ | Yechim yo‘q | $x \le 2$ | Barcha haqiqiy sonlar
$-x^2 + 9 \ge 0$ ning yechimi? | $[-3; 3]$ | $(-\infty; -3] \cup [3; +\infty)$ | $(-3; 3)$ | $[0; 9]$
$x^2 - 6x < 0$ ning butun yechimlari soni? | 5 | 6 | 7 | 4
$x^2 > 25$ ning yechimi? | $(-\infty; -5) \cup (5; +\infty)$ | $(5; +\infty)$ | $(-5; 5)$ | $x > \pm 5$
$(x + 1)(x - 4) < 0$ ning yechimi? | $(-1; 4)$ | $(-4; 1)$ | $(-\infty; -1) \cup (4; +\infty)$ | $[-1; 4]$
$x^2 - x - 6 \ge 0$ ning yechimi? | $(-\infty; -2] \cup [3; +\infty)$ | $[-2; 3]$ | $(-\infty; -3] \cup [2; +\infty)$ | $[-3; 2]$
Tengsizlikning ikkala tomoni manfiy songa ko‘paytirilsa… | belgi teskarisiga almashadi | belgi saqlanadi | tengsizlik tenglamaga aylanadi | yechim yo‘qoladi
$2x^2 - 3x - 2 < 0$ ning yechimi? | $(-0{,}5; 2)$ | $(-2; 0{,}5)$ | $(2; +\infty)$ | $(-\infty; -0{,}5)$
$x^2 \le 9$ ning eng kichik butun yechimi? | −3 | 3 | 0 | −9
$x^2 - 8x + 16 < 0$ ning yechimi? | Yechim yo‘q | $x = 4$ | $x \ne 4$ | $(0; 4)$
$x^2 - 3x \ge 0$ ning yechimi? | $(-\infty; 0] \cup [3; +\infty)$ | $[0; 3]$ | $[3; +\infty)$ | $(0; 3)$
$y = \sqrt{4 - x^2}$ funksiyaning aniqlanish sohasi? | $[-2; 2]$ | $(-2; 2)$ | $(-\infty; 2]$ | $[0; 2]$
$x^2 + bx + 4 > 0$ barcha $x$ uchun o‘rinli bo‘lishi sharti? | $-4 < b < 4$ | $b > 4$ | $b < -4$ | $b = 4$
$x^2 - 10x + 21 < 0$ ning butun yechimlari yig‘indisi? | 15 | 10 | 21 | 18
"""),
}

L["5"] = {
    "slides": [
        S("title", "Trigonometrik ayniyatlar", ["Algebra · 10-sinf · Takrorlash", "Birlik aylana — trigonometriyaning kaliti"]),
        S("content", "Birlik aylanada ta’riflar", ["$\\cos\\alpha$ — nuqtaning abssissasi, $\\sin\\alpha$ — ordinatasi", "$\\tan\\alpha = \\dfrac{\\sin\\alpha}{\\cos\\alpha}$, $\\cot\\alpha = \\dfrac{\\cos\\alpha}{\\sin\\alpha}$", "$-1 \\le \\sin\\alpha \\le 1$, $-1 \\le \\cos\\alpha \\le 1$"], visual=scene("unitcircle", "Nuqta aylana bo‘ylab harakatlanganda sinus va kosinus o‘zgaradi")),
        S("formula", "Asosiy trigonometrik ayniyat", ["Pifagor teoremasidan kelib chiqadi", "$\\sin\\alpha = \\pm\\sqrt{1 - \\cos^2\\alpha}$ — ishora chorakka bog‘liq", "$\\tan\\alpha \\cdot \\cot\\alpha = 1$"], "\\sin^2\\alpha + \\cos^2\\alpha = 1", plot([("sin(x)^2", "sin²x"), ("cos(x)^2", "cos²x"), ("sin(x)^2+cos(x)^2", "yig‘indi = 1")], [0, 6.283], "Kvadratlar yig‘indisi har doim 1", "x", "", [0, 1.3])),
        S("formula", "Qo‘shimcha ayniyatlar", ["Asosiy ayniyatni $\\cos^2\\alpha$ ga bo‘lsak:", "$\\sin^2\\alpha$ ga bo‘lsak: $1 + \\cot^2\\alpha = \\dfrac{1}{\\sin^2\\alpha}$", "Bir funksiya ma’lum bo‘lsa, qolganlari topiladi"], "1 + \\tan^2\\alpha = \\dfrac{1}{\\cos^2\\alpha}"),
        S("content", "Choraklarda ishoralar", ["I chorak: hammasi musbat", "II: faqat $\\sin > 0$; III: $\\tan$ va $\\cot > 0$; IV: faqat $\\cos > 0$", "Sinus toq: $\\sin(-\\alpha) = -\\sin\\alpha$; kosinus juft: $\\cos(-\\alpha) = \\cos\\alpha$"], visual=plot([("sin(x)", "sin x"), ("cos(x)", "cos x")], [0, 6.283], "Ishoralar choraklar bo‘yicha almashadi", "x, rad", "")),
        S("formula", "Qo‘shish va ikkilangan burchak formulalari", ["$\\sin(\\alpha \\pm \\beta) = \\sin\\alpha\\cos\\beta \\pm \\cos\\alpha\\sin\\beta$", "$\\cos(\\alpha \\pm \\beta) = \\cos\\alpha\\cos\\beta \\mp \\sin\\alpha\\sin\\beta$", "$\\cos 2\\alpha = \\cos^2\\alpha - \\sin^2\\alpha$"], "\\sin 2\\alpha = 2\\sin\\alpha\\cos\\alpha", plot([("sin(2*x)", "sin 2x"), ("2*sin(x)*cos(x)", "2 sin x cos x")], [0, 6.283], "Ikki grafik ustma-ust tushadi: ayniyat", "x", "")),
        S("example", "Misol", ["$\\sin\\alpha = 0{,}6$, $\\alpha$ — II chorakda. $\\cos\\alpha$, $\\tan\\alpha$?", "$\\cos\\alpha = -\\sqrt{1 - 0{,}36} = -0{,}8$", "$\\tan\\alpha = 0{,}6 / (-0{,}8) = -0{,}75$"], visual=scene("triangle", "3–4–5 uchburchak: sin = 0,6, cos = 0,8")),
        S("summary", "Xulosa", ["$\\sin^2\\alpha + \\cos^2\\alpha = 1$", "$\\tan\\alpha\\cot\\alpha = 1$", "Ishorani chorak belgilaydi"]),
    ],
    "worksheet": [
        B("calc", "Hisoblang", [T("$\\sin^2 37^\\circ + \\cos^2 37^\\circ$", "1"), T("$\\cos\\alpha = 0{,}8$, I chorak. $\\sin\\alpha = ?$", "0,6"), T("$\\tan\\alpha = 2$. $\\cot\\alpha = ?$", "0,5")]),
        B("calc", "Soddalashtiring", [T("$1 - \\cos^2\\alpha$", "$\\sin^2\\alpha$"), T("$\\tan\\alpha \\cdot \\cos\\alpha$", "$\\sin\\alpha$"), T("$(\\sin\\alpha + \\cos\\alpha)^2 - 2\\sin\\alpha\\cos\\alpha$", "1")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("$\\sin\\alpha = 1{,}2$ bo‘lishi mumkin.", False), TF("III chorakda tangens musbat.", True), TF("$\\cos(-\\alpha) = \\cos\\alpha$.", True), TF("$\\sin 2\\alpha = 2\\sin\\alpha$.", False)]),
        B("find", "Yetishmayotganini toping", [T("$\\sin\\alpha = -\\dfrac{5}{13}$, III chorak. $\\cos\\alpha = ?$", "$-\\dfrac{12}{13}$"), T("$\\tan\\alpha = \\dfrac{3}{4}$, I chorak. $\\cos\\alpha = ?$", "0,8"), T("$\\sin\\alpha = 0{,}6$, $\\cos\\alpha = 0{,}8$. $\\sin 2\\alpha = ?$", "0,96")]),
        B("match", "Juftini toping", [T("$\\sin^2\\alpha + \\cos^2\\alpha$", "1"), T("$\\sin\\alpha / \\cos\\alpha$", "$\\tan\\alpha$"), T("$2\\sin\\alpha\\cos\\alpha$", "$\\sin 2\\alpha$"), T("$\\cos^2\\alpha - \\sin^2\\alpha$", "$\\cos 2\\alpha$")]),
        B("logic", "Isbotlang", [T("$\\dfrac{1 - \\sin^2\\alpha}{\\cos\\alpha} = \\cos\\alpha$", "Surat $\\cos^2\\alpha$ ga teng"), T("$\\sin^4\\alpha - \\cos^4\\alpha = \\sin^2\\alpha - \\cos^2\\alpha$", "Kvadratlar ayirmasi, ikkinchi ko‘paytuvchi 1")]),
    ],
    "cards": [C("$\\sin^2\\alpha + \\cos^2\\alpha$", "1"), C("$\\tan\\alpha \\cdot \\cot\\alpha$", "1"), C("$\\sin 2\\alpha$", "$2\\sin\\alpha\\cos\\alpha$"), C("$\\cos 2\\alpha$", "$\\cos^2\\alpha - \\sin^2\\alpha$"), C("$1 + \\tan^2\\alpha$", "$1/\\cos^2\\alpha$"), C("$\\sin 30^\\circ$", "$1/2$"), C("$\\cos 60^\\circ$", "$1/2$"), C("$\\tan 45^\\circ$", "1")],
    "terms": ["sinus", "kosinus", "tangens", "kotangens", "ayniyat", "burchak", "radian", "aylana", "chorak", "formula"],
    "questions": QS(r"""
$\sin^2\alpha + \cos^2\alpha = ?$ | 1 | 0 | 2 | $\tan\alpha$
$\tan\alpha \cdot \cot\alpha = ?$ | 1 | 0 | $\sin\alpha$ | −1
$\sin\alpha = 0{,}8$, I chorak. $\cos\alpha$? | 0,6 | 0,2 | −0,6 | 0,36
$\cos\alpha = -0{,}6$, II chorak. $\sin\alpha$? | 0,8 | −0,8 | 0,4 | 0,64
$\sin 30^\circ$? | $\dfrac12$ | $\dfrac{\sqrt3}{2}$ | $\dfrac{\sqrt2}{2}$ | 1
$\cos 30^\circ$? | $\dfrac{\sqrt3}{2}$ | $\dfrac12$ | $\dfrac{\sqrt2}{2}$ | 0
$\tan 45^\circ$? | 1 | 0 | $\sqrt3$ | $\dfrac{\sqrt3}{3}$
$\sin 2\alpha$ formulasi? | $2\sin\alpha\cos\alpha$ | $2\sin\alpha$ | $\sin^2\alpha - \cos^2\alpha$ | $\sin\alpha + \cos\alpha$
$\cos 2\alpha$ formulasi? | $\cos^2\alpha - \sin^2\alpha$ | $2\cos\alpha$ | $2\sin\alpha\cos\alpha$ | $1 - \cos^2\alpha$
$1 - \sin^2\alpha = ?$ | $\cos^2\alpha$ | $\sin^2\alpha$ | $\tan^2\alpha$ | $-\cos^2\alpha$
III chorakda qaysi funksiyalar musbat? | Tangens va kotangens | Sinus | Kosinus | Hammasi
$\sin(-\alpha) = ?$ | $-\sin\alpha$ | $\sin\alpha$ | $\cos\alpha$ | $-\cos\alpha$
$\cos(-\alpha) = ?$ | $\cos\alpha$ | $-\cos\alpha$ | $\sin\alpha$ | $-\sin\alpha$
$1 + \tan^2\alpha = ?$ | $\dfrac{1}{\cos^2\alpha}$ | $\dfrac{1}{\sin^2\alpha}$ | $\cot^2\alpha$ | 1
$\sin\alpha = \dfrac{3}{5}$, $\cos\alpha = \dfrac{4}{5}$. $\sin 2\alpha$? | $\dfrac{24}{25}$ | $\dfrac{6}{5}$ | $\dfrac{7}{25}$ | $\dfrac{12}{25}$
$\sin\alpha = \dfrac{3}{5}$, $\cos\alpha = \dfrac{4}{5}$. $\cos 2\alpha$? | $\dfrac{7}{25}$ | $\dfrac{24}{25}$ | $\dfrac{8}{5}$ | $\dfrac{1}{25}$
$\tan\alpha \cdot \cos\alpha = ?$ | $\sin\alpha$ | $\cos\alpha$ | 1 | $\cot\alpha$
$180^\circ$ necha radian? | $\pi$ | $2\pi$ | $\pi/2$ | 180
$\sin 90^\circ + \cos 180^\circ = ?$ | 0 | 2 | 1 | −1
$\sin\alpha$ ning eng katta qiymati? | 1 | 2 | $\pi$ | Cheksiz
$\sin 15^\circ \cos 15^\circ = ?$ | $\dfrac14$ | $\dfrac12$ | $\dfrac{\sqrt3}{4}$ | 1
$\cos^2 22{,}5^\circ - \sin^2 22{,}5^\circ = ?$ | $\dfrac{\sqrt2}{2}$ | $\dfrac12$ | 1 | 0
"""),
}

L["7"] = {
    "slides": [
        S("title", "Arifmetik progressiya", ["Algebra · 10-sinf · Takrorlash", "1 dan 100 gacha sonlar yig‘indisini Gauss bolaligida bir zumda topgan"]),
        S("content", "Ta’rif", ["Har bir hadi oldingisiga bir xil $d$ sonni qo‘shishdan hosil bo‘ladigan ketma-ketlik", "$a_{n+1} = a_n + d$, $d$ — ayirma", "$d > 0$: o‘suvchi, $d < 0$: kamayuvchi"], visual=chart(["a₁", "a₂", "a₃", "a₄", "a₅", "a₆"], [2, 5, 8, 11, 14, 17], "", "a₁ = 2, d = 3: hadlar bir tekis o‘sadi")),
        S("formula", "n-had formulasi", ["Birinchi had va ayirma ma’lum bo‘lsa, istalgan had topiladi", "Grafikda nuqtalar bir to‘g‘ri chiziqda yotadi", "$d = \\dfrac{a_n - a_m}{n - m}$"], "a_n = a_1 + (n - 1)d", plot([("2+3*(x-1)", "aₙ = 2 + 3(n − 1)")], [1, 8], "Arifmetik progressiya — chiziqli funksiya", "n", "aₙ")),
        S("content", "Xarakteristik xossa", ["Har bir had qo‘shnilarining o‘rta arifmetigi", "$a_n = \\dfrac{a_{n-1} + a_{n+1}}{2}$", "$a_1 + a_n = a_2 + a_{n-1} = \\dots$"]),
        S("formula", "Dastlabki n ta had yig‘indisi", ["Chetdan teng uzoqlikdagi hadlar yig‘indisi bir xil", "$S_n = \\dfrac{2a_1 + (n-1)d}{2} \\cdot n$", "$1 + 2 + \\dots + 100 = \\dfrac{101 \\cdot 100}{2} = 5050$"], "S_n = \\dfrac{a_1 + a_n}{2} \\cdot n", plot([("x*(x+1)/2", "Sₙ = 1 + 2 + … + n")], [1, 12], "Yig‘indi kvadratik qonun bilan o‘sadi", "n", "Sₙ")),
        S("example", "Misol", ["$a_1 = 5$, $d = 4$. $a_{10}$ va $S_{10}$?", "$a_{10} = 5 + 9 \\cdot 4 = 41$", "$S_{10} = \\dfrac{5 + 41}{2} \\cdot 10 = 230$"]),
        S("question", "O‘ylab ko‘ring", ["Kinoteatrda birinchi qatorda 20 o‘rin, har keyingi qatorda 2 ta ko‘p. 15 qatorda jami nechta o‘rin?", "Toq sonlar yig‘indisi $1 + 3 + 5 + \\dots + (2n-1)$ nimaga teng?"], note="510 ta o‘rin; n²."),
        S("summary", "Xulosa", ["$a_n = a_1 + (n-1)d$", "$S_n = \\dfrac{a_1 + a_n}{2} n$", "O‘rta had — qo‘shnilarning o‘rta arifmetigi"]),
    ],
    "worksheet": [
        B("calc", "n-hadni toping", [T("$a_1 = 3$, $d = 5$. $a_8 = ?$", "38"), T("$a_1 = 20$, $d = -3$. $a_6 = ?$", "5"), T("7; 11; 15; … $a_{20} = ?$", "83")]),
        B("calc", "Yig‘indini toping", [T("$a_1 = 2$, $a_{10} = 29$. $S_{10} = ?$", "155"), T("$1 + 2 + \\dots + 50$", "1275"), T("$a_1 = 10$, $d = -2$. $S_6 = ?$", "30")]),
        B("find", "Yetishmayotganini toping", [T("$a_3 = 11$, $a_7 = 27$. $d = ?$", "4"), T("$a_1 = 4$, $d = 3$, $a_n = 46$. $n = ?$", "15"), T("5; $x$; 17 — arifmetik progressiya. $x = ?$", "11")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("2; 4; 8; 16 — arifmetik progressiya.", False), TF("$d < 0$ bo‘lsa, progressiya kamayuvchi.", True), TF("Dastlabki $n$ ta toq son yig‘indisi $n^2$.", True), TF("$a_5 = a_1 + 5d$.", False)]),
        B("life", "Hayotiy masalalar", [T("Sportchi birinchi kuni 2 km yugurdi, har kuni 0,5 km qo‘shadi. 10-kuni necha km?", "6,5 km"), T("Jamg‘arma: 1-oy 100 ming, har oy 20 ming ko‘p. 12 oyda jami?", "2 mln 520 ming so‘m"), T("Zinapoya: 1-pog‘ona 15 sm balandlikda, har biri 15 sm yuqori. 20-pog‘ona balandligi?", "3 m")]),
        B("logic", "Mantiqiy savollar", [T("Uchburchak burchaklari arifmetik progressiya tashkil qiladi. O‘rtanchasi?", "$60^\\circ$"), T("100 dan kichik 7 ga karrali natural sonlar nechta va yig‘indisi?", "14 ta, 735")]),
    ],
    "cards": [C("n-had", "$a_1 + (n-1)d$"), C("Yig‘indi", "$\\dfrac{a_1+a_n}{2}n$"), C("Ayirma", "$d = a_{n+1} - a_n$"), C("$d > 0$", "O‘suvchi"), C("$d < 0$", "Kamayuvchi"), C("$1 + 2 + \\dots + 100$", "5050"), C("O‘rta had", "Qo‘shnilar o‘rta arifmetigi"), C("Toq sonlar yig‘indisi", "$n^2$")],
    "terms": ["progressiya", "ayirma", "had", "yigindi", "ketma", "formula", "arifmetik", "gauss", "natural", "qator"],
    "questions": QS(r"""
Arifmetik progressiyaning n-hadi formulasi? | $a_n = a_1 + (n-1)d$ | $a_n = a_1 \cdot d^{n-1}$ | $a_n = a_1 + nd$ | $a_n = a_1 d$
$a_1 = 4$, $d = 3$. $a_{10}$? | 31 | 34 | 30 | 40
3; 7; 11; … progressiyaning ayirmasi? | 4 | 3 | 7 | −4
$a_1 = 50$, $d = -5$. $a_7$? | 20 | 15 | 25 | 85
$a_1 = 1$, $a_{20} = 39$. $S_{20}$? | 400 | 800 | 390 | 780
$1 + 2 + 3 + \dots + 40 = ?$ | 820 | 800 | 1640 | 780
$a_4 = 10$, $a_9 = 25$. $d$? | 3 | 5 | 15 | 2,5
$a_1 = 7$, $d = 2$, $a_n = 45$. $n$? | 20 | 19 | 21 | 38
8; $x$; 20 — arifmetik progressiya. $x$? | 14 | 12 | 16 | 28
$a_1 = 3$, $d = 2$. $S_{10}$? | 120 | 110 | 210 | 100
Dastlabki 10 ta toq natural son yig‘indisi? | 100 | 55 | 110 | 90
$a_n = 5n - 2$. Ayirma? | 5 | −2 | 3 | 2
$a_n = 5n - 2$. $a_1$? | 3 | 5 | −2 | 7
Arifmetik progressiyada $a_3 + a_7 = 20$. $a_5$? | 10 | 20 | 5 | 40
$a_1 = -6$, $d = 4$. Nechanchi haddan boshlab hadlar musbat? | 3-haddan | 2-haddan | 4-haddan | 5-haddan
Dastlabki $n$ ta natural son yig‘indisi? | $\dfrac{n(n+1)}{2}$ | $n^2$ | $n(n+1)$ | $\dfrac{n^2}{2}$
$a_1 = 2$, $d = 3$. Qaysi son shu progressiya hadi? | 29 | 30 | 28 | 31
$S_n = n^2 + 2n$. $a_1$? | 3 | 1 | 2 | 4
$S_n = n^2 + 2n$. $a_2$? | 5 | 8 | 3 | 6
Ikki xonali barcha juft sonlar nechta? | 45 | 44 | 50 | 90
Kinoteatrda 1-qatorda 12 o‘rin, har keyingisida 2 ta ko‘p. 10-qatorda? | 30 | 32 | 20 | 28
$a_1 = 10$, $d = -2$. $S_{11}$? | 0 | 10 | −10 | 110
"""),
}

L["8"] = {
    "slides": [
        S("title", "Geometrik progressiya", ["Algebra · 10-sinf · Takrorlash", "Shaxmat taxtasi afsonasi: har katakda donlar ikki barobar ko‘payadi"]),
        S("content", "Ta’rif", ["Har bir hadi oldingisini bir xil $q \\ne 0$ songa ko‘paytirishdan hosil bo‘ladi", "$b_{n+1} = b_n \\cdot q$, $q$ — maxraj", "$|q| > 1$: hadlar moduli o‘sadi, $|q| < 1$: kamayadi"], visual=chart(["b₁", "b₂", "b₃", "b₄", "b₅", "b₆"], [1, 2, 4, 8, 16, 32], "", "b₁ = 1, q = 2: har had ikki barobar katta")),
        S("formula", "n-had formulasi", ["Grafigi — ko‘rsatkichli egri chiziq nuqtalari", "Xarakteristik xossa: $b_n^2 = b_{n-1} \\cdot b_{n+1}$", "O‘rta had — qo‘shnilarning o‘rta geometrigi"], "b_n = b_1 \\cdot q^{n-1}", plot([("2^(x-1)", "q = 2"), ("3+2*(x-1)", "arifmetik, d = 2")], [1, 7], "Geometrik progressiya arifmetikdan ancha tez o‘sadi", "n", "")),
        S("formula", "Dastlabki n ta had yig‘indisi", ["$q \\ne 1$ uchun", "$q = 1$ bo‘lsa, $S_n = n b_1$", "Shaxmat taxtasi: $S_{64} = 2^{64} - 1 \\approx 1{,}8 \\cdot 10^{19}$ dona"], "S_n = \\dfrac{b_1(q^n - 1)}{q - 1}", plot([("2^x-1", "Sₙ = 2ⁿ − 1")], [1, 10], "Yig‘indi ham ko‘rsatkichli tezlikda o‘sadi", "n", "Sₙ")),
        S("formula", "Cheksiz kamayuvchi geometrik progressiya", ["$|q| < 1$ bo‘lsa, hadlar nolga intiladi", "Cheksiz ko‘p had yig‘indisi chekli son", "$1 + \\dfrac12 + \\dfrac14 + \\dots = 2$"], "S = \\dfrac{b_1}{1 - q}", plot([("2-2*0.5^x", "Sₙ"), ("2", "limit S = 2")], [0, 10], "Qismiy yig‘indilar 2 ga yaqinlashadi", "n", "", [0, 2.5])),
        S("example", "Misol", ["$b_1 = 3$, $q = 2$. $b_6$ va $S_6$?", "$b_6 = 3 \\cdot 2^5 = 96$", "$S_6 = \\dfrac{3(64 - 1)}{1} = 189$"]),
        S("content", "Hayotda", ["Bank foizi: har yili omonat $1 + p/100$ marta ortadi", "Bakteriyalar bo‘linishi, radioaktiv yemirilish", "Musiqa notalari chastotalari"], visual=plot([("1000*1.2^x", "20 % yillik omonat")], [0, 10], "1000 so‘m 10 yilda 6 barobardan ko‘p bo‘ladi", "yil", "so‘m")),
        S("summary", "Xulosa", ["$b_n = b_1 q^{n-1}$", "$S_n = \\dfrac{b_1(q^n - 1)}{q - 1}$", "$|q| < 1$: $S = \\dfrac{b_1}{1 - q}$"]),
    ],
    "worksheet": [
        B("calc", "n-hadni toping", [T("$b_1 = 2$, $q = 3$. $b_5 = ?$", "162"), T("$b_1 = 64$, $q = \\dfrac12$. $b_7 = ?$", "1"), T("1; −2; 4; … $b_8 = ?$", "−128")]),
        B("calc", "Yig‘indini toping", [T("$b_1 = 1$, $q = 2$. $S_{10} = ?$", "1023"), T("$b_1 = 3$, $q = 3$. $S_4 = ?$", "120"), T("$9 + 3 + 1 + \\dfrac13 + \\dots$", "13,5")]),
        B("find", "Yetishmayotganini toping", [T("$b_2 = 6$, $b_5 = 48$. $q = ?$", "2"), T("4; $x$; 36 — geometrik progressiya ($x > 0$). $x = ?$", "12"), T("$b_1 = 5$, $q = 2$, $b_n = 320$. $n = ?$", "7")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("3; 6; 12; 24 — geometrik progressiya.", True), TF("Geometrik progressiya maxraji nolga teng bo‘lishi mumkin.", False), TF("$q = -1$ bo‘lsa, hadlar ishorasi navbatlashadi.", True), TF("$|q| > 1$ da cheksiz yig‘indi mavjud.", False)]),
        B("life", "Hayotiy masalalar", [T("Bakteriya har soatda 2 ga bo‘linadi. 1 tadan 10 soatda nechta?", "1024"), T("1 mln so‘m yillik 10 % bilan. 2 yildan keyin?", "1 mln 210 ming so‘m"), T("To‘p 8 m dan tushib, har safar oldingi balandlikning yarmiga sakraydi. 4-sakrash balandligi?", "0,5 m")]),
        B("logic", "Mantiqiy savollar", [T("Qog‘oz qalinligi 0,1 mm. 10 marta buklansa, qalinligi?", "≈ 10 sm (102,4 mm)"), T("$0{,}(3) = 0{,}333\\dots$ ni oddiy kasrga aylantiring.", "$\\dfrac13$")]),
    ],
    "cards": [C("n-had", "$b_1 q^{n-1}$"), C("Maxraj", "$q = b_{n+1}/b_n$"), C("Yig‘indi", "$\\dfrac{b_1(q^n-1)}{q-1}$"), C("Cheksiz yig‘indi", "$\\dfrac{b_1}{1-q}$"), C("O‘rta had", "$b_n^2 = b_{n-1}b_{n+1}$"), C("$2^{10}$", "1024"), C("$1 + \\frac12 + \\frac14 + \\dots$", "2"), C("Bank foizi", "Geometrik progressiya")],
    "terms": ["progressiya", "maxraj", "geometrik", "had", "yigindi", "daraja", "foiz", "cheksiz", "ketma", "limit"],
    "questions": QS(r"""
Geometrik progressiyaning n-hadi formulasi? | $b_n = b_1 q^{n-1}$ | $b_n = b_1 + (n-1)q$ | $b_n = b_1 q^n$ | $b_n = b_1 n q$
$b_1 = 3$, $q = 2$. $b_5$? | 48 | 96 | 24 | 11
2; 6; 18; … progressiyaning maxraji? | 3 | 4 | 2 | 12
$b_1 = 81$, $q = \dfrac13$. $b_5$? | 1 | 3 | 27 | $\dfrac13$
$b_1 = 1$, $q = 2$. $S_8$? | 255 | 256 | 128 | 127
$b_3 = 12$, $b_5 = 48$ ($q > 0$). $q$? | 2 | 4 | 3 | 6
3; $x$; 27 ($x > 0$) — geometrik progressiya. $x$? | 9 | 15 | 12 | 81
$8 + 4 + 2 + 1 + \dots$ cheksiz yig‘indisi? | 16 | 15 | 12 | Cheksiz
Cheksiz kamayuvchi geometrik progressiya yig‘indisi formulasi? | $S = \dfrac{b_1}{1 - q}$ | $S = \dfrac{b_1}{q - 1}$ | $S = b_1(1 - q)$ | $S = \dfrac{b_1 q}{1 - q}$
$b_1 = 2$, $q = -1$. $S_{10}$? | 0 | 2 | 20 | −2
$b_n = 3 \cdot 2^n$. $b_1$? | 6 | 3 | 2 | 12
$b_1 = 5$, $q = 2$, $b_n = 160$. $n$? | 6 | 5 | 32 | 7
1 mln so‘m yillik 20 % bilan qo‘yildi. 2 yildan keyin? | 1 mln 440 ming | 1 mln 400 ming | 1 mln 200 ming | 2 mln 400 ming
Bakteriya har soatda ikkiga bo‘linadi. 1 tadan 6 soatda? | 64 | 12 | 32 | 36
$b_2 \cdot b_4 = 36$ ($b_3 > 0$). $b_3$? | 6 | 18 | 9 | 36
$1 + \dfrac13 + \dfrac19 + \dots = ?$ | 1,5 | 2 | 3 | $\dfrac43$
$b_1 = 2$, $q = 3$. $S_4$? | 80 | 54 | 26 | 162
$0{,}(6) = 0{,}666\dots$ oddiy kasr ko‘rinishida? | $\dfrac23$ | $\dfrac35$ | $\dfrac{6}{10}$ | $\dfrac{6}{11}$
Qaysi ketma-ketlik geometrik progressiya? | 5; 10; 20; 40 | 5; 10; 15; 20 | 1; 4; 9; 16 | 2; 3; 5; 8
$q = 1$ bo‘lsa, $S_n$? | $n b_1$ | $b_1$ | 0 | Aniqlanmagan
$b_1 = 16$, $q = -\dfrac12$. $b_4$? | −2 | 2 | −4 | 1
$2^{10} = ?$ | 1024 | 1000 | 512 | 2048
"""),
}

L["9"] = {
    "slides": [
        S("title", "Funksiya. Funksiyaning berilish usullari", ["Algebra · 10-sinf", "Taksi haqi masofaga, harorat vaqtga bog‘liq — bularning barchasi funksiya"]),
        S("content", "Funksiya tushunchasi", ["$X$ to‘plamning har bir $x$ elementiga $Y$ to‘plamning yagona $y$ elementi mos qo‘yilsa", "$y = f(x)$: $x$ — argument, $y$ — funksiya qiymati", "Bir $x$ ga ikki xil $y$ mos kelsa, bu funksiya emas"], visual=plot([("x^2", "funksiya: har x ga bitta y")], [-3, 3], "Vertikal to‘g‘ri chiziq grafikni ko‘pi bilan bir nuqtada kesadi", "x", "y")),
        S("content", "Aniqlanish va qiymatlar sohasi", ["$D(f)$ — argument qabul qila oladigan qiymatlar to‘plami", "$E(f)$ — funksiya qabul qiladigan qiymatlar to‘plami", "Maxraj nolga teng bo‘lmasin, juft ildiz ostidagi ifoda manfiy bo‘lmasin"], visual=plot([("(x-1)^0.5", "y = √(x − 1)")], [1, 10], "D(f) = [1; +∞), E(f) = [0; +∞)", "x", "y")),
        S("content", "Analitik usul", ["Funksiya formula bilan beriladi", "$y = 2x + 1$, $y = x^2$, $y = \\dfrac{1}{x}$", "Bo‘lakli berilishi ham mumkin: $y = |x|$"], visual=plot([("2*x+1", "y = 2x + 1"), ("abs(x)", "y = |x|"), ("1/x", "y = 1/x")], [0.2, 4], "Turli formulalar — turli grafiklar", "x", "y", [0, 9])),
        S("content", "Jadval usuli", ["Argument va funksiya qiymatlari jadvalda yoziladi", "Tajriba natijalari, kvadratlar jadvali, tariflar", "Kamchiligi: oraliq qiymatlar ko‘rinmaydi"], visual=chart(["x=1", "x=2", "x=3", "x=4", "x=5"], [1, 4, 9, 16, 25], "", "y = x² funksiyaning jadval qiymatlari")),
        S("content", "Grafik usul", ["Funksiya grafigi — $(x; f(x))$ nuqtalar to‘plami", "Ko‘rgazmali: o‘sish, kamayish, nollar bir qarashda ko‘rinadi", "Kardiogramma, harorat grafigi, valyuta kursi"], visual=plot([("sin(x)+0.3*sin(3*x)", "tajriba egri chizig‘i")], [0, 12.57], "Grafikdan funksiya xossalari o‘qiladi", "t", "y")),
        S("example", "Misol", ["$f(x) = \\dfrac{x + 3}{x - 2}$. $f(5)$ va $D(f)$?", "$f(5) = \\dfrac{8}{3}$", "$D(f)$: $x \\ne 2$, ya’ni $(-\\infty; 2) \\cup (2; +\\infty)$"]),
        S("summary", "Xulosa", ["Funksiya: har bir $x$ ga yagona $y$", "$D(f)$ — aniqlanish, $E(f)$ — qiymatlar sohasi", "Berilish usullari: analitik, jadval, grafik, so‘z bilan"]),
    ],
    "worksheet": [
        B("calc", "Qiymatini toping", [T("$f(x) = 3x - 2$. $f(4) = ?$", "10"), T("$f(x) = x^2 - 2x$. $f(-3) = ?$", "15"), T("$f(x) = \\dfrac{6}{x + 1}$. $f(2) = ?$", "2")]),
        B("find", "Aniqlanish sohasini toping", [T("$y = \\dfrac{1}{x - 5}$", "$x \\ne 5$"), T("$y = \\sqrt{x + 4}$", "$x \\ge -4$"), T("$y = \\dfrac{1}{\\sqrt{3 - x}}$", "$x < 3$")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Aylana biror $y = f(x)$ funksiyaning grafigi bo‘la oladi.", False), TF("$y = x^2$ ning qiymatlar sohasi $[0; +\\infty)$.", True), TF("$y = \\dfrac{1}{x}$ funksiya $x = 0$ da aniqlangan.", False), TF("Jadval ham funksiyani berish usuli.", True)]),
        B("draw", "Grafik chizing", [T("Jadval tuzib $y = x^2 - 1$ grafigini $[-3; 3]$ da chizing.", "Parabola, uchi (0; −1)"), T("$y = |x| - 2$ grafigini chizing.", "«V» shakl, uchi (0; −2)")]),
        B("life", "Hayotiy masalalar", [T("Taksi: chaqiruv 5000 so‘m, har km 2000 so‘m. Yo‘l haqi formulasi va 8 km uchun to‘lov?", "$y = 5000 + 2000x$; 21 000 so‘m"), T("Kvadrat yuzini tomoniga bog‘liq funksiya sifatida yozing. $D(f)$?", "$S = a^2$, $a > 0$"), T("Mobil tarif: oyiga 30 000 so‘m, limitdan oshgan har MB 50 so‘m. 200 MB oshsa?", "40 000 so‘m")]),
        B("match", "Juftini toping", [T("$y = 2x + 1$", "Analitik usul"), T("Kvadratlar jadvali", "Jadval usuli"), T("Kardiogramma", "Grafik usul"), T("«Har bir songa uning kvadratini mos qo‘yamiz»", "So‘z bilan")]),
    ],
    "cards": [C("$x$", "Argument"), C("$D(f)$", "Aniqlanish sohasi"), C("$E(f)$", "Qiymatlar sohasi"), C("Formula bilan berish", "Analitik usul"), C("$(x; f(x))$ nuqtalar to‘plami", "Grafik"), C("$y = \\sqrt{x}$ aniqlanish sohasi", "$x \\ge 0$"), C("$y = 1/x$ aniqlanish sohasi", "$x \\ne 0$"), C("Har $x$ ga yagona $y$", "Funksiya")],
    "terms": ["funksiya", "argument", "grafik", "jadval", "formula", "soha", "qiymat", "analitik", "moslik", "koordinata"],
    "questions": QS(r"""
Funksiya nima? | Har bir $x$ ga yagona $y$ mos qo‘yuvchi qoida | Har bir $x$ ga ikki $y$ mos qo‘yuvchi qoida | Ikki son yig‘indisi | Tenglama ildizi
$f(x) = 2x + 3$. $f(5)$? | 13 | 10 | 16 | 8
$f(x) = x^2 - 1$. $f(-2)$? | 3 | −5 | −3 | 5
$y = \dfrac{1}{x - 3}$ ning aniqlanish sohasi? | $x \ne 3$ | $x > 3$ | $x \ne 0$ | Barcha sonlar
$y = \sqrt{x - 2}$ ning aniqlanish sohasi? | $[2; +\infty)$ | $(2; +\infty)$ | $(-\infty; 2]$ | Barcha sonlar
$y = x^2$ ning qiymatlar sohasi? | $[0; +\infty)$ | Barcha sonlar | $(0; +\infty)$ | $(-\infty; 0]$
Funksiyani formula bilan berish usuli? | Analitik | Jadval | Grafik | Og‘zaki
$y = f(x)$ da $x$ nima deb ataladi? | Argument | Funksiya | Koeffitsiyent | Qiymat
Qaysi chiziq $y = f(x)$ funksiya grafigi bo‘la olmaydi? | Aylana | Parabola | To‘g‘ri chiziq (qiya) | Giperbola tarmog‘i
$f(x) = 3x - 6$ ning noli? | 2 | −6 | 3 | −2
$y = \dfrac{x}{x^2 - 4}$ ning aniqlanish sohasi? | $x \ne \pm 2$ | $x \ne 2$ | $x \ne 4$ | $x \ne 0$
$y = |x|$ ning qiymatlar sohasi? | $[0; +\infty)$ | Barcha sonlar | $(-\infty; 0]$ | $(0; +\infty)$
$f(x) = x^2 + 1$. $f(a + 1)$? | $a^2 + 2a + 2$ | $a^2 + 2$ | $a^2 + 1$ | $a^2 + 2a + 1$
$y = \sqrt{9 - x^2}$ ning aniqlanish sohasi? | $[-3; 3]$ | $(-3; 3)$ | $[0; 3]$ | $x \le 3$
$f(x) = \dfrac{12}{x}$. $f(x) = 4$ bo‘ladigan $x$? | 3 | 48 | 8 | $\dfrac13$
Grafik $Oy$ o‘qini qaysi nuqtada kesadi? | $(0; f(0))$ | $(f(0); 0)$ | $(1; f(1))$ | $(0; 0)$
$y = 5$ funksiyaning grafigi? | $Ox$ ga parallel to‘g‘ri chiziq | $Oy$ ga parallel to‘g‘ri chiziq | Nuqta | Parabola
$y = 2x - 1$ ning qiymatlar sohasi? | Barcha haqiqiy sonlar | $[-1; +\infty)$ | $(0; +\infty)$ | $[2; +\infty)$
Taksi: 4000 so‘m + har km 1500 so‘m. 6 km uchun? | 13 000 so‘m | 9000 so‘m | 10 000 so‘m | 33 000 so‘m
$y = \dfrac{1}{\sqrt{x}}$ ning aniqlanish sohasi? | $(0; +\infty)$ | $[0; +\infty)$ | $x \ne 0$ | Barcha sonlar
$f(x) = x^2$, $g(x) = x + 1$. $f(g(2))$? | 9 | 5 | 6 | 7
Vertikal to‘g‘ri chiziq funksiya grafigini ko‘pi bilan necha nuqtada kesadi? | 1 | 2 | Cheksiz ko‘p | 0
"""),
}

if __name__ == "__main__":
    doc = {"subject": "algebra", "grade": 10, "language": "uz", "lessons": L}
    FILE.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print({k: len(v["questions"]) for k, v in L.items()})
