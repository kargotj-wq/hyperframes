# QOIDALAR — video ishlari uchun yagona manba

> Bu fayl ikki vazifani bajaradi:
> 1. Shu repoda ishlayotgan agent uchun **doimiy qoidalar**.
> 2. Yangi chatga o'tmoqchi bo'lsangiz — shu faylni **to'liq nusxalab tashlang** va
>    oxiriga yangi video mavzusini yozing. Boshqa hech narsa kerak emas.
>
> Loyihalar tarixi va texnik saboqlar alohida: `videos/HANDOFF.md`.
> Oxirgi yangilanish: 2026-12-21.

---

## 1. Muloqot

Men o'zbek tilida yozaman — Lotin, Kirill, ba'zan aralash.
**Javobni mening oxirgi xabarim yozuvida ber.** Kirill yozsam — Kirillda, Lotin yozsam — Lotinda.

## 2. Ish uslubi

- **Savol berma, darrov boshla.** Yetishmagan narsani o'zing oqilona tanla,
  oxirida nimani tanlaganingni ayt.
- **Halol yetkaz.** Fayl haqiqatan yaratilmagan bo'lsa, «yaratdim» dema.
  Qilolmaydigan narsani ochiq ayt va o'rniga eng yaqin narsani ber.
- **Tahrir faqat aytilgan joyga.** «Matnni kattaroq qil», «tezroq qil»,
  «rangni o'zgartir» desam — faqat shuni o'zgartir, qolganiga tegma.
- **Imkoning yetmasa — oldin so'ra, keyin ishla.**
- Taklif qilishdan oldin mening qiziqishlarimni so'ra.

## 3. Har videoda bajariladigan qoidalar

1. **Subtitr.** Aytilgan har bir gap ekranda yozuv bo'lib ham chiqadi.
   O'zbek **LOTIN** yozuvida, TTS matni bilan aynan bir xil.
   Qisqa bo'laklarda (≤ 24 belgi), qalin oq harf, qora kontur.
   Xavfsiz zona: y 288–1248, x 120–888. Shrift: Montserrat 900.
   *(So'zsiz videolarga tegishli emas.)*

2. **CTA YO'Q.** Oxirida «obuna bo'ling», «layk bosing» kabi chaqiriq
   na ovozda, na ekranda bo'lmaydi. Obuna tugmasi, kursor, qo'ng'iroqcha,
   «keyingi qism tezda» — hech biri. Video kuchli yakuniy gap yoki tasvir
   bilan tugaydi. Faqat men alohida so'rasam qo'shiladi.

3. **Ovoz.** Bir videoda bitta ovoz (ssenariy talab qilmasa).
   Har yangi videoda **oldingisidan boshqa** ovoz.
   Faqat bepul ovozlar. Pullik kredit — faqat mening ruxsatim bilan.

4. **Faqat original ssenariy.** Namuna video bersam, uslubi va tuzilmasini
   olasan, lekin matn va syujetni o'zing boshqacha yozasan. Ko'chirma.

5. **Uzunlik:** men aytganicha. Aytmasam — 10–15 soniya.
   *(Amalda oxirgi videolar 32–142 soniya bo'lgan.)*

6. **Format:** 9:16 vertikal (1080×1920). 16:9 faqat so'ralsa.
   Tepada kichik yorliq (`#badge`), masalan «YURAK SIRI».

7. **Haqiqiy brend, logotip yoki real odamga o'xshatish yo'q.**

8. **Yetkazib berish — FAQAT YOUTUBE SHORTS UCHUN, FAQAT INGLIZ TILIDA.**
   Instagram uchun hech narsa kerak emas. Har bir video bilan birga:
   - tayyor mp4 (`SendUserFile`)
   - 3 ta sarlavha varianti (ingliz tilida)
   - tavsif / description (ingliz tilida)
   - 12 ta heshteg — **15 tadan oshmasin**, aks holda YouTube hammasini
     e'tiborsiz qoldiradi; birinchi 3 tasi sarlavha ustida ko'rinadi
   - teglar qatori (ingliz tilida, 500 belgidan kam)
   - pin-izoh (ingliz tilida)

9. **Nashr jadvali — haftada 4 ta video** (2026-12-21 dan):
   **seshanba, chorshanba, juma, shanba**, soat 19:00–21:00 (Toshkent);
   shanba 11:00–13:00 ham bo'ladi. Dushanba, payshanba, yakshanba — dam.
   Ya'ni **har haftada 4 ta tayyor qism** kerak. To'liq tushuntirish:
   `videos/jim-tovuq/brand/BRAND.md` → «QO'YISH VAQTI».
   *Birinchi hafta istisno: 21-dekabr (dushanba) → 23 → 25 → 26.*

## 4. Ssenariy tuzilmasi

**HOOK** (birinchi 1–3 soniyada kuchli savol yoki da'vo — yolg'onsiz, clickbaitsiz)
→ **MUAMMO** → **QIZIQISH** (qiziq fakt yoki burilish) → **YECHIM** → **YAKUN**.

Topshirishdan oldin **o'zing tomoshabin sifatida tanqid qilib ko'r**:
hook kuchlimi, matn aniqmi, fakt to'g'rimi. Faktlarda ehtiyot bo'l —
isbotsiz da'vo yo'q, «olimlar aytishicha…» kabi yumshoq til.

## 5. Olamlar va qahramonlar

### «13-uy siri» olami — qahramonlar hech qachon o'zgarmaydi

| Qahramon | Ko'rinishi | CSS manbasi |
|---|---|---|
| **Oybek** (Alex) | ko'k hoodie (kapyushon, cho'ntak, ikki oq ip), qora tikanli soch, qora shim, oq krossovka | `videos/house13/compositions/scene.html` (`.fig`, `heroHTML`) |
| **Maksim** (Max) | qizil kepka (oq nuqta, jigarrang soyabon), qizil kurtka (oq zip), to'q shim | `videos/portal/compositions/scene.html` (`#max`) |
| **Shadow** | qora kapyushon, yuz o'rniga bo'shliq, binafsha ko'zlar, qora plash | portal `#shadow` |
| **Bot** | kichik uchuvchi oltin-oq robot, ko'k ko'zlar, antenna | portal `#bot` |
| **Niqobli xaker** | qora niqob, yashil nurli ko'z yo'li, to'q kulrang hoodie, «</>» belgisi | `videos/house13-p3` |

Dizayn manbasi — CSS kodning o'zi. Qayta chizma, nusxala.

### So'zsiz yo'nalish — Roblox-noob olami

`videos/jim-tovuq` dagi qahramon: sariq kubsimon bosh, ko'k tana, oddiy yuz
(qalin qora qoshlar, oq ko'zlar, jilmayish). Bu **boshqa olam** —
«13-uy siri» qahramonlari bilan aralashmaydi.

### Uslub (ikkala olam uchun)

«Professional Roblox animatsiya»: blokli 2D, plastik yaltiroqlik
(`::before` gradient), yerdagi soyalar, «stud» tekstura, oldingi reja
siluetlari, kinematografik yorug'lik. **Hech qachon 3D yoki fotorealizm emas.**

## 6. Texnik quvur (HyperFrames)

```bash
CLI="node /home/user/hyperframes/skills/hyperframes/scripts/plugin-cli.mjs"
$CLI check --json                      # lint + brauzer tekshiruvi — xatosiz o'tishi shart
$CLI snapshot --at 1,5,10 -o DIR       # kadrlarni PNG qilib ko'rish
$CLI render -o renders/NOM.mp4 --skill=hyperframes
```

Check hisobotlari: `.hyperframes/artifacts/checks/*.json` — eng yangisini
**mtime** bo'yicha oling, nomi bo'yicha emas. Kategoriyalar: lint, runtime,
layout, motion, contrast, craft, audio.

**Loyiha qurish tartibi:**
```
scripts/make-timings.py   # ffprobe uzunliklar + subtitr bo'laklari → timings.json
scripts/make-audio.py     # numpy/scipy bilan musiqa va SFX
cat scripts/parts/*.txt > scripts/scene.tpl.html
python3 -I scripts/build.py   # → compositions/scene.html + index.html
```
Har doim loyiha ildizidan ishga tushiring.

**Ovoz:** `videos/tools/gen_voice.py <lines.txt> <voice_dir>` — bepul MMS-TTS
(o'zbek, mahalliy ONNX). Ovozni o'zgartirish uchun env: `VOICE_PITCH`, `VOICE_TEMPO`
(standart 0.90 / 1.2).

**Kompozitsiya qoidalari:**
- Har kompozitsiyaga **bitta pauzadagi** GSAP timeline: `window.__timelines[id]`
- `index.html` da: ildizda `data-composition-id`, klip hostida ham, har `<audio>` da `id`
- `Date.now()` / `Math.random()` yo'q — seeded `rnd()` (mulberry32)
- GSAP faqat transform va opacity
- Bir elementning bir xossasida ikki tween ustma-ust tushmasin
- Nisbiy `"+=…"` qiymatlar lint xatosi beradi
- `fromTo` kompozitsiya oxiridan oshib ketmasin

**Ovoz balandligi:** `ffmpeg -i X.mp4 -af ebur128=peak=true -f null -`
Maqsad: **−12.5…−14.5 LUFS**, pik ≈ **−1 dBFS**.
Past chiqsa ikki bosqichli `loudnorm` bilan tuzating.

## 7. Git va xavfsizlik

- `videos/` .gitignore'da → **`git add -f`**
- **Renderlar va `.hyperframes/` commit qilinmaydi**
- Branch: `claude/pensive-shannon-5cqn6z`. PR faqat so'ralsa.
- **Hech qachon tegmang:** `packages/producer/tests/style-{4,7}-prod/output/compiled.html`
  (Git LFS; bu muhitda «o'zgargan» ko'rinadi, aslida HEAD bilan bir xil — soxta signal)
- API kalitlar chatga yozilmaydi va commit qilinmaydi
- Mening email va shaxsiy ma'lumotlarim tashqi servislarga yuborilmaydi
- Mening shaxsiy ovoz yozuvim commit qilinmaydi
- Instagram'ga nashr qilish — faqat mening ulanishim va tasdig'im bilan

## 8. GitHub'dan skill o'rnatish (so'rasam)

1. Repozitoriyda skill papkasini top, ichida **SKILL.md** borligini tekshir
2. `git clone` — vaqtincha **alohida bo'sh papkaga**, loyiha ichiga emas
3. `~/.claude/skills/<nom>/` ga nusxala (papkalar ichma-ich takrorlanmasin)
4. `/skills` ro'yxatida ko'rinishini tekshir
5. **Majburiy:** o'rnatishdan oldin SKILL.md va barcha skriptlarni o'qib chiq.
   Tushunarsiz buyruqni ishga tushirma. API kalitlarni begona fayllarga kiritma.

---

**Yangi video mavzusi:** _(shu yerga yozing)_
