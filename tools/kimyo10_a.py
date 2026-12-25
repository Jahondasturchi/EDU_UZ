"""Hand-written materials for Kimyo 10 (uz), lessons 1-5."""
import json
from pathlib import Path

from fizika10_a import B, C, S, T, TF, chart, plot, scene
from fizika10_b import QS

FILE = Path(__file__).resolve().parent.parent / "backend/materials/demo/kimyo-10-uz.json"
L = {}

L["1"] = {
    "slides": [
        S("title", "Organik kimyo tarixi. Organik birikmalarning o‘ziga xos xususiyati", ["Kimyo · 10-sinf", "Shakar, benzin, plastmassa, DNK — barchasining asosi uglerod"]),
        S("content", "Organik kimyo nimani o‘rganadi?", ["Uglerod birikmalari (uglevodorodlar va ularning hosilalari) kimyosi", "Istisno: $\\text{CO}$, $\\text{CO}_2$, karbonatlar, karbidlar — anorganik", "Tarkibida asosan C, H, O, N, shuningdek S, P, galogenlar"], visual=chart(["Organik", "Anorganik"], [30, 0.7], "mln", "Ma’lum birikmalar soni (taxminan)")),
        S("content", "Tarixdan", ["1807: Berselius «organik kimyo» atamasini kiritdi, «hayotiy kuch» (vitalizm) nazariyasi", "1828: Vyoler anorganik moddadan mochevina oldi — vitalizmga zarba", "1861: Butlerov kimyoviy tuzilish nazariyasini yaratdi"], visual=chart(["1807", "1828", "1845", "1861"], [1, 2, 3, 4], "", "Berselius → Vyoler → Kolbe (sirka kislota) → Butlerov")),
        S("content", "Nega organik birikmalar bunchalik ko‘p?", ["Uglerod to‘rt valentli", "Uglerod atomlari o‘zaro bog‘lanib zanjir va halqalar hosil qiladi", "Oddiy, qo‘sh va uch bog‘lar; izomeriya hodisasi"], visual=scene("atom", "Uglerod atomi: tashqi qavatda 4 ta elektron")),
        S("content", "O‘ziga xos xususiyatlari", ["Bog‘lanish asosan kovalent", "Past suyuqlanish va qaynash harorati, ko‘pi yonuvchan", "Qizdirilganda parchalanadi, ko‘pchiligi suvda erimaydi", "Reaksiyalari sekin va bir necha yo‘nalishda boradi"], visual=chart(["Osh tuzi", "Shakar", "Parafin"], [801, 186, 55], "°C", "Suyuqlanish harorati: organik moddalarda ancha past")),
        S("formula", "Yonish", ["Organik moddalar yonganda $\\text{CO}_2$ va $\\text{H}_2\\text{O}$ hosil bo‘ladi", "Metan — tabiiy gazning asosiy qismi", "Yonishda ko‘p issiqlik ajraladi"], "\\text{CH}_4 + 2\\text{O}_2 \\rightarrow \\text{CO}_2 + 2\\text{H}_2\\text{O}", scene("molecules", "Molekulalar to‘qnashib, yangi moddalar hosil qiladi")),
        S("content", "Ahamiyati", ["Yoqilg‘i: gaz, benzin, kerosin", "Polimerlar: plastmassa, kauchuk, tolalar", "Dori-darmon, bo‘yoq, oziq-ovqat, tirik organizm moddalari"]),
        S("summary", "Xulosa", ["Organik kimyo — uglerod birikmalari kimyosi", "Vyoler tajribasi vitalizmni rad etdi", "Kovalent bog‘, past suyuqlanish harorati, yonuvchanlik"]),
    ],
    "worksheet": [
        B("match", "Olim va kashfiyot", [T("Berselius", "«Organik kimyo» atamasi"), T("Vyoler", "Mochevina sintezi"), T("Butlerov", "Tuzilish nazariyasi"), T("Kolbe", "Sirka kislota sintezi")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("$\\text{CO}_2$ organik moddalarga kiradi.", False), TF("Organik birikmalarda uglerod to‘rt valentli.", True), TF("Ko‘pchilik organik moddalar yonuvchan.", True), TF("Organik moddalar faqat tirik organizmda hosil bo‘ladi.", False)]),
        B("find", "Organik moddalarni ajrating", [T("$\\text{CH}_4$, $\\text{NaCl}$, $\\text{C}_2\\text{H}_5\\text{OH}$, $\\text{CaCO}_3$", "$\\text{CH}_4$, $\\text{C}_2\\text{H}_5\\text{OH}$"), T("$\\text{H}_2\\text{O}$, $\\text{C}_6\\text{H}_{12}\\text{O}_6$, $\\text{CO}$, $\\text{CH}_3\\text{COOH}$", "$\\text{C}_6\\text{H}_{12}\\text{O}_6$, $\\text{CH}_3\\text{COOH}$")]),
        B("calc", "Hisoblang", [T("$\\text{CH}_4$ ning molyar massasi?", "16 g/mol"), T("Metandagi uglerodning massa ulushi?", "75 %"), T("$\\text{C}_2\\text{H}_6$ ning molyar massasi?", "30 g/mol")], "$A_r(\\text{C}) = 12$, $A_r(\\text{H}) = 1$"),
        B("life", "Hayotiy savollar", [T("Uyingizdagi beshta organik moddani ayting.", "Shakar, sirka, yog‘, sovun, plastmassa…"), T("Nima uchun shakar qizdirilganda qorayadi?", "Parchalanib, ko‘mir (uglerod) hosil bo‘ladi"), T("Tabiiy gaz yonganda qanday moddalar hosil bo‘ladi?", "Karbonat angidrid va suv")]),
    ],
    "cards": [C("Uglerod birikmalari kimyosi", "Organik kimyo"), C("Mochevinani sintez qilgan", "Vyoler"), C("Tuzilish nazariyasi muallifi", "Butlerov"), C("Uglerod valentligi", "IV"), C("«Hayotiy kuch» nazariyasi", "Vitalizm"), C("Metan formulasi", "$\\text{CH}_4$"), C("Organik moddalardagi bog‘", "Kovalent"), C("Yonish mahsulotlari", "$\\text{CO}_2$ va $\\text{H}_2\\text{O}$")],
    "terms": ["uglerod", "organik", "metan", "vitalizm", "butlerov", "kovalent", "mochevina", "valentlik", "sintez", "yonish"],
    "questions": QS(r"""
Organik kimyo nimani o‘rganadi? | Uglerod birikmalarini | Metallarni | Kislotalar va asoslarni | Faqat tirik organizmlarni
«Organik kimyo» atamasini kim kiritgan? | Berselius | Butlerov | Vyoler | Mendeleyev
Mochevinani anorganik moddadan kim sintez qilgan? | Vyoler | Berselius | Kolbe | Butlerov
Vyoler mochevinani qaysi yili oldi? | 1828 | 1807 | 1861 | 1869
Kimyoviy tuzilish nazariyasi muallifi? | Butlerov | Vyoler | Lomonosov | Avogadro
Organik birikmalarda uglerod valentligi? | IV | II | III | VI
Qaysi modda organik? | $\text{C}_2\text{H}_5\text{OH}$ | $\text{CO}_2$ | $\text{CaCO}_3$ | $\text{NaCl}$
Qaysi modda organik emas? | $\text{CO}$ | $\text{CH}_4$ | $\text{C}_6\text{H}_6$ | $\text{CH}_3\text{OH}$
Organik moddalardagi asosiy bog‘lanish turi? | Kovalent | Ion | Metall | Vodorod
Organik moddalar to‘la yonganda nima hosil bo‘ladi? | $\text{CO}_2$ va $\text{H}_2\text{O}$ | $\text{CO}$ va $\text{H}_2$ | $\text{C}$ va $\text{O}_2$ | $\text{H}_2\text{O}_2$
«Hayotiy kuch» haqidagi ta’limot? | Vitalizm | Atomizm | Flogiston | Alkimyo
Organik moddalarning ko‘pligi sababi? | Uglerod atomlari zanjir va halqa hosil qiladi | Uglerod kam uchraydi | Uglerod inert | Uglerod metall
Metanning molyar massasi? | 16 g/mol | 12 g/mol | 18 g/mol | 44 g/mol
Metanda uglerodning massa ulushi? | 75 % | 25 % | 50 % | 80 %
Tabiiy gazning asosiy tarkibiy qismi? | Metan | Propan | Butan | Etilen
Organik moddalarning suyuqlanish harorati odatda… | past | juda yuqori | 1000 °C dan yuqori | aniqlanmaydi
Sirka kislotani birinchi sintez qilgan olim? | Kolbe | Vyoler | Bertlo | Zinin
Organik birikmalar tarkibida doimo qaysi element bo‘ladi? | Uglerod | Kislorod | Azot | Oltingugurt
Hozir ma’lum organik birikmalar soni taxminan? | Bir necha o‘n million | Bir necha ming | Yuz ming | Yuzta
Shakar qizdirilganda qorayishi nimani ko‘rsatadi? | Tarkibida uglerod borligini | Tarkibida metall borligini | Uning tuz ekanini | Uning erimasligini
"""),
}

L["2"] = {
    "slides": [
        S("title", "Organik birikmalarning tuzilish nazariyasi", ["Kimyo · 10-sinf", "Bir xil tarkib — har xil modda. Qanday qilib?"]),
        S("content", "Butlerov nazariyasining asosiy qoidalari", ["1. Atomlar molekulada valentligiga muvofiq ma’lum tartibda bog‘langan", "2. Moddaning xossalari tarkibigagina emas, tuzilishiga ham bog‘liq", "3. Molekuladagi atomlar va atomlar guruhi bir-biriga o‘zaro ta’sir ko‘rsatadi", "4. Xossalarga qarab tuzilishni, tuzilishga qarab xossalarni aytish mumkin"]),
        S("content", "Formulalar turlari", ["Molekulyar: $\\text{C}_4\\text{H}_{10}$", "Tuzilish (struktura): har bir bog‘ chiziqcha bilan", "Qisqartirilgan tuzilish: $\\text{CH}_3{-}\\text{CH}_2{-}\\text{CH}_2{-}\\text{CH}_3$"], visual=scene("molecules", "Atomlar ma’lum tartibda bog‘lanib molekula hosil qiladi")),
        S("content", "Uglerod zanjirlari", ["To‘g‘ri (tarmoqlanmagan) zanjir", "Tarmoqlangan zanjir", "Yopiq zanjir (halqa)", "Oddiy $\\text{C}{-}\\text{C}$, qo‘sh $\\text{C}{=}\\text{C}$, uch $\\text{C}{\\equiv}\\text{C}$ bog‘lar"], visual=chart(["C–C", "C=C", "C≡C"], [0.154, 0.134, 0.120], "nm", "Bog‘ karraliligi ortsa, uzunligi qisqaradi")),
        S("content", "Izomerlar", ["Tarkibi bir xil, tuzilishi va xossalari har xil moddalar", "$\\text{C}_4\\text{H}_{10}$: butan (qaynash $-0{,}5$ °C) va izobutan ($-11{,}7$ °C)", "$\\text{C}_2\\text{H}_6\\text{O}$: etil spirt (suyuqlik) va dimetil efir (gaz)"], visual=chart(["Butan", "Izobutan", "Etanol", "Dimetil efir"], [-0.5, -11.7, 78, -24], "°C", "Izomerlarning qaynash haroratlari farq qiladi")),
        S("content", "Atomlarning o‘zaro ta’siri", ["$\\text{CH}_4$ dagi vodorod va $\\text{CH}_3\\text{OH}$ dagi OH vodorodi turlicha", "Spirtdagi OH vodorodi natriy bilan almashinadi, metandagi — yo‘q", "Sirka kislotada OH vodorodi yanada harakatchan"]),
        S("content", "Gomologlar", ["Tuzilishi va xossalari o‘xshash, tarkibi bir yoki bir necha $\\text{CH}_2$ guruhga farq qiladigan moddalar", "$\\text{CH}_4$, $\\text{C}_2\\text{H}_6$, $\\text{C}_3\\text{H}_8$ … — alkanlar: $\\text{C}_n\\text{H}_{2n+2}$", "$\\text{CH}_2$ — gomologik farq"], visual=plot([("14*x+2", "M(CₙH₂ₙ₊₂)")], [1, 10], "Alkanlar molyar massasi har gomologda 14 ga ortadi", "n", "M, g/mol")),
        S("summary", "Xulosa", ["Xossalar tuzilishga bog‘liq", "Izomerlar: tarkib bir xil, tuzilish har xil", "Gomologlar: $\\text{CH}_2$ ga farq qiladi"]),
    ],
    "worksheet": [
        B("find", "Formulani yozing", [T("Propanning qisqartirilgan tuzilish formulasi", "$\\text{CH}_3{-}\\text{CH}_2{-}\\text{CH}_3$"), T("$\\text{C}_5\\text{H}_{12}$ dan keyingi gomolog", "$\\text{C}_6\\text{H}_{14}$"), T("7 ta uglerodli alkan formulasi", "$\\text{C}_7\\text{H}_{16}$")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Izomerlarning molekulyar formulasi bir xil.", True), TF("Gomologlar tarkibi $\\text{CH}_3$ guruhga farq qiladi.", False), TF("Moddaning xossalari faqat tarkibiga bog‘liq.", False), TF("Butan va izobutan — izomerlar.", True)]),
        B("calc", "Hisoblang", [T("$\\text{C}_3\\text{H}_8$ molyar massasi?", "44 g/mol"), T("Molyar massasi 72 bo‘lgan alkan?", "$\\text{C}_5\\text{H}_{12}$"), T("$\\text{C}_4\\text{H}_{10}$ da vodorodning massa ulushi?", "≈ 17,2 %")], "$A_r(\\text{C}) = 12$, $A_r(\\text{H}) = 1$"),
        B("draw", "Tuzilish formulalarini chizing", [T("$\\text{C}_4\\text{H}_{10}$ ning ikki izomerini chizing.", "Butan va 2-metilpropan"), T("$\\text{C}_5\\text{H}_{12}$ ning uch izomerini chizing.", "Pentan, 2-metilbutan, 2,2-dimetilpropan")]),
        B("match", "Juftini toping", [T("Tarkibi bir xil, tuzilishi har xil", "Izomerlar"), T("$\\text{CH}_2$ ga farq qiladi", "Gomologlar"), T("$\\text{C}_n\\text{H}_{2n+2}$", "Alkanlar"), T("Bog‘lar chiziqcha bilan", "Tuzilish formulasi")]),
    ],
    "cards": [C("Tuzilish nazariyasi", "Butlerov, 1861"), C("Tarkibi bir xil, tuzilishi har xil", "Izomerlar"), C("$\\text{CH}_2$ ga farq qiluvchi qator", "Gomologlar"), C("Alkanlar umumiy formulasi", "$\\text{C}_n\\text{H}_{2n+2}$"), C("Gomologik farq", "$\\text{CH}_2$"), C("$\\text{C}_4\\text{H}_{10}$ izomerlari soni", "2"), C("$\\text{C}_5\\text{H}_{12}$ izomerlari soni", "3"), C("Yopiq uglerod zanjiri", "Halqa")],
    "terms": ["izomer", "gomolog", "tuzilish", "zanjir", "butan", "formula", "valentlik", "molekula", "halqa", "nazariya"],
    "questions": QS(r"""
Tuzilish nazariyasini kim yaratgan? | Butlerov | Mendeleyev | Vyoler | Berselius
Tuzilish nazariyasi qaysi yili e’lon qilingan? | 1861 | 1828 | 1869 | 1807
Izomerlar nima? | Tarkibi bir xil, tuzilishi har xil moddalar | Tarkibi $\text{CH}_2$ ga farq qiladigan moddalar | Bir xil moddaning turli holati | Turli elementlar atomlari
Gomologlar nima? | Tuzilishi o‘xshash, tarkibi $\text{CH}_2$ ga farq qiluvchi moddalar | Tarkibi bir xil moddalar | Izotoplar | Allotropik shakllar
Gomologik farq? | $\text{CH}_2$ | $\text{CH}_3$ | $\text{CH}_4$ | $\text{H}_2$
Alkanlarning umumiy formulasi? | $\text{C}_n\text{H}_{2n+2}$ | $\text{C}_n\text{H}_{2n}$ | $\text{C}_n\text{H}_{2n-2}$ | $\text{C}_n\text{H}_{n}$
$\text{C}_4\text{H}_{10}$ ning nechta izomeri bor? | 2 | 3 | 1 | 4
$\text{C}_5\text{H}_{12}$ ning nechta izomeri bor? | 3 | 2 | 4 | 5
Butanning izomeri? | 2-metilpropan | Propan | Pentan | Buten
Etil spirtning izomeri? | Dimetil efir | Metil spirt | Etan | Sirka kislota
Propanning molyar massasi? | 44 g/mol | 42 g/mol | 30 g/mol | 58 g/mol
Metanning gomologi? | Etan | Etilen | Atsetilen | Benzol
Butlerov nazariyasiga ko‘ra moddaning xossalari nimaga bog‘liq? | Tarkibi va tuzilishiga | Faqat tarkibiga | Faqat massasiga | Faqat rangiga
8 ta uglerodli alkan formulasi? | $\text{C}_8\text{H}_{18}$ | $\text{C}_8\text{H}_{16}$ | $\text{C}_8\text{H}_{14}$ | $\text{C}_8\text{H}_{20}$
Molyar massasi 58 g/mol bo‘lgan alkan? | $\text{C}_4\text{H}_{10}$ | $\text{C}_3\text{H}_8$ | $\text{C}_5\text{H}_{12}$ | $\text{C}_2\text{H}_6$
Qaysi bog‘ eng qisqa? | Uch bog‘ | Qo‘sh bog‘ | Oddiy bog‘ | Hammasi teng
Uglerod zanjirlari qanday bo‘lishi mumkin? | To‘g‘ri, tarmoqlangan, yopiq | Faqat to‘g‘ri | Faqat yopiq | Faqat tarmoqlangan
Butan va izobutan nimasi bilan farq qiladi? | Tuzilishi va qaynash harorati bilan | Molekulyar formulasi bilan | Molyar massasi bilan | Atomlar soni bilan
Qo‘shni gomologlar molyar massasi qanchaga farq qiladi? | 14 | 12 | 16 | 2
$\text{C}_3\text{H}_8$ dagi uglerodning massa ulushi? | ≈ 81,8 % | 75 % | ≈ 18,2 % | 80 %
"""),
}

L["3"] = {
    "slides": [
        S("title", "Organik birikmalarda uglerodning valentligi va oksidlanish darajasi", ["Kimyo · 10-sinf", "Valentlik doim IV, oksidlanish darajasi esa −4 dan +4 gacha"]),
        S("content", "Uglerod atomining tuzilishi", ["Asosiy holat: $1s^2 2s^2 2p^2$ — 2 ta juftlashmagan elektron", "Qo‘zg‘algan holat: $1s^2 2s^1 2p^3$ — 4 ta juftlashmagan elektron", "Shuning uchun organik birikmalarda uglerod IV valentli"], visual=scene("atom", "Uglerod: yadro atrofida 6 ta elektron, tashqi qavatda 4 ta")),
        S("content", "Gibridlanish", ["$sp^3$: 4 ta oddiy bog‘, burchak $109{,}5^\\circ$, tetraedr (metan)", "$sp^2$: qo‘sh bog‘, burchak $120^\\circ$, yassi (etilen)", "$sp$: uch bog‘, burchak $180^\\circ$, chiziqli (atsetilen)"], visual=chart(["sp³", "sp²", "sp"], [109.5, 120, 180], "°", "Gibridlanish turiga ko‘ra valent burchak")),
        S("content", "Sigma va pi bog‘lar", ["$\\sigma$-bog‘: orbitallar yadrolarni tutashtiruvchi chiziq bo‘ylab qoplanadi, mustahkam", "$\\pi$-bog‘: yon tomondan qoplanish, kuchsizroq", "Oddiy bog‘: $1\\sigma$; qo‘sh: $1\\sigma + 1\\pi$; uch: $1\\sigma + 2\\pi$"], visual=chart(["C–C", "C=C", "C≡C"], [348, 612, 838], "kJ/mol", "Bog‘ energiyasi karralilik bilan ortadi")),
        S("content", "Oksidlanish darajasi qanday topiladi?", ["Har bir uglerod atomi uchun alohida hisoblanadi", "$\\text{C}{-}\\text{H}$ bog‘i: $-1$; $\\text{C}{-}\\text{C}$: $0$; $\\text{C}{-}\\text{O}$, $\\text{C}{-}\\text{Cl}$: $+1$ (har bir bog‘ uchun)", "Valentlik baribir IV bo‘lib qoladi"]),
        S("example", "Misollar", ["$\\text{CH}_4$: $-4$; $\\text{CH}_3\\text{OH}$: $-2$; $\\text{HCHO}$: $0$", "$\\text{HCOOH}$: $+2$; $\\text{CO}_2$: $+4$", "$\\text{CH}_3{-}\\text{CH}_3$: har biri $-3$"], visual=chart(["CH₄", "CH₃OH", "HCHO", "HCOOH", "CO₂"], [-4, -2, 0, 2, 4], "", "Oksidlanish qatorida uglerodning oksidlanish darajasi")),
        S("example", "Etanol misolida", ["$\\text{CH}_3{-}\\text{CH}_2{-}\\text{OH}$", "$\\text{CH}_3$ dagi uglerod: 3 ta H → $-3$", "$\\text{CH}_2\\text{OH}$ dagi uglerod: 2 ta H ($-2$) va 1 ta O ($+1$) → $-1$"]),
        S("summary", "Xulosa", ["Valentlik — IV, oksidlanish darajasi $-4 \\dots +4$", "$sp^3$, $sp^2$, $sp$ gibridlanish", "Oddiy bog‘ $\\sigma$, karrali bog‘larda $\\pi$ ham bor"]),
    ],
    "worksheet": [
        B("calc", "Oksidlanish darajasini toping", [T("$\\text{CH}_4$ dagi C", "−4"), T("$\\text{CH}_3\\text{Cl}$ dagi C", "−2"), T("$\\text{CCl}_4$ dagi C", "+4"), T("$\\text{C}_2\\text{H}_4$ dagi har bir C", "−2")]),
        B("find", "Gibridlanish turini aniqlang", [T("Metandagi uglerod", "$sp^3$"), T("Etilendagi uglerod", "$sp^2$"), T("Atsetilendagi uglerod", "$sp$"), T("$\\text{CO}_2$ dagi uglerod", "$sp$")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Organik birikmalarda uglerod valentligi har doim IV.", True), TF("Qo‘sh bog‘ ikkita $\\sigma$-bog‘dan iborat.", False), TF("Metan molekulasi tetraedr shaklida.", True), TF("$\\pi$-bog‘ $\\sigma$-bog‘dan mustahkam.", False)]),
        B("calc", "Bog‘larni sanang", [T("$\\text{C}_2\\text{H}_6$ da nechta $\\sigma$-bog‘?", "7"), T("$\\text{C}_2\\text{H}_4$ da $\\sigma$ va $\\pi$ bog‘lar?", "5 ta σ, 1 ta π"), T("$\\text{C}_2\\text{H}_2$ da $\\sigma$ va $\\pi$ bog‘lar?", "3 ta σ, 2 ta π")]),
        B("match", "Juftini toping", [T("$sp^3$", "$109{,}5^\\circ$, tetraedr"), T("$sp^2$", "$120^\\circ$, yassi"), T("$sp$", "$180^\\circ$, chiziqli"), T("Uch bog‘", "$1\\sigma + 2\\pi$")]),
    ],
    "cards": [C("Uglerod valentligi", "IV"), C("Metandagi C oksidlanish darajasi", "−4"), C("$\\text{CO}_2$ dagi C oksidlanish darajasi", "+4"), C("$sp^3$ burchagi", "$109{,}5^\\circ$"), C("$sp^2$ burchagi", "$120^\\circ$"), C("$sp$ burchagi", "$180^\\circ$"), C("Qo‘sh bog‘ tarkibi", "$1\\sigma + 1\\pi$"), C("Metan shakli", "Tetraedr")],
    "terms": ["valentlik", "gibridlanish", "sigma", "orbital", "tetraedr", "elektron", "oksidlanish", "uglerod", "etilen", "atsetilen"],
    "questions": QS(r"""
Organik birikmalarda uglerod valentligi? | IV | II | III | V
Metanda uglerodning oksidlanish darajasi? | −4 | +4 | 0 | −2
$\text{CO}_2$ da uglerodning oksidlanish darajasi? | +4 | −4 | +2 | 0
Metandagi uglerodning gibridlanish turi? | $sp^3$ | $sp^2$ | $sp$ | Gibridlanmagan
Etilendagi uglerodning gibridlanish turi? | $sp^2$ | $sp^3$ | $sp$ | $sp^3d$
Atsetilendagi uglerodning gibridlanish turi? | $sp$ | $sp^2$ | $sp^3$ | $sp^3d^2$
$sp^3$ gibridlanishda valent burchak? | $109{,}5^\circ$ | $120^\circ$ | $180^\circ$ | $90^\circ$
$sp^2$ gibridlanishda valent burchak? | $120^\circ$ | $109{,}5^\circ$ | $180^\circ$ | $90^\circ$
Metan molekulasining shakli? | Tetraedr | Yassi uchburchak | Chiziqli | Kub
Qo‘sh bog‘ nimalardan iborat? | $1\sigma + 1\pi$ | $2\sigma$ | $2\pi$ | $1\sigma + 2\pi$
Uch bog‘ nimalardan iborat? | $1\sigma + 2\pi$ | $3\sigma$ | $2\sigma + 1\pi$ | $3\pi$
Qo‘zg‘algan holatdagi uglerodning juftlashmagan elektronlari soni? | 4 | 2 | 6 | 3
Uglerodning asosiy holatdagi elektron formulasi? | $1s^2 2s^2 2p^2$ | $1s^2 2s^1 2p^3$ | $1s^2 2s^2 2p^4$ | $1s^2 2s^2$
$\text{CH}_3\text{OH}$ da uglerodning oksidlanish darajasi? | −2 | −4 | 0 | +2
$\text{HCHO}$ da uglerodning oksidlanish darajasi? | 0 | −2 | +2 | +4
$\text{HCOOH}$ da uglerodning oksidlanish darajasi? | +2 | 0 | +4 | −2
Etandagi har bir uglerodning oksidlanish darajasi? | −3 | −4 | −2 | 0
Etan molekulasida nechta $\sigma$-bog‘ bor? | 7 | 6 | 8 | 1
Etilen molekulasida nechta $\pi$-bog‘ bor? | 1 | 2 | 0 | 5
Qaysi bog‘ mustahkamroq? | $\sigma$-bog‘ | $\pi$-bog‘ | Ikkalasi teng | Vodorod bog‘
"""),
}

L["4"] = {
    "slides": [
        S("title", "Izomeriya va uning turlari", ["Kimyo · 10-sinf", "Bir xil atomlar — turlicha yig‘ilgan «konstruktor»"]),
        S("content", "Izomeriya nima?", ["Tarkibi va molekulyar massasi bir xil, tuzilishi va xossalari har xil moddalar mavjud bo‘lishi", "Bunday moddalar izomerlar deyiladi", "Ikki katta guruh: tuzilish (struktura) va fazoviy izomeriya"], visual=plot([("2^(x-3)", "izomerlar soni (taxminiy o‘sish)")], [4, 10], "Uglerod atomlari ko‘paygan sari izomerlar soni keskin ortadi", "C atomlari soni", "izomerlar")),
        S("content", "Uglerod skeleti izomeriyasi", ["Zanjirning tarmoqlanishi bilan farq qiladi", "$\\text{C}_4\\text{H}_{10}$: butan va 2-metilpropan", "$\\text{C}_5\\text{H}_{12}$: pentan, 2-metilbutan, 2,2-dimetilpropan"], visual=chart(["C₄H₁₀", "C₅H₁₂", "C₆H₁₄", "C₇H₁₆", "C₈H₁₈"], [2, 3, 5, 9, 18], "", "Alkanlar izomerlari soni")),
        S("content", "Holat izomeriyasi", ["Karrali bog‘ yoki funksional guruh o‘rni bilan farq qiladi", "Buten-1: $\\text{CH}_2{=}\\text{CH}{-}\\text{CH}_2{-}\\text{CH}_3$ va buten-2: $\\text{CH}_3{-}\\text{CH}{=}\\text{CH}{-}\\text{CH}_3$", "Propanol-1 va propanol-2"]),
        S("content", "Sinflararo izomeriya", ["Izomerlar turli sinflarga mansub", "$\\text{C}_2\\text{H}_6\\text{O}$: etanol (spirt) va dimetil efir (oddiy efir)", "$\\text{C}_3\\text{H}_6$: propen (alken) va siklopropan (sikloalkan)"], visual=chart(["Etanol", "Dimetil efir"], [78, -24], "°C", "Sinflararo izomerlar qaynash harorati keskin farq qiladi")),
        S("content", "Fazoviy izomeriya", ["Geometrik (sis-trans): o‘rinbosarlar qo‘sh bog‘ning bir yoki turli tomonida", "Sis-buten-2 va trans-buten-2", "Optik: molekula va uning ko‘zgudagi aksi ustma-ust tushmaydi (o‘ng va chap qo‘l kabi)"]),
        S("example", "Misol", ["$\\text{C}_4\\text{H}_8$ izomerlari: buten-1, sis-buten-2, trans-buten-2, 2-metilpropen", "shuningdek siklobutan va metilsiklopropan", "Jami 6 ta izomer"]),
        S("summary", "Xulosa", ["Tuzilish izomeriyasi: skelet, holat, sinflararo", "Fazoviy izomeriya: geometrik (sis-trans) va optik", "Izomerlar xossalari bilan farq qiladi"]),
    ],
    "worksheet": [
        B("find", "Izomeriya turini aniqlang", [T("Butan va 2-metilpropan", "Uglerod skeleti"), T("Buten-1 va buten-2", "Holat (qo‘sh bog‘ o‘rni)"), T("Etanol va dimetil efir", "Sinflararo"), T("Sis-buten-2 va trans-buten-2", "Geometrik")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Izomerlarning molyar massasi bir xil.", True), TF("Propanning izomerlari bor.", False), TF("Propen va siklopropan — sinflararo izomerlar.", True), TF("Sis-trans izomeriya alkanlarda uchraydi.", False)]),
        B("draw", "Izomerlarni yozing", [T("$\\text{C}_5\\text{H}_{12}$ ning barcha izomerlari tuzilish formulasi", "3 ta"), T("$\\text{C}_3\\text{H}_8\\text{O}$ ning uch izomeri", "Propanol-1, propanol-2, metil etil efir")]),
        B("calc", "Sanang", [T("$\\text{C}_6\\text{H}_{14}$ ning nechta izomeri bor?", "5"), T("$\\text{C}_3\\text{H}_7\\text{Cl}$ ning nechta izomeri bor?", "2"), T("$\\text{C}_4\\text{H}_9\\text{Cl}$ ning nechta tuzilish izomeri bor?", "4")]),
        B("match", "Juftini toping", [T("Zanjir tarmoqlanishi", "Skelet izomeriyasi"), T("Funksional guruh o‘rni", "Holat izomeriyasi"), T("Spirt va efir", "Sinflararo izomeriya"), T("Ko‘zgudagi aks", "Optik izomeriya")]),
    ],
    "cards": [C("Zanjir tarmoqlanishi bilan farq", "Skelet izomeriyasi"), C("Qo‘sh bog‘ o‘rni bilan farq", "Holat izomeriyasi"), C("Turli sinf moddalari", "Sinflararo izomeriya"), C("Sis-trans", "Geometrik izomeriya"), C("Ko‘zgu aksi", "Optik izomeriya"), C("Etanolning izomeri", "Dimetil efir"), C("Propenning izomeri", "Siklopropan"), C("$\\text{C}_6\\text{H}_{14}$ izomerlari", "5 ta")],
    "terms": ["izomeriya", "skelet", "holat", "optik", "geometrik", "buten", "efir", "spirt", "zanjir", "fazoviy"],
    "questions": QS(r"""
Izomeriya nima? | Tarkibi bir xil, tuzilishi har xil moddalar mavjudligi | Moddaning agregat holati o‘zgarishi | Atomlar yadrosi farqi | Moddaning erishi
Butan va 2-metilpropan qaysi izomeriya turi? | Uglerod skeleti | Holat | Sinflararo | Optik
Buten-1 va buten-2 qaysi izomeriya turi? | Holat | Skelet | Sinflararo | Geometrik
Etanol va dimetil efir qaysi izomeriya turi? | Sinflararo | Skelet | Holat | Optik
Sis-trans izomeriya qaysi turga kiradi? | Geometrik (fazoviy) | Skelet | Sinflararo | Holat
Qaysi alkandan boshlab izomerlar mavjud? | Butan | Metan | Etan | Propan
$\text{C}_5\text{H}_{12}$ izomerlari soni? | 3 | 2 | 4 | 5
$\text{C}_6\text{H}_{14}$ izomerlari soni? | 5 | 3 | 6 | 9
Propenning sinflararo izomeri? | Siklopropan | Propan | Propin | Buten
Propanol-1 va propanol-2 qaysi izomeriya? | Holat | Skelet | Sinflararo | Geometrik
Molekula ko‘zgudagi aksi bilan ustma-ust tushmasa, bu… | optik izomeriya | holat izomeriyasi | skelet izomeriyasi | gomologiya
Sis-trans izomeriya uchun nima zarur? | Qo‘sh bog‘ | Faqat oddiy bog‘lar | Uch bog‘ | Gidroksil guruh
Sis-izomerda o‘rinbosarlar… | qo‘sh bog‘ning bir tomonida | qo‘sh bog‘ning turli tomonida | bitta uglerodda | zanjir uchida
$\text{C}_3\text{H}_7\text{Cl}$ izomerlari soni? | 2 | 1 | 3 | 4
Izomerlarda nima bir xil? | Molekulyar formula | Tuzilish | Qaynash harorati | Kimyoviy xossalar
Pentanning izomeri? | 2-metilbutan | 2-metilpropan | Geksan | Penten
$\text{C}_2\text{H}_6\text{O}$ formulaga nechta modda mos keladi? | 2 | 1 | 3 | 4
Tuzilish izomeriyasiga kirmaydi? | Geometrik | Skelet | Holat | Sinflararo
Buten-2 ning nechta geometrik izomeri bor? | 2 | 1 | 3 | 0
Buten-1 da sis-trans izomeriya bormi? | Yo‘q | Ha | Faqat past haroratda | Faqat eritmada
"""),
}

L["5"] = {
    "slides": [
        S("title", "Organik birikmalarning sinflanishi", ["Kimyo · 10-sinf", "Millionlab moddani qanday tartibga solish mumkin?"]),
        S("content", "Uglerod skeletiga ko‘ra", ["Atsiklik (ochiq zanjirli): to‘yingan va to‘yinmagan", "Siklik (yopiq zanjirli): karbosiklik va geterosiklik", "Karbosiklik: alisiklik (siklogeksan) va aromatik (benzol)"], visual=chart(["Atsiklik", "Alisiklik", "Aromatik", "Geterosiklik"], [1, 2, 3, 4], "", "Skeletga ko‘ra to‘rt asosiy guruh")),
        S("content", "Uglevodorodlar", ["Alkanlar $\\text{C}_n\\text{H}_{2n+2}$: faqat oddiy bog‘lar", "Alkenlar $\\text{C}_n\\text{H}_{2n}$: bitta qo‘sh bog‘", "Alkinlar $\\text{C}_n\\text{H}_{2n-2}$: bitta uch bog‘; arenlar $\\text{C}_n\\text{H}_{2n-6}$"], visual=plot([("2*x+2", "alkanlar"), ("2*x", "alkenlar"), ("2*x-2", "alkinlar")], [2, 10], "Vodorod atomlari soni uglerod soniga bog‘liq", "n (C)", "H soni")),
        S("content", "Funksional guruh", ["Moddaning sinfini va xossalarini belgilovchi atomlar guruhi", "$-\\text{OH}$: spirtlar; $-\\text{CHO}$: aldegidlar", "$-\\text{COOH}$: karbon kislotalar; $-\\text{NH}_2$: aminlar"]),
        S("content", "Kislorodli birikmalar", ["Spirtlar $\\text{R}{-}\\text{OH}$: etanol", "Aldegidlar $\\text{R}{-}\\text{CHO}$ va ketonlar $\\text{R}{-}\\text{CO}{-}\\text{R}$", "Karbon kislotalar $\\text{R}{-}\\text{COOH}$, efirlar: oddiy $\\text{R}{-}\\text{O}{-}\\text{R}$, murakkab $\\text{R}{-}\\text{COO}{-}\\text{R}$"], visual=chart(["Etan", "Etanol", "Sirka kislota"], [-89, 78, 118], "°C", "Funksional guruh qaynash haroratini keskin o‘zgartiradi")),
        S("content", "Azotli birikmalar va boshqalar", ["Aminlar $\\text{R}{-}\\text{NH}_2$, nitrobirikmalar $\\text{R}{-}\\text{NO}_2$", "Aminokislotalar: $-\\text{NH}_2$ va $-\\text{COOH}$ birga", "Galogenli hosilalar $\\text{R}{-}\\text{Cl}$; uglevodlar, oqsillar, yog‘lar"]),
        S("example", "Sinfini aniqlang", ["$\\text{C}_3\\text{H}_8$ — alkan; $\\text{C}_3\\text{H}_6$ — alken (yoki sikloalkan)", "$\\text{CH}_3\\text{OH}$ — spirt; $\\text{HCOOH}$ — karbon kislota", "$\\text{CH}_3\\text{NH}_2$ — amin; $\\text{C}_6\\text{H}_6$ — aren"]),
        S("summary", "Xulosa", ["Ikki belgi: uglerod skeleti va funksional guruh", "Uglevodorodlar: alkan, alken, alkin, aren", "Funksional guruh sinfni belgilaydi"]),
    ],
    "worksheet": [
        B("find", "Sinfini aniqlang", [T("$\\text{C}_5\\text{H}_{12}$", "Alkan"), T("$\\text{C}_2\\text{H}_5\\text{OH}$", "Spirt"), T("$\\text{CH}_3\\text{COOH}$", "Karbon kislota"), T("$\\text{C}_2\\text{H}_2$", "Alkin")]),
        B("match", "Funksional guruh va sinf", [T("$-\\text{OH}$", "Spirtlar"), T("$-\\text{CHO}$", "Aldegidlar"), T("$-\\text{COOH}$", "Karbon kislotalar"), T("$-\\text{NH}_2$", "Aminlar")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Alkenlarning umumiy formulasi $\\text{C}_n\\text{H}_{2n}$.", True), TF("Benzol — atsiklik birikma.", False), TF("Funksional guruh moddaning xossalarini belgilaydi.", True), TF("Alkinlarda qo‘sh bog‘ bor.", False)]),
        B("calc", "Formulani toping", [T("6 ta uglerodli alken", "$\\text{C}_6\\text{H}_{12}$"), T("4 ta uglerodli alkin", "$\\text{C}_4\\text{H}_6$"), T("Molyar massasi 28 bo‘lgan alken", "$\\text{C}_2\\text{H}_4$")]),
        B("life", "Hayotiy savollar", [T("Sirkada qaysi sinf moddasi bor?", "Karbon kislota (sirka kislota)"), T("Tibbiy spirt qaysi sinfga kiradi?", "Spirtlar (etanol)"), T("Tabiiy gaz qaysi sinf moddasi?", "Alkan (metan)")]),
    ],
    "cards": [C("$\\text{C}_n\\text{H}_{2n+2}$", "Alkanlar"), C("$\\text{C}_n\\text{H}_{2n}$", "Alkenlar"), C("$\\text{C}_n\\text{H}_{2n-2}$", "Alkinlar"), C("$-\\text{OH}$", "Spirtlar"), C("$-\\text{COOH}$", "Karbon kislotalar"), C("$-\\text{CHO}$", "Aldegidlar"), C("$-\\text{NH}_2$", "Aminlar"), C("Benzol sinfi", "Arenlar")],
    "terms": ["alkan", "alken", "alkin", "aren", "spirt", "aldegid", "kislota", "amin", "efir", "guruh"],
    "questions": QS(r"""
Alkenlarning umumiy formulasi? | $\text{C}_n\text{H}_{2n}$ | $\text{C}_n\text{H}_{2n+2}$ | $\text{C}_n\text{H}_{2n-2}$ | $\text{C}_n\text{H}_{2n-6}$
Alkinlarning umumiy formulasi? | $\text{C}_n\text{H}_{2n-2}$ | $\text{C}_n\text{H}_{2n}$ | $\text{C}_n\text{H}_{2n+2}$ | $\text{C}_n\text{H}_{2n-6}$
Arenlarning (benzol gomologlari) umumiy formulasi? | $\text{C}_n\text{H}_{2n-6}$ | $\text{C}_n\text{H}_{2n-2}$ | $\text{C}_n\text{H}_{2n}$ | $\text{C}_n\text{H}_{n}$
Spirtlarning funksional guruhi? | $-\text{OH}$ | $-\text{COOH}$ | $-\text{CHO}$ | $-\text{NH}_2$
Karbon kislotalarning funksional guruhi? | $-\text{COOH}$ | $-\text{OH}$ | $-\text{CHO}$ | $-\text{NO}_2$
Aldegidlarning funksional guruhi? | $-\text{CHO}$ | $-\text{COOH}$ | $-\text{OH}$ | $-\text{NH}_2$
Aminlarning funksional guruhi? | $-\text{NH}_2$ | $-\text{NO}_2$ | $-\text{OH}$ | $-\text{CHO}$
$\text{C}_2\text{H}_4$ qaysi sinfga kiradi? | Alkenlar | Alkanlar | Alkinlar | Arenlar
$\text{C}_3\text{H}_4$ qaysi sinfga kirishi mumkin? | Alkinlar | Alkanlar | Arenlar | Spirtlar
$\text{C}_6\text{H}_6$ (benzol) qaysi sinf? | Arenlar | Alkenlar | Alkinlar | Sikloalkanlar
$\text{CH}_3\text{COOH}$ qaysi sinf? | Karbon kislotalar | Spirtlar | Aldegidlar | Efirlar
$\text{CH}_3{-}\text{O}{-}\text{CH}_3$ qaysi sinf? | Oddiy efirlar | Spirtlar | Ketonlar | Aldegidlar
Funksional guruh nima? | Moddaning sinfi va xossalarini belgilovchi atomlar guruhi | Uglerod zanjiri | Vodorod atomlari yig‘indisi | Izomerlar to‘plami
Faqat oddiy bog‘li ochiq zanjirli uglevodorodlar? | Alkanlar | Alkenlar | Alkinlar | Arenlar
Halqasida ugleroddan boshqa atom ham bor birikmalar? | Geterosiklik | Karbosiklik | Atsiklik | Alisiklik
Aminokislotalarda qaysi guruhlar bor? | $-\text{NH}_2$ va $-\text{COOH}$ | $-\text{OH}$ va $-\text{CHO}$ | faqat $-\text{NH}_2$ | $-\text{NO}_2$ va $-\text{OH}$
5 ta uglerodli alken formulasi? | $\text{C}_5\text{H}_{10}$ | $\text{C}_5\text{H}_{12}$ | $\text{C}_5\text{H}_8$ | $\text{C}_5\text{H}_6$
Sikloalkanlarning umumiy formulasi? | $\text{C}_n\text{H}_{2n}$ | $\text{C}_n\text{H}_{2n+2}$ | $\text{C}_n\text{H}_{2n-2}$ | $\text{C}_n\text{H}_{2n-6}$
Molyar massasi 26 g/mol bo‘lgan uglevodorod? | $\text{C}_2\text{H}_2$ | $\text{C}_2\text{H}_4$ | $\text{C}_2\text{H}_6$ | $\text{CH}_4$
Ketonlarning funksional guruhi? | Karbonil $>\text{C}{=}\text{O}$ | Gidroksil | Karboksil | Aminoguruh
"""),
}

if __name__ == "__main__":
    doc = {"subject": "kimyo", "grade": 10, "language": "uz", "lessons": L}
    FILE.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print({k: len(v["questions"]) for k, v in L.items()})
