---
name: viralhooks
description: "Reels, Shorts, TikTok va Instagram videolari uchun birinchi 1.5 soniyalik HOOK (ochilish) yozadi — mavzu, ssenariy, tayyor video yoki shunchaki g'oyadan. Har safar 6 ta tartiblangan variant beradi: aytiladigan gap, ekrandagi matn, ko'rinadigan kadr va nega ishlashi. Qo'shimcha: muqova (cover) matni, pin-izoh va scroll-testi bahosi. Ishlat: foydalanuvchi hook, huk, ochilish, boshlanish, birinchi soniya, viral, sarlavha, cover, muqova, 'boshi kuchsiz', 'hech kim ko'rmayapti', 'retention past', 'odamlar tashlab ketyapti' desa; shuningdek yangi video ssenariysi tayyor bo'lib, uni kuchliroq boshlash kerak bo'lganda — skill nomi aytilmasa ham. Triggers: hook, huk, hooks, viralhooks, ochilish, boshlanish, birinchi soniya, scroll, retention, cover, muqova, sarlavha, viral, залипание, хук, начало, обложка, заголовок."
---

# VIRALHOOKS — birinchi 1.5 soniya

Reels/Shorts'da odam videoni **1.5 soniyada** tashlab ketadi yoki qoladi. Bu skill shu
1.5 soniyani yozadi. Qolgan hamma narsa — montaj, subtitr, render — boshqa skilllarniki
(`/hyperframes`, `/sodda-motion`).

## Asosiy qonun

> **Hook — videoning boshi emas. Hook — videoning eng kuchli joyi, boshiga ko'chirilgani.**

Ko'pchilik videoni xronologik boshlaydi: tanishtiruv → muammo → yechim. Bu o'ladi.
To'g'risi: eng kutilmagan daqiqani topib, uni 0-soniyaga qo'yish, keyin orqaga qaytish.

## Ish tartibi

### 1-qadam — PAYLOAD'ni top
Materialni o'qib, bitta savolga javob ber: **bu yerda eng kutilmagan narsa nima?**
Bu da'vo, raqam, tasvir yoki e'tirof bo'lishi mumkin. Odatda u ssenariyning
o'rtasida yoki oxirida yotadi.

### 2-qadam — OCHIQ HALQA (open loop) yarat
Hook savol **tug'dirsin**, lekin javob **bermasin**. Odam javobni olish uchun qoladi.
- ❌ «Men tarakanlarni sindirdim, chunki o'z trendimni boshladim.» — halqa yopiq, ketadi.
- ✅ «Men tarakanlarni sindirdim.» — halqa ochiq, qoladi.

### 3-qadam — 6 ta variant yoz
Quyidagi 6 turdan har biriga bittadan. Keyin kuchidan pastga tartibla.

### 4-qadam — SCROLL-TEST
Har bir hookni 3 mezon bo'yicha 0–2 ball bilan baho (jami 6):
| Mezon | 0 | 1 | 2 |
|---|---|---|---|
| **Da'vo** | tanishtiruv | qiziq | shok |
| **Tasvir** | statik | harakat bor | kutilmagan |
| **Halqa** | yopiq | yarim | ochiq |

5 balldan past hookni bermaydi — qayta yoz.

### 5-qadam — o'z-o'zini tekshir
Berishdan oldin so'ra: **video bu hookning va'dasini bajaradimi?**
Bajarmasa — bu clickbait. Clickbait obunachini yo'qotadi va algoritm uni jazolaydi.
Hookni pasaytir yoki videoni kuchaytir. Yolg'on va'da bermaydi.

## 6 ta hook turi

**1. DA'VO (eng kuchli)** — birinchi shaxsda qisqa, jasur gap.
> «Men tarakanlarni sindirdim.» / «Men 3 kun uxlamadim.» / «Men buni hech kimga aytmagandim.»
Kadr: qahramon to'g'ridan kameraga, yaqin plan.

**2. SOVUQ OCHILISH (cold open)** — videoning OXIRGI sahnasidan boshlash, keyin kesib bosh.
> «Kechasi hamma uxlaganda men yashirincha...» → KESISH → boshiga
Kadr: qorong'i, bitta yorug'lik manbai, yuzda nur. Eng yaxshi retention beradi.

**3. SAVOL** — tomoshabin o'zi haqida o'ylab qoladigan savol.
> «Nega hamma "bu shaharda" deb yozyapti?» / «Sizda ham shunaqami?»
Kadr: savol tug'diradigan tasvir, odam emas.

**4. RELEITEBL (tanish holat)** — kulgili va hammaga tanish.
> «Buvim ham tarakan video ko'radi.» / «Do'stim 3 kundan beri telefondan chiqmaydi.»
Kadr: o'sha holatning aniq tasviri, mubolag'a bilan.

**5. RAQAM** — o'sish yoki kutilmagan miqdor.
> «3 kunda butun shahar.» / «10 odamdan 1000 taga.»
Kadr: ekranda hisoblagich yugurib ketadi.

**6. QARAMA-QARSHILIK** — ikki qism bir-biriga zid.
> «Hamma meni qahramon dedi. Lekin kechasi...»
Kadr: ikki kadr tez almashadi (yorug' → qorong'i).

## Anti-naqshlar — hech qachon

- «Salom hammaga», «Bugun sizga aytaman», «Kanalga xush kelibsiz»
- Logo yoki intro-zastavka (1 soniya ham)
- Sekin kirish: kamera avval bo'sh xonani ko'rsatadi
- Hech kimni qiziqtirmaydigan savol: «Siz qanday o'ylaysiz?»
- Ekranda 8 so'zdan ko'p matn
- Jim boshlanish — ovoz 0-soniyadan bo'lsin

## Format qoidalari

- **Ekrandagi matn:** 3–5 so'z, o'zbek **lotin** yozuvida, aytilgan gap bilan bir xil.
- **Ovoz:** hook gapi 1.5–2.5 soniyaga sig'sin (~6 so'zgacha).
- **Kadr:** birinchi freymda yo yuz (ko'z ko'rinsin), yo harakat, yo kutilmagan narsa.
- **Vertikal 9:16**, matn xavfsiz zonada (pastdan 1400 px gacha).

## Javob shakli (har safar shunday ber)

Avval 6 ta hook, kuchidan pastga. Har biri:

```
**N. TUR NOMI** — scroll-test: X/6
🗣 «aytiladigan gap»
📺 Ekranda: MATN · ko'rinadigan kadr
💡 Nega ishlaydi: bir jumla
```

Keyin:
- **Muqova (cover) matni** — 3 variant, har biri 3 so'zgacha
- **Pin-izoh** — savol bilan tugaydigan bitta izoh (komment ko'paytiradi)
- **Agar video allaqachon tayyor bo'lsa:** hookni qo'shish uchun nima o'zgaradi
  (odatda boshiga ~2 s sovuq ochilish + qayta render), yangi umumiy uzunlik bilan.

## HyperFrames videosiga hook qo'shish

Tayyor loyihada hook — bu **yangi birinchi sahna**, qolgan hamma narsa siljiydi:
1. `scripts/lines.txt` boshiga hook gapini qo'sh (subtitr = TTS matni).
2. Ovozni qayta generatsiya qil, `make-timings.py` ni yurgiz — qolgan qatorlar avtomatik siljiydi.
3. `p4_scenes.txt` da barcha vaqtlarga qo'shilgan soniyani qo'sh, yoki hookni alohida
   sahna qilib, qolganini bitta `tl` offset bilan sur.
4. `check` → `snapshot` → `render`.

Sovuq ochilish (2-tur) uchun oxirgi sahnaning bir qismini qayta ishlatish eng arzoni:
o'sha elementlarni boshida ham ko'rsatib, 2 soniyadan keyin kesib tashlash.

## Kontekst

Agar loyiha «13-uy siri» / Oybek–Maksim koinotidan bo'lsa: qahramonlar o'zgarmaydi,
uslub «professional Roblox animatsiya», oxirida **CTA yo'q** (obuna/layk so'ralmaydi).
Hook ham shu uslubda bo'lsin.
