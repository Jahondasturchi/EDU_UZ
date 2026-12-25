"""Hand-written materials for Biologiya 10 (uz), lessons 1, 3, 5, 6, 7."""
import json
from pathlib import Path

from fizika10_a import B, C, S, T, TF, chart, plot, scene
from fizika10_b import QS

FILE = Path(__file__).resolve().parent.parent / "backend/materials/demo/biologiya-10-uz.json"
L = {}

L["1"] = {
    "slides": [
        S("title", "Biologiya fan sifatida", ["Biologiya · 10-sinf", "Bakteriyadan ko‘k kitgacha — hayotni nima birlashtiradi?"]),
        S("content", "Biologiya nimani o‘rganadi?", ["Bios — hayot, logos — ta’limot: hayot haqidagi fan", "Tirik organizmlarning tuzilishi, hayot faoliyati, ko‘payishi, rivojlanishi va muhit bilan aloqasi", "Atamani 1802-yilda J. B. Lamark va G. Treviranus kiritgan"]),
        S("content", "Biologiya fanlari tizimi", ["O‘rganish obyektiga ko‘ra: botanika, zoologiya, mikrobiologiya, mikologiya", "Tuzilish va funksiyaga ko‘ra: anatomiya, fiziologiya, sitologiya, gistologiya", "Umumiy qonuniyatlar: genetika, ekologiya, evolyutsion ta’limot, molekulyar biologiya"], visual=chart(["Hayvonlar", "O‘simliklar", "Zamburug‘lar", "Bir hujayralilar", "Bakteriyalar"], [1500, 350, 150, 80, 10], "ming tur", "Fanga ma’lum turlar soni (taxminan)")),
        S("content", "Tiriklikning xossalari", ["Hujayraviy tuzilish, moddalar va energiya almashinuvi", "O‘sish, rivojlanish, ko‘payish, irsiyat va o‘zgaruvchanlik", "Ta’sirlanish, o‘z-o‘zini boshqarish (gomeostaz), moslanish"], visual=scene("molecules", "Tirik tizimda moddalar to‘xtovsiz almashinadi")),
        S("content", "Hayotning tuzilish darajalari", ["Molekula → hujayra → to‘qima → organ → organizm", "Populyatsiya-tur → biogeotsenoz (ekotizim) → biosfera", "Har bir daraja o‘z qonuniyatlariga ega"], visual=chart(["Molekula", "Hujayra", "Organizm", "Populyatsiya", "Ekotizim", "Biosfera"], [1, 2, 3, 4, 5, 6], "", "Tuzilish darajalari oddiydan murakkabga")),
        S("content", "Tadqiqot usullari", ["Kuzatish va tavsiflash, taqqoslash", "Tajriba (eksperiment), modellashtirish", "Tarixiy usul; mikroskopiya, sentrifugalash, DNK tahlili"], visual=plot([("2^x", "bakteriyalar soni")], [0, 8], "Tajriba natijasi: bakteriyalar har bo‘linishda ikki barobar ko‘payadi", "bo‘linishlar", "hujayralar")),
        S("content", "Biologiyaning ahamiyati", ["Tibbiyot: vaksinalar, antibiotiklar, gen terapiyasi", "Qishloq xo‘jaligi: seleksiya, biotexnologiya", "Tabiatni muhofaza qilish, bionika"]),
        S("summary", "Xulosa", ["Biologiya — hayot haqidagi fanlar tizimi", "Tiriklik xossalari: almashinuv, ko‘payish, irsiyat, ta’sirlanish", "Darajalar: molekuladan biosferagacha"]),
    ],
    "worksheet": [
        B("match", "Fan va o‘rganish obyekti", [T("Sitologiya", "Hujayra"), T("Genetika", "Irsiyat va o‘zgaruvchanlik"), T("Ekologiya", "Organizm va muhit aloqasi"), T("Mikologiya", "Zamburug‘lar")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Barcha tirik organizmlar hujayradan tuzilgan (viruslar bundan mustasno).", True), TF("Biosfera — hayotning eng quyi darajasi.", False), TF("Gomeostaz — ichki muhit doimiyligini saqlash.", True), TF("Botanika hayvonlarni o‘rganadi.", False)]),
        B("find", "Tartibga keltiring", [T("Organ, hujayra, organizm, to‘qima, molekula — oddiydan murakkabga", "Molekula, hujayra, to‘qima, organ, organizm"), T("Biosfera, populyatsiya, ekotizim — kichikdan kattaga", "Populyatsiya, ekotizim, biosfera")]),
        B("life", "Hayotiy savollar", [T("Kristall o‘sadi, lekin tirik emas. Nega?", "Moddalar almashinuvi, ko‘payish, irsiyat yo‘q"), T("Biologiya yutuqlaridan kundalik hayotda foydalanilgan uchta misol keltiring.", "Vaksina, antibiotik, yangi navlar…"), T("Nega virusni «tirik va notirik chegarasida» deyishadi?", "Hujayrasiz, faqat xo‘jayin hujayrada ko‘payadi")]),
        B("create", "Mustaqil ijod", [T("O‘zingiz tanlagan organizm misolida hayotning barcha tuzilish darajalarini sxemada ko‘rsating.", "")]),
    ],
    "cards": [C("Hayot haqidagi fan", "Biologiya"), C("Hujayrani o‘rganadi", "Sitologiya"), C("Irsiyatni o‘rganadi", "Genetika"), C("Ichki muhit doimiyligi", "Gomeostaz"), C("O‘simliklar haqidagi fan", "Botanika"), C("Eng yuqori daraja", "Biosfera"), C("To‘qimalarni o‘rganadi", "Gistologiya"), C("Tajriba", "Eksperiment")],
    "terms": ["biologiya", "hujayra", "genetika", "ekologiya", "organizm", "biosfera", "gomeostaz", "botanika", "zoologiya", "irsiyat"],
    "questions": QS(r"""
Biologiya nimani o‘rganadi? | Hayot va tirik organizmlarni | Jismlar harakatini | Moddalar tarkibini | Yer qobig‘ini
«Biologiya» atamasini kim kiritgan? | Lamark va Treviranus | Darvin | Mendel | Linney
Hujayrani o‘rganuvchi fan? | Sitologiya | Gistologiya | Anatomiya | Ekologiya
To‘qimalarni o‘rganuvchi fan? | Gistologiya | Sitologiya | Genetika | Mikologiya
Irsiyat va o‘zgaruvchanlikni o‘rganuvchi fan? | Genetika | Ekologiya | Fiziologiya | Botanika
Zamburug‘larni o‘rganuvchi fan? | Mikologiya | Mikrobiologiya | Botanika | Zoologiya
Organizm va muhit munosabatini o‘rganuvchi fan? | Ekologiya | Genetika | Anatomiya | Sitologiya
Ichki muhit doimiyligini saqlash? | Gomeostaz | Metabolizm | Regeneratsiya | Adaptatsiya
Hayotning eng yuqori tuzilish darajasi? | Biosfera | Organizm | Ekotizim | Populyatsiya
Hayotning eng quyi tuzilish darajasi? | Molekula | Hujayra | To‘qima | Organ
Tiriklikning xossasi emas? | Kristallanish | Ko‘payish | Ta’sirlanish | Moddalar almashinuvi
To‘g‘ri ketma-ketlik? | Hujayra → to‘qima → organ → organizm | To‘qima → hujayra → organ → organizm | Organ → to‘qima → hujayra → organizm | Hujayra → organ → to‘qima → organizm
Organizmlar funksiyalarini o‘rganuvchi fan? | Fiziologiya | Anatomiya | Sistematika | Paleontologiya
Biologiyaning asosiy tadqiqot usuli bo‘lgan tajriba? | Eksperiment | Kuzatish | Tavsiflash | Taqqoslash
Bir turga mansub, bir hududda yashovchi organizmlar guruhi? | Populyatsiya | Ekotizim | Biosfera | To‘qima
Qazilma organizmlarni o‘rganuvchi fan? | Paleontologiya | Embriologiya | Etologiya | Ornitologiya
Hayvonlar xulq-atvorini o‘rganuvchi fan? | Etologiya | Entomologiya | Ixtiologiya | Sitologiya
Tirik tabiatdagi tuzilmalardan texnikada foydalanishni o‘rganuvchi soha? | Bionika | Biokimyo | Biofizika | Biometriya
Organizmning avlodlarga belgilarini o‘tkazish xossasi? | Irsiyat | O‘zgaruvchanlik | Ta’sirlanish | O‘sish
Fanga ma’lum turlar ichida eng ko‘pi? | Hayvonlar (hasharotlar) | O‘simliklar | Zamburug‘lar | Bakteriyalar
"""),
}

L["3"] = {
    "slides": [
        S("title", "Tirik organizmlarning kimyoviy tarkibi", ["Biologiya · 10-sinf", "Tanamizning 98 foizi atigi to‘rtta elementdan iborat"]),
        S("content", "Kimyoviy elementlar", ["Makroelementlar (98 %): O, C, H, N — organogenlar", "Boshqa makroelementlar: Ca, P, K, S, Na, Cl, Mg, Fe", "Mikroelementlar (0,01 % dan kam): Zn, Cu, I, F, Mn, Co"], visual=chart(["O", "C", "H", "N", "Boshqalar"], [65, 18, 10, 3, 4], "%", "Inson tanasining element tarkibi (massa bo‘yicha)")),
        S("content", "Elementlarning ahamiyati", ["Fe — gemoglobin tarkibida, kislorod tashiydi", "Ca — suyak va tish; I — qalqonsimon bez gormonlari", "Mg — xlorofill tarkibida; K, Na — nerv impulsi"]),
        S("content", "Anorganik moddalar: suv", ["Hujayra massasining 70–80 % i", "Universal erituvchi, reaksiyalar muhiti va ishtirokchisi", "Issiqlik sig‘imi katta: haroratni barqaror saqlaydi"], visual=chart(["Meduza", "Miya", "Mushak", "Suyak", "Tish emali"], [95, 85, 75, 22, 10], "%", "Turli to‘qimalardagi suv miqdori")),
        S("content", "Mineral tuzlar", ["Ionlar holida: $\\text{K}^+$, $\\text{Na}^+$, $\\text{Ca}^{2+}$, $\\text{Cl}^-$, $\\text{HCO}_3^-$", "Bufer tizimlar pH ni doimiy saqlaydi (qonda 7,4)", "Erimaydigan tuzlar: suyakdagi kalsiy fosfat, chig‘anoqdagi $\\text{CaCO}_3$"], visual=plot([("7.4+0.3*sin(x)*exp(-0.3*x)", "qon pH")], [0, 12], "Bufer tizimi pH tebranishlarini so‘ndiradi", "vaqt", "pH", [7, 7.8])),
        S("content", "Organik moddalar", ["Oqsillar (10–20 %): qurilish, fermentlar", "Uglevodlar (0,2–2 %) va lipidlar (1–5 %): energiya", "Nuklein kislotalar (1–2 %): irsiy axborot; ATF"], visual=chart(["Suv", "Oqsillar", "Lipidlar", "Uglevodlar", "Nuklein k.", "Tuzlar"], [75, 15, 3, 2, 2, 1], "%", "Hujayraning o‘rtacha kimyoviy tarkibi")),
        S("content", "Monomer va polimer", ["Biopolimerlar monomerlardan tuzilgan", "Oqsil — aminokislotalar, polisaxarid — monosaxaridlar", "Nuklein kislota — nukleotidlar"], visual=scene("molecules", "Kichik molekulalar birikib, yirik polimer hosil qiladi")),
        S("summary", "Xulosa", ["O, C, H, N — asosiy elementlar", "Suv — hujayraning asosiy moddasi", "Organik moddalar: oqsil, uglevod, lipid, nuklein kislota"]),
    ],
    "worksheet": [
        B("match", "Element va vazifasi", [T("Fe", "Gemoglobin"), T("Ca", "Suyak va tishlar"), T("I", "Qalqonsimon bez gormoni"), T("Mg", "Xlorofill")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Hujayrada eng ko‘p modda — suv.", True), TF("Yod makroelement hisoblanadi.", False), TF("Oqsillarning monomeri — aminokislotalar.", True), TF("Suv faqat erituvchi, reaksiyalarda qatnashmaydi.", False)]),
        B("calc", "Hisoblang", [T("60 kg odam tanasida taxminan qancha kislorod bor (65 %)?", "39 kg"), T("Hujayra massasining 75 % i suv. 200 g to‘qimada qancha suv?", "150 g"), T("70 kg odamda uglerod (18 %)?", "12,6 kg")]),
        B("life", "Hayotiy savollar", [T("Yod yetishmasa qanday kasallik rivojlanadi?", "Buqoq (qalqonsimon bez kattalashishi)"), T("Temir yetishmasligi nimaga olib keladi?", "Kamqonlik (anemiya)"), T("Nega terlash tanani sovitadi?", "Suv bug‘langanda ko‘p issiqlik oladi")]),
        B("find", "Guruhlarga ajrating", [T("O, Zn, C, I, N, Cu, H — makro va mikroelementlar", "Makro: O, C, N, H; mikro: Zn, I, Cu"), T("Suv, oqsil, tuz, yog‘, glyukoza — organik va anorganik", "Anorganik: suv, tuz; organik: oqsil, yog‘, glyukoza")]),
    ],
    "cards": [C("Organogen elementlar", "O, C, H, N"), C("Hujayraning asosiy moddasi", "Suv"), C("Gemoglobin tarkibidagi metall", "Temir"), C("Xlorofill tarkibidagi metall", "Magniy"), C("Oqsil monomeri", "Aminokislota"), C("Nuklein kislota monomeri", "Nukleotid"), C("Qon pH", "≈ 7,4"), C("Yod yetishmasligi", "Buqoq")],
    "terms": ["element", "suv", "oqsil", "lipid", "uglevod", "monomer", "polimer", "temir", "kalsiy", "bufer"],
    "questions": QS(r"""
Tirik organizmlarda eng ko‘p uchraydigan to‘rt element? | O, C, H, N | Fe, Ca, K, Na | C, S, P, Cl | H, He, Li, Be
Hujayrada eng ko‘p bo‘lgan modda? | Suv | Oqsil | Yog‘ | Uglevod
Gemoglobin tarkibiga kiruvchi element? | Temir | Magniy | Kalsiy | Yod
Xlorofill tarkibiga kiruvchi element? | Magniy | Temir | Mis | Rux
Qalqonsimon bez gormonlari tarkibidagi element? | Yod | Ftor | Kalsiy | Natriy
Suyak to‘qimasida ko‘p bo‘lgan element? | Kalsiy | Kaliy | Temir | Oltingugurt
Mikroelementga misol? | Rux | Kislorod | Uglerod | Azot
Oqsillarning monomeri? | Aminokislota | Glyukoza | Nukleotid | Yog‘ kislota
Nuklein kislotalarning monomeri? | Nukleotid | Aminokislota | Monosaxarid | Glitserin
Hujayra massasining taxminan necha foizi suv? | 70–80 % | 10–20 % | 40–50 % | 95–99 %
Qon pH ko‘rsatkichi? | ≈ 7,4 | ≈ 2 | ≈ 9 | ≈ 5,5
pH doimiyligini ta’minlovchi tizimlar? | Bufer tizimlar | Fermentlar | Gormonlar | Vitaminlar
Hujayradagi organik moddalardan eng ko‘pi? | Oqsillar | Uglevodlar | Lipidlar | Nuklein kislotalar
Temir yetishmasligi nimaga olib keladi? | Kamqonlik | Buqoq | Raxit | Singa
Suvning qaysi xossasi tana haroratini barqaror saqlaydi? | Katta issiqlik sig‘imi | Rangsizligi | Kichik zichligi | Hidsizligi
Nerv impulsi o‘tkazilishida qaysi ionlar muhim? | $\text{K}^+$ va $\text{Na}^+$ | $\text{Fe}^{2+}$ | $\text{I}^-$ | $\text{Zn}^{2+}$
Irsiy axborotni saqlovchi modda? | Nuklein kislota | Oqsil | Lipid | Uglevod
Molluska chig‘anog‘ining asosiy moddasi? | $\text{CaCO}_3$ | $\text{NaCl}$ | $\text{SiO}_2$ | $\text{Ca}_3(\text{PO}_4)_2$
Qaysi organizm tanasida suv eng ko‘p? | Meduza | Odam | Hasharot | Daraxt urug‘i
Biopolimer emas? | Glyukoza | Oqsil | Kraxmal | DNK
"""),
}

L["5"] = {
    "slides": [
        S("title", "Uglevodlar", ["Biologiya · 10-sinf", "Non, shakar, paxta, qog‘oz — barchasi uglevod"]),
        S("content", "Umumiy tavsif", ["Umumiy formulasi $\\text{C}_n(\\text{H}_2\\text{O})_m$", "O‘simlik hujayrasi quruq massasining 70–90 % i, hayvon hujayrasida 1–5 %", "Fotosintez jarayonida hosil bo‘ladi"], visual=chart(["O‘simlik hujayrasi", "Hayvon hujayrasi"], [80, 3], "%", "Quruq massadagi uglevodlar ulushi")),
        S("content", "Monosaxaridlar", ["Oddiy shakarlar, gidrolizlanmaydi, shirin, suvda eriydi", "Geksozalar $\\text{C}_6\\text{H}_{12}\\text{O}_6$: glyukoza, fruktoza, galaktoza", "Pentozalar: riboza (RNK), dezoksiriboza (DNK)"], visual=scene("molecules", "Glyukoza — hujayraning asosiy «yoqilg‘isi»")),
        S("content", "Disaxaridlar", ["Ikki monosaxarid qoldig‘idan iborat, $\\text{C}_{12}\\text{H}_{22}\\text{O}_{11}$", "Saxaroza = glyukoza + fruktoza (lavlagi, shakarqamish)", "Laktoza = glyukoza + galaktoza (sut); maltoza = glyukoza + glyukoza"]),
        S("content", "Polisaxaridlar", ["Ko‘p monosaxarid qoldiqlaridan tuzilgan polimerlar, shirin emas", "Kraxmal — o‘simlikda zaxira, glikogen — hayvon va zamburug‘da zaxira", "Sellyuloza — o‘simlik hujayra devori, xitin — hasharotlar qoplami"], visual=chart(["Kartoshka", "Bug‘doy", "Guruch", "Makkajo‘xori"], [18, 65, 78, 70], "%", "Mahsulotlardagi kraxmal miqdori")),
        S("formula", "Vazifalari", ["Energetik: 1 g uglevod parchalanganda 17,6 kJ energiya", "Qurilish: sellyuloza, xitin; zaxira: kraxmal, glikogen", "Himoya va retseptor vazifalari"], "\\text{C}_6\\text{H}_{12}\\text{O}_6 + 6\\text{O}_2 \\rightarrow 6\\text{CO}_2 + 6\\text{H}_2\\text{O} + \\text{energiya}", chart(["Uglevod", "Oqsil", "Yog‘"], [17.6, 17.6, 38.9], "kJ/g", "1 g modda parchalanganda ajraladigan energiya")),
        S("content", "Qondagi glyukoza", ["Me’yor: 3,3–5,5 mmol/l (0,1 % atrofida)", "Insulin qand miqdorini pasaytiradi, glyukagon oshiradi", "Insulin yetishmasa — qandli diabet"], visual=plot([("4.5+3*exp(-((x-1)^2))", "ovqatdan keyin"), ("5.5", "me’yorning yuqori chegarasi")], [0, 5], "Ovqatdan so‘ng qonda glyukoza ko‘tarilib, yana me’yorga qaytadi", "soat", "mmol/l", [3, 8])),
        S("summary", "Xulosa", ["Mono-, di- va polisaxaridlar", "Asosiy vazifa — energiya: 17,6 kJ/g", "Kraxmal va glikogen — zaxira, sellyuloza — qurilish"]),
    ],
    "worksheet": [
        B("find", "Guruhlarga ajrating", [T("Glyukoza, kraxmal, saxaroza, fruktoza, sellyuloza, laktoza, glikogen, riboza", "Mono: glyukoza, fruktoza, riboza; di: saxaroza, laktoza; poli: kraxmal, sellyuloza, glikogen")]),
        B("match", "Uglevod va uchrash joyi", [T("Laktoza", "Sut"), T("Glikogen", "Jigar va mushak"), T("Sellyuloza", "O‘simlik hujayra devori"), T("Xitin", "Hasharotlar qoplami")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Kraxmal — hayvonlarning zaxira uglevodi.", False), TF("Riboza RNK tarkibiga kiradi.", True), TF("Polisaxaridlar shirin ta’mga ega.", False), TF("Saxaroza glyukoza va fruktozadan tashkil topgan.", True)]),
        B("calc", "Hisoblang", [T("50 g glyukoza to‘la parchalansa, qancha energiya ajraladi?", "880 kJ"), T("Glyukozaning molyar massasi?", "180 g/mol"), T("Kuniga 400 g uglevod iste’mol qilinsa, undan qancha energiya olinadi?", "7040 kJ")], "1 g uglevod — 17,6 kJ"),
        B("life", "Hayotiy savollar", [T("Nonni uzoq chaynasa, nega shirin ta’m paydo bo‘ladi?", "So‘lak fermenti kraxmalni shakarga parchalaydi"), T("Sportchilar musobaqa oldidan nega uglevodli ovqat yeydi?", "Glikogen zaxirasini to‘ldirish, tez energiya uchun"), T("Odam nega sellyulozani hazm qila olmaydi?", "Sellyulozani parchalovchi ferment yo‘q")]),
    ],
    "cards": [C("Uzum shakari", "Glyukoza"), C("Meva shakari", "Fruktoza"), C("Sut shakari", "Laktoza"), C("O‘simlik zaxira uglevodi", "Kraxmal"), C("Hayvon zaxira uglevodi", "Glikogen"), C("Hujayra devori moddasi", "Sellyuloza"), C("1 g uglevod energiyasi", "17,6 kJ"), C("Qandni pasaytiruvchi gormon", "Insulin")],
    "terms": ["uglevod", "glyukoza", "fruktoza", "kraxmal", "glikogen", "saxaroza", "laktoza", "xitin", "riboza", "insulin"],
    "questions": QS(r"""
Monosaxaridga misol? | Glyukoza | Saxaroza | Kraxmal | Sellyuloza
Disaxaridga misol? | Saxaroza | Fruktoza | Glikogen | Riboza
Polisaxaridga misol? | Kraxmal | Glyukoza | Laktoza | Maltoza
O‘simliklarning zaxira uglevodi? | Kraxmal | Glikogen | Xitin | Laktoza
Hayvonlarning zaxira uglevodi? | Glikogen | Kraxmal | Sellyuloza | Saxaroza
O‘simlik hujayra devorining asosiy moddasi? | Sellyuloza | Xitin | Glikogen | Kraxmal
Hasharotlar tashqi qoplami moddasi? | Xitin | Sellyuloza | Keratin | Kraxmal
1 g uglevod parchalanganda qancha energiya ajraladi? | 17,6 kJ | 38,9 kJ | 4,2 kJ | 100 kJ
Glyukozaning formulasi? | $\text{C}_6\text{H}_{12}\text{O}_6$ | $\text{C}_{12}\text{H}_{22}\text{O}_{11}$ | $\text{C}_5\text{H}_{10}\text{O}_5$ | $\text{C}_2\text{H}_5\text{OH}$
RNK tarkibidagi uglevod? | Riboza | Dezoksiriboza | Glyukoza | Fruktoza
DNK tarkibidagi uglevod? | Dezoksiriboza | Riboza | Galaktoza | Maltoza
Saxaroza qaysi monosaxaridlardan iborat? | Glyukoza va fruktoza | Glyukoza va galaktoza | Ikki glyukoza | Fruktoza va galaktoza
Sut shakari? | Laktoza | Maltoza | Saxaroza | Fruktoza
Qondagi glyukozani pasaytiruvchi gormon? | Insulin | Glyukagon | Adrenalin | Tiroksin
Uglevodlar qaysi jarayonda hosil bo‘ladi? | Fotosintez | Nafas olish | Bijg‘ish | Transkripsiya
Glikogen asosan qayerda to‘planadi? | Jigar va mushaklarda | Suyaklarda | Terida | Qonda
Kraxmalning monomeri? | Glyukoza | Fruktoza | Aminokislota | Riboza
Uglevodlarning asosiy vazifasi? | Energetik | Katalitik | Irsiy axborot saqlash | Transport
Insulin yetishmasa qaysi kasallik rivojlanadi? | Qandli diabet | Buqoq | Raxit | Kamqonlik
Qaysi uglevod suvda erimaydi? | Sellyuloza | Glyukoza | Fruktoza | Saxaroza
"""),
}

L["6"] = {
    "slides": [
        S("title", "Lipidlar", ["Biologiya · 10-sinf", "Tuya o‘rkachida suv emas, yog‘ saqlaydi. Nega?"]),
        S("content", "Umumiy tavsif", ["Suvda erimaydigan (gidrofob), organik erituvchilarda eriydigan moddalar", "Yog‘lar — glitserin va uch yog‘ kislotasi qoldig‘idan iborat (triglitseridlar)", "Hujayrada 1–5 %, yog‘ to‘qimasida 90 % gacha"], visual=scene("molecules", "Yog‘ molekulalari suvdan qochadi va tomchi hosil qiladi")),
        S("content", "Lipidlar turlari", ["Yog‘lar: qattiq (hayvon, to‘yingan kislotalar) va suyuq (o‘simlik moylari, to‘yinmagan)", "Fosfolipidlar — hujayra membranasi asosi", "Steroidlar: xolesterin, jinsiy gormonlar, D vitamini; mumlar"], visual=chart(["Kungaboqar", "Yong‘oq", "Pista", "Soya", "Bug‘doy"], [50, 65, 55, 20, 2], "%", "Urug‘lardagi yog‘ miqdori")),
        S("formula", "Energetik vazifa", ["1 g yog‘ parchalanganda 38,9 kJ energiya — uglevoddan 2 barobar ko‘p", "1 g yog‘ oksidlanganda taxminan 1,1 g suv hosil bo‘ladi", "Shuning uchun tuya va qishda uxlovchi hayvonlar yog‘ to‘playdi"], "1\\ \\text{g yog‘} \\rightarrow 38{,}9\\ \\text{kJ} + 1{,}1\\ \\text{g suv}", chart(["Uglevod", "Oqsil", "Yog‘"], [17.6, 17.6, 38.9], "kJ/g", "Yog‘ — eng «quvvatli» zaxira")),
        S("content", "Qurilish vazifasi: membrana", ["Fosfolipid molekulasining gidrofil «boshi» va gidrofob «dumlari» bor", "Suvda ikki qavat (bilipid qatlam) hosil qiladi", "Barcha hujayra membranalarining asosi"]),
        S("content", "Boshqa vazifalari", ["Himoya va issiqlik izolyatsiyasi: teri osti yog‘i (kit, tyulen)", "Boshqaruv: steroid gormonlar", "Suv qochirish: qushlar pati, barg yuzasidagi mum; A, D, E, K vitaminlarini eritadi"], visual=plot([("20+17*exp(-0.5*x)", "yog‘ qatlamisiz"), ("20+17*exp(-0.1*x)", "yog‘ qatlami bilan")], [0, 10], "Yog‘ qatlami tananing sovishini sekinlashtiradi", "vaqt", "°C")),
        S("content", "Salomatlik", ["Ortiqcha to‘yingan yog‘ va xolesterin — tomir kasalliklari xavfi", "O‘simlik moylari va baliq yog‘idagi to‘yinmagan kislotalar foydali", "Kunlik me’yor: taxminan 70–100 g"]),
        S("summary", "Xulosa", ["Lipidlar gidrofob", "Energiya: 38,9 kJ/g", "Fosfolipidlar — membrana asosi; steroidlar — gormonlar"]),
    ],
    "worksheet": [
        B("match", "Lipid va vazifasi", [T("Fosfolipid", "Membrana asosi"), T("Teri osti yog‘i", "Issiqlik izolyatsiyasi"), T("Steroid", "Gormon"), T("Mum", "Suv qochirish")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Lipidlar suvda yaxshi eriydi.", False), TF("1 g yog‘ 1 g uglevoddan ko‘p energiya beradi.", True), TF("O‘simlik moylari to‘yinmagan yog‘ kislotalariga boy.", True), TF("Xolesterin uglevodlarga kiradi.", False)]),
        B("calc", "Hisoblang", [T("20 g yog‘ to‘la parchalansa, qancha energiya ajraladi?", "778 kJ"), T("Tuya o‘rkachidagi 40 kg yog‘ oksidlansa, qancha suv hosil bo‘ladi?", "≈ 44 kg"), T("389 kJ energiya olish uchun qancha yog‘ kerak?", "10 g")], "1 g yog‘ — 38,9 kJ va ≈ 1,1 g suv"),
        B("life", "Hayotiy savollar", [T("Nega o‘rdak suvda ho‘l bo‘lmaydi?", "Patlari yog‘ bezi moyi bilan qoplangan"), T("Ayiq qishki uyquda nima hisobiga yashaydi?", "To‘plangan yog‘ zaxirasi"), T("Nega A va D vitaminlarni yog‘li ovqat bilan qabul qilish tavsiya etiladi?", "Ular yog‘da eriydi")]),
        B("logic", "Mantiqiy savollar", [T("Nega shimol hayvonlarida yog‘ qatlami qalin?", "Issiqlikni saqlaydi va energiya zaxirasi"), T("Nega zaxira uchun uglevoddan ko‘ra yog‘ qulay?", "Massa birligiga ikki barobar ko‘p energiya")]),
    ],
    "cards": [C("1 g yog‘ energiyasi", "38,9 kJ"), C("Yog‘ tarkibi", "Glitserin + yog‘ kislotalari"), C("Membrana asosi", "Fosfolipidlar"), C("Suvdan qo‘rqadigan", "Gidrofob"), C("Suvni sevuvchi", "Gidrofil"), C("Steroidga misol", "Xolesterin"), C("Yog‘da eriydigan vitaminlar", "A, D, E, K"), C("Suyuq yog‘lar manbai", "O‘simliklar")],
    "terms": ["lipid", "glitserin", "fosfolipid", "xolesterin", "steroid", "membrana", "gidrofob", "energiya", "mum", "vitamin"],
    "questions": QS(r"""
Lipidlarning umumiy xossasi? | Suvda erimaydi | Suvda yaxshi eriydi | Shirin ta’mli | Polimer
Yog‘ molekulasi nimalardan tuzilgan? | Glitserin va yog‘ kislotalari | Aminokislotalar | Glyukoza qoldiqlari | Nukleotidlar
1 g yog‘ parchalanganda qancha energiya ajraladi? | 38,9 kJ | 17,6 kJ | 4,2 kJ | 50 kJ
Hujayra membranasining asosini nima tashkil qiladi? | Fosfolipidlar | Triglitseridlar | Mumlar | Kraxmal
Steroidlarga misol? | Xolesterin | Kraxmal | Glitserin | Insulin
Suvni yoqtirmaydigan moddalar? | Gidrofob | Gidrofil | Amfoter | Polyar
Yog‘da eriydigan vitaminlar? | A, D, E, K | B va C | faqat C | B guruhi
Teri osti yog‘ qatlamining asosiy vazifasi? | Issiqlik izolyatsiyasi va zaxira | Katalitik | Irsiy axborot | Kislorod tashish
Tuya o‘rkachidagi yog‘ nima manbai? | Energiya va suv | Faqat oqsil | Kislorod | Mineral tuzlar
Suyuq yog‘lar asosan qaysi kislotalardan iborat? | To‘yinmagan yog‘ kislotalari | To‘yingan yog‘ kislotalari | Aminokislotalar | Nuklein kislotalar
Qattiq yog‘lar ko‘proq qayerda uchraydi? | Hayvonlarda | O‘simlik urug‘larida | Bakteriyalarda | Suv o‘tlarida
Barg yuzasini qoplab, suv bug‘lanishini kamaytiruvchi lipid? | Mum | Fosfolipid | Xolesterin | Triglitserid
Fosfolipidning gidrofil qismi? | «Boshi» | «Dumlari» | Butun molekula | Hech qaysi qismi
Membranada fosfolipidlar necha qavat hosil qiladi? | Ikki | Bir | Uch | To‘rt
Jinsiy gormonlar qaysi lipidlarga kiradi? | Steroidlar | Mumlar | Fosfolipidlar | Triglitseridlar
1 g yog‘ oksidlanganda taxminan qancha suv hosil bo‘ladi? | 1,1 g | 0,1 g | 5 g | 10 g
Yog‘ uglevodga nisbatan necha marta ko‘p energiya beradi? | Taxminan 2 marta | 10 marta | Bir xil | 0,5 marta
Lipidlar qaysi erituvchida eriydi? | Benzin, efir | Suv | Tuz eritmasi | Kislota eritmasi
Ortiqcha xolesterin nimaga olib kelishi mumkin? | Tomir kasalliklariga | Buqoqqa | Raxitga | Kamqonlikka
Qushlar patini suvdan himoya qiluvchi modda? | Yog‘ bezi moyi | Keratin | Xitin | Sellyuloza
"""),
}

L["7"] = {
    "slides": [
        S("title", "Oqsillar", ["Biologiya · 10-sinf", "Soch, tirnoq, mushak, ferment, antitana — barchasi oqsil"]),
        S("content", "Oqsil nima?", ["Aminokislota qoldiqlaridan tuzilgan biopolimerlar", "Tarkibi: C, H, O, N, ko‘pincha S", "Hujayra quruq massasining 50–80 % i"], visual=chart(["Oqsillar", "Lipidlar", "Uglevodlar", "Nuklein k.", "Boshqa"], [60, 15, 10, 8, 7], "%", "Hayvon hujayrasi quruq massasi tarkibi (taxminan)")),
        S("content", "Aminokislotalar", ["Oqsillar tarkibida 20 xil aminokislota uchraydi", "Har birida aminoguruh $-\\text{NH}_2$, karboksil $-\\text{COOH}$ va radikal R bor", "Almashtirib bo‘lmaydigan aminokislotalar faqat ovqat bilan olinadi"], visual=scene("molecules", "Aminokislotalar zanjirga ulanib oqsil hosil qiladi")),
        S("content", "Peptid bog‘", ["Bir aminokislotaning $-\\text{COOH}$ va ikkinchisining $-\\text{NH}_2$ guruhi orasida hosil bo‘ladi", "Bunda suv molekulasi ajraladi", "$n$ ta aminokislotadan $n - 1$ ta peptid bog‘"], visual=plot([("x-1", "peptid bog‘lar soni")], [2, 20], "Aminokislotalar soni ortsa, peptid bog‘lar ham shuncha ortadi", "aminokislotalar", "bog‘lar")),
        S("content", "Oqsilning tuzilish darajalari", ["Birlamchi: aminokislotalar ketma-ketligi (peptid bog‘)", "Ikkilamchi: spiral yoki qatlam (vodorod bog‘lar)", "Uchlamchi: globula; to‘rtlamchi: bir necha zanjir birikmasi (gemoglobin)"], visual=plot([("sin(3*x)", "α-spiral proyeksiyasi")], [0, 12.57], "Ikkilamchi tuzilish: zanjir spiral bo‘lib o‘raladi", "", "")),
        S("content", "Denaturatsiya", ["Oqsil tabiiy tuzilishining buzilishi: harorat, kislota, ishqor, og‘ir metallar ta’sirida", "Birlamchi tuzilish saqlansa, qaytar bo‘lishi mumkin (renaturatsiya)", "Tuxum pishirilganda oqsil qaytmas denaturatsiyaga uchraydi"], visual=plot([("exp(-((x-37)^2)/60)", "ferment faolligi")], [10, 60], "Ferment 37 °C atrofida eng faol, qizdirilganda denaturatsiyalanadi", "°C", "faollik")),
        S("content", "Vazifalari", ["Katalitik: fermentlar; qurilish: kollagen, keratin", "Transport: gemoglobin; himoya: antitanalar", "Boshqaruv: insulin; harakat: aktin, miozin; energetik: 17,6 kJ/g"]),
        S("summary", "Xulosa", ["Oqsil — aminokislotalar polimeri, 20 xil aminokislota", "To‘rt tuzilish darajasi", "Asosiy vazifalar: katalitik, qurilish, transport, himoya"]),
    ],
    "worksheet": [
        B("match", "Oqsil va vazifasi", [T("Gemoglobin", "Kislorod tashish"), T("Insulin", "Qandni boshqarish"), T("Keratin", "Soch va tirnoq"), T("Pepsin", "Ferment (hazm)")]),
        B("truefalse", "To‘g‘ri yoki noto‘g‘ri?", [TF("Oqsillar tarkibida 20 xil aminokislota uchraydi.", True), TF("Birlamchi tuzilish vodorod bog‘lar bilan ushlab turiladi.", False), TF("Tuxum pishirilganda oqsil denaturatsiyaga uchraydi.", True), TF("Barcha fermentlar uglevoddir.", False)]),
        B("calc", "Hisoblang", [T("51 ta aminokislotali insulin zanjirlarida (bitta zanjir deb olsak) peptid bog‘lar soni?", "50"), T("100 ta aminokislotadan oqsil hosil bo‘lganda nechta suv molekulasi ajraladi?", "99"), T("Aminokislotaning o‘rtacha massasi 110. 300 ta aminokislotali oqsil massasi taxminan?", "33 000")]),
        B("find", "Tuzilish darajasini aniqlang", [T("Aminokislotalar ketma-ketligi", "Birlamchi"), T("α-spiral", "Ikkilamchi"), T("Globula", "Uchlamchi"), T("Gemoglobinning 4 zanjiri", "To‘rtlamchi")]),
        B("life", "Hayotiy savollar", [T("Yuqori haroratda (41 °C dan ortiq) isitma nega xavfli?", "Oqsillar, fermentlar denaturatsiyalanadi"), T("Nega o‘sayotgan bolaga oqsilli ovqat ko‘proq kerak?", "Oqsil — qurilish materiali"), T("Qaysi mahsulotlar oqsilga boy?", "Go‘sht, baliq, tuxum, sut, dukkaklilar")]),
    ],
    "cards": [C("Oqsil monomeri", "Aminokislota"), C("Aminokislotalar turi", "20 ta"), C("Aminokislotalar orasidagi bog‘", "Peptid bog‘"), C("Tuzilish buzilishi", "Denaturatsiya"), C("Biologik katalizator", "Ferment"), C("Kislorod tashuvchi oqsil", "Gemoglobin"), C("Himoya oqsillari", "Antitanalar"), C("Globula", "Uchlamchi tuzilish")],
    "terms": ["oqsil", "aminokislota", "peptid", "ferment", "gemoglobin", "denaturatsiya", "globula", "spiral", "keratin", "kollagen"],
    "questions": QS(r"""
Oqsillarning monomeri? | Aminokislota | Nukleotid | Glyukoza | Glitserin
Oqsillar tarkibida necha xil aminokislota uchraydi? | 20 | 4 | 64 | 10
Aminokislotalar orasidagi bog‘? | Peptid | Vodorod | Ion | Glikozid
Oqsilning birlamchi tuzilishi? | Aminokislotalar ketma-ketligi | Spiral | Globula | Bir necha zanjir birikmasi
Ikkilamchi tuzilishni qaysi bog‘lar ushlab turadi? | Vodorod bog‘lar | Peptid bog‘lar | Ion bog‘lar | Metall bog‘lar
Globula oqsilning qaysi tuzilishi? | Uchlamchi | Birlamchi | Ikkilamchi | To‘rtlamchi
To‘rtlamchi tuzilishga ega oqsil? | Gemoglobin | Mioglobin | Lizotsim | Ribonukleaza
Oqsil tabiiy tuzilishining buzilishi? | Denaturatsiya | Renaturatsiya | Replikatsiya | Translyatsiya
Biologik katalizatorlar? | Fermentlar | Gormonlar | Vitaminlar | Antitanalar
Kislorod tashuvchi oqsil? | Gemoglobin | Kollagen | Keratin | Aktin
Soch va tirnoq oqsili? | Keratin | Kollagen | Miozin | Albumin
Himoya vazifasini bajaruvchi oqsillar? | Antitanalar | Fermentlar | Aktin va miozin | Kollagen
Mushak qisqarishini ta’minlovchi oqsillar? | Aktin va miozin | Keratin va kollagen | Insulin va glyukagon | Gemoglobin va mioglobin
1 g oqsil parchalanganda qancha energiya ajraladi? | 17,6 kJ | 38,9 kJ | 4,2 kJ | 25 kJ
Aminokislotada qaysi funksional guruhlar bor? | $-\text{NH}_2$ va $-\text{COOH}$ | $-\text{OH}$ va $-\text{CHO}$ | faqat $-\text{COOH}$ | $-\text{NO}_2$ va $-\text{OH}$
50 ta aminokislotadan iborat zanjirda nechta peptid bog‘ bor? | 49 | 50 | 51 | 25
Oqsil tarkibida uglevodlarda bo‘lmagan qaysi element doimo bor? | Azot | Uglerod | Kislorod | Vodorod
Organizmda sintezlanmaydigan aminokislotalar? | Almashtirib bo‘lmaydigan | Almashtiriladigan | Nordon | Siklik
Qandni boshqaruvchi oqsil gormon? | Insulin | Pepsin | Kollagen | Tripsin
Denaturatsiyada odatda qaysi tuzilish saqlanib qoladi? | Birlamchi | Uchlamchi | To‘rtlamchi | Ikkilamchi
"""),
}

if __name__ == "__main__":
    doc = {"subject": "biologiya", "grade": 10, "language": "uz", "lessons": L}
    FILE.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print({k: len(v["questions"]) for k, v in L.items()})
