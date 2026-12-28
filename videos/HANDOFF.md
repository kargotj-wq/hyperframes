# HANDOFF — video loyihalari holati

> **Qoidalar bu faylda EMAS.** Barcha doimiy qoidalar (subtitr, CTA, ovoz,
> qahramonlar, texnik quvur, git, xavfsizlik) → **`videos/QOIDALAR.md`**.
> Bu fayl faqat loyihalar tarixi va texnik saboqlar.

Branch: `claude/pensive-shannon-5cqn6z`.

## Loyihalar

> ⚠️ Quyidagi eski loyihalar tavsifida «obuna CTA» uchraydi — bu **tarix**,
> qoida emas. 20-dekabrdan boshlab yangi videolarda CTA qo'yilmaydi
> (`QOIDALAR.md`, 3.2-band).

### 1) `videos/kim-qoladi` — «Faqat bittasi qoladi» (45 s, 9:16) — TUGAGAN
- Yakuniy render: `renders/faqat-bittasi-qoladi-fenrir.mp4` (foydalanuvchi tanlagan; AnyToSpeech Gemini «Fenrir», `uz-UZ`).
- Ovoz: `assets/voice/fenrir-narration.wav`, `index.html` ichida `<audio id="vo-fenrir">`. Commit qilingan (`395d6ec`).
- Qolgan ish: yo'q.

### 2) `videos/roblox-imtihon` — «Roblox imtihoni» — OVOZ KUTILMOQDA
- Ovozsiz render bor: `renders/roblox-imtihon-ovozsiz.mp4`.
- Foydalanuvchi ovoz yozuvini yuklashi yoki TTS so'rashi kerak. Ovoz tayyor bo'lgach `index.html` ga `<audio>` qo'shib qayta render qiling.

### 3) `videos/portal` — «Portal» 1-epizod (45 s, 9:16) — TUGAGAN (v1)
Talab: Roblox ruhidagi blokli 2D multfilm, bir xil qahramonlar (Alex — ko'k hoodie/qora tikanli soch; Max — qizil kepka/kurtka; Shadow — qora kapyushon/binafsha ko'zlar; Bot — oltin-oq robot/ko'k ko'zlar), 5 sahna, dialog/hikoyachi yo'q, faqat musiqa va SFX, shok cliffhanger bilan tugaydi.
- Render: `renders/portal-ep1.mp4` (1080×1920, 30 fps, −13,5 LUFS). Foydalanuvchiga yuborilgan. Commit: `1ffc02b`.
- Fayllar:
  - `index.html` — root `main`, `scene` sub-kompozitsiyasi, `score.wav` + ~40 ta `<audio>` SFX klipi.
  - `compositions/scene.html` — butun vizual (o'rmon, eshik, qahramonlar CSS bilan, Bot, gologramma, energiya, kamera `cam()`/`shake()` yordamchilari). Sahna vaqtlari fayl ichida izohlangan: S1 0–3, S2 3–12, S3 12–22, S4 22–35, S5 35–45.
  - `scripts/make-audio.py` — musiqa va 5 ta maxsus SFX ni numpy/scipy bilan sintez qiladi (`python3 -I scripts/make-audio.py`, deterministik, seed 20261216). Natija: `assets/music/score.wav`, `assets/sfx/{rumble,creak,thud,zap,hum}.wav`.
  - Musiqa vaqtlari: 41,95 s Shadow zarbasi, 42,46 s dan **qasddan sukut** (qora ekran), 42,85/43,55/44,15/44,65 s yurak urishlari, 45 s da keskin kesilish. Vizual `#black` 42,4 s da, ko'zlar 43,0 s dan.
- Mumkin yaxshilashlar (ixtiyoriy):
  - 0–3 s zoomida qahramonlar kesilib qoladi (kamera `cam(0.2, 540, 980, 1.85…)`).
  - Shadow ishora qilgan qo'li qora blok ko'rinishida; kontur/yorug'lik qo'shish mumkin.
  - `check` da 3 ta craft ogohlantirishi (`first_frame_empty`, 2 ta `dead_stretch`) — ular namuna olish bilan bog'liq, amalda sahna harakatda.
  - Keyingi epizod uchun `compositions/scene.html` dagi qahramon CSS ini (`#alex`, `#max`, `#shadow`, `#bot`) o'zgartirmang — dizayn izchilligi talab qilinadi.

### 4) `videos/house13` — «13-уй сири» (45 s, 9:16) — TUGAGAN, foydalanuvchiga yuborilgan
- Render: `renders/13-uy-siri.mp4`. Fenrir ovozi (5 bo'lak `assets/voice/seg1-5.mp3`), musiqa/SFX `scripts/make-audio.py` dan.
- Foydalanuvchi: «Video juda zo'r chiqqan» — dizayn va uslubni (blokli Roblox, Alex qahramon, studlar, soyalar, oldingi reja) saqlang.

## Ulangan xizmatlar (muhitda)
- AnyToSpeech (TTS; `music_generate` faqat pullik reja), ElevenLabs (bepul reja, kredit deyarli tugagan), HeyGen (o'zbek tili yo'q), vidIQ.
- Tarmoq ruxsat ro'yxatiga qo'shilgan hostlar: `resource2.heygen.ai`, `anytospeech.com`, huggingface hostlari.
- Whisper: `~/.cache/hyperframes/whisper/whisper-cli` (large-v3) — ovozni tekshirish uchun.

## Boshqa
- `/home/user/tnotesjs/en-words` — foydalanuvchi so'raganidek klon qilingan ingliz so'zlari lug'ati (faqat o'qish; maqsadi hali aytilmagan).
- Ochiq savollar foydalanuvchiga: (a) ikkala `compiled.html` ga `git update-index --assume-unchanged` qo'yilsinmi (javob yo'q); (b) `en-words` nima uchun kerak.


## «13-уй сири» 2-қисм (videos/house13-p2) — TAYYOR
- 54.5 s, 1080x1920, Fenrir ovozi (13 ta jumla, har biri alohida mp3), qahramon nomi: **Ойбек** (dizayn Alex bilan bir xil).
- Har bir gap subtitr sifatida ekranda; oxirida yozma + ovozli "Keyingi qismini ko'rmoqchi bo'lsangiz, menga obuna bo'ling!" (CTA).
- Syujet: lyuk yopiladi, qizil ko'zlar -> eski o'yinchoq robot -> yashirin laboratoriya -> katta monitorda "ОЙБЕК" kartochkasi va "ДИҚҚАТ: ОЙБЕК ИЧКАРИДА" -> orqadan kimdir yelkasiga qo'l qo'yadi, qora kadr.
- CLIFFHANGER (3-qism shundan boshlanadi): Ойбек yelkasidagi qo'lni sezib orqasiga o'giriladi, noma'lum shaxs kim ekani ochilmagan.
- Qayta yig'ish: `python3 -I scripts/build.py` (shablon: scripts/scene.tpl.html, vaqtlar: scripts/timings.json), audio: `python3 -I scripts/make-audio.py`.
- Render: videos/house13-p2/renders/13-uy-siri-2.mp4 (gitga qo'shilmaydi).


## «13-уй сири» 3-қисм / 3-КУН «Кутилмаган ёрдамчи» (videos/house13-p3) — TAYYOR
- 56 s, 1080x1920, Fenrir (12 jumla), ekran tepasida "13-УЙ СИРИ | 3-КУН", har bir gap subtitr, oxirida yozma + ovozli obuna CTA ("4-ҚИСМ ЭРТАГА!").
- YANGI PERSONAJ: qora niqobli XAKER — qora niqob (yashil nurli ko'z yo'li), to'q kulrang hoodie, yashil chiziqlar va "</>" belgisi. U Shadow EMAS (Shadow: qora kapyushon, binafsha ko'z). Dizayn manbasi: house13-p3/scripts/scene.tpl.html (`.hk`, `hackerHTML`). 3 yil oldin Brookhaven'da izsiz yo'qolgan mashhur xaker; Ойбекка yordam beradi.
- Syujet: qo'l yelkaga -> xaker ko'rinadi (zarar yetkazmaydi) -> yangiliklar (izsiz yo'qolgan xaker) -> oltin kalit -> yashirin ventilyatsiya -> ikkalasi quvurda emaklaydi -> qizil sirena -> temir panjara tusha boshlaydi.
- CLIFFHANGER (4-qism shundan boshlanadi): temir panjara yopilmoqda, Ойбек va xaker quvur ichida panjara tomon emaklayapti; ulguradilarmi — noma'lum. Oltin kalit Ойбекда.
- Qayta yig'ish: `python3 -I scripts/make-timings.py && python3 -I scripts/make-audio.py && python3 -I scripts/build.py`.


## «13-уй сири» 4-қисм / 4-КУН «Бўм-бўш шаҳар» (videos/house13-p4) — TAYYOR
- 52.8 s, 1080x1920, Fenrir (12 jumla), tepada "13-УЙ СИРИ | 4-КУН", har bir gap subtitr, oxirida yozma + ovozli obuna CTA ("5-ҚИСМ ЭРТАГА!"). Ovoz −13.2 LUFS.
- Syujet: Ойбек panjara ostidan sirg'alib chiqadi (yon ko'rinish) -> qizil osmonli bo'm-bo'sh Brookhaven (to'xtab qolgan mashinalar, odamlar yo'q) -> oltin kalitdagi bank belgisi (uch ustunli bino) -> bank binosi -> lobbi -> lift (-3) -> seyf xonasi -> qulfga kalit -> seyf ochiladi.
- Xaker bu qismda KO'RSATILMAGAN (skriptda yo'q) — taqdiri ochiq; foydalanuvchidan so'rash kerak.
- CLIFFHANGER (5-qism shundan boshlanadi): seyf eshigi ochilib, kuchli nur chiqadi, Ойбек orqaga yiqiladi; ichida nima borligi ko'rsatilmagan (faqat "?" va yorug'lik). Kalit Ойбекda.
- Qayta yig'ish: `python3 -I scripts/make-timings.py && python3 -I scripts/make-audio.py && python3 -I scripts/build.py`. Shablon: scripts/scene.tpl.html (sahnalar: stH ilgak, stS ko'cha, stK kalit, stB bank, stL lobbi, stE lift, stV seyf xonasi, stX qulf, stO ochilish, stCTA).


## «13-уй сири» 5-қисм / ФИНАЛ «Ҳақиқат» (videos/house13-p5) — TAYYOR
- 49.5 s, 1080x1920, Fenrir (10 jumla, oxirgisi CTA), tepada "13-УЙ СИРИ | ФИНАЛ", har bir gap subtitr, oxirida yozma + ovozli obuna CTA ("2-МАВСУМ ТЕЗДА!"). Ovoz −12.4 LUFS, peak −1.0 dBFS.
- Syujet: seyf nuri so'nadi, ichida katta yashil tugma va ekran -> ekranda XAKER paydo bo'lib kuladi, hammasi shaharni qutqarish uchun sinov bo'lganini aytadi (u qaytdi, dizayni o'zgarmagan) -> Ойбек yashil tugmani bosadi -> qizil osmon ko'k bo'ladi, odamlar va mashinalar qaytadi -> bankdan xursand chiqadi -> telefonga "2-СИНОВ БОШЛАНДИ" xabari -> kameraga qaraydi, orqada uzoqda 13-uy (2-mavsum ishorasi), layk/izoh chaqirig'i.
- Hikoya yakunlandi; 2-mavsum uchun ochiq ilgak: telefondagi "2-СИНОВ БОШЛАНДИ" xabari va 13-uy.
- Qayta yig'ish: `python3 -I scripts/make-timings.py && python3 -I scripts/make-audio.py && python3 -I scripts/build.py`. Sahnalar: stA seyf xonasi, stC seyf ichi/ekran, stP tugma, stD shahar, stB bank, stPh telefon, stF final, stCTA.


## Korean tili reklama-skiti (videos/koreys-tili) — TAYYOR (serialdan tashqari, mustaqil video)
- Foydalanuvchi yuborgan namuna videoning (3D blokli, "TOPIK GRAND" qizil beanie'li qahramon, ingliz/koreys tili hazili) ssenariysi bizning qahramonlar bilan qayta yasaldi. 25.6 s, 1080x1920, Fenrir (8 jumla + CTA), -13.8 LUFS.
- Qahramonlar: Ойбек (o'zgarmagan dizayn, beanie YO'Q), Maks (qizil kepka/kurtka, portal dizayni), yangi qo'shimcha personaj — yashil kepkali oynakli do'st; ko'cha bolalari.
- Brend: haqiqiy "TOPIK GRAND" logotipi ISHLATILMADI; o'rniga neytral "КОРЕЙС ТИЛИ КУРСИ" lavhasi (scene.tpl.html ichida `sg` bloki). Foydalanuvchi o'z brendini xohlasa, shu joyni almashtiradi.
- Koreys yozuvlari (한국어, 안녕하세요, 한국, Hangul harflari) Noto Sans KR 900 subset bilan: assets/fonts/noto-sans-kr-*.woff2 (faqat shu glyphlar bor — yangi harf kerak bo'lsa subsetni qo'shing).
- Tarkib: ko'cha (ENGLISH maktabi) -> Ойбек koreys kitobi bilan -> sinf (doska, bayroq) -> chipta TAS>ICN SEOUL -> "한국 Koreya" kartochkasi -> "Yo'q." -> Maks lapsha yeydi -> CTA.
- Qayta yig'ish: `python3 -I scripts/make-timings.py && python3 -I scripts/make-audio.py && python3 -I scripts/build.py`.


## «Obunachi va maxluq» (videos/obunachi-maxluq) — 19-dekabr 2026
- 142.4 s, 9:16, −13.4 LUFS, peak −1.0. Qahramon Oybek, do'sti Maksim (Max dizayni), obunachisi 10 ta, qog'ozda 1000. Subtitrlar LOTIN. Oxirida «Davomini bilish uchun obuna bo'ling!» + OBUNA BO'LING tugmasi.
- OVOZ: AnyToSpeech (Fenrir) kreditlari 8 qatordan keyin tugadi → foydalanuvchi ruxsati bilan butun video MMS-TTS (o'zbek, mahalliy ONNX, Hugging Face `davron112/mms-tts-uzb-cyrl-onnx`) bilan, pitch pastlatilgan. Fenrir s01–s08 `assets/voice_fenrir/` da. Kredit tiklangach `assets/voice/sNN.mp3` ni almashtirib `make-timings.py` → `make-audio.py` → `build.py` qayta yuriting.
- Skriptlar: scripts/make-timings.py, make-audio.py, build.py, scene.tpl.html (parts/ — bo'laklari). Sahnalar: T shahar, N tun/o'rmon, H uy, W devor, D chiqindixona, V xona/TV, P cho'chqalar, C g'or, CTA.
- Maxluq: binafsha, katta kvadrat bosh, sariq ko'zlar, uzun oyoqlar (o'z varianti).

## AI yasadi — «Bu video qanday yasaldi?» (videos/ai-yasadi)
- 55.7 s, 1080×1920. Namuna videodagi janr (meta-video), lekin o'z ssenariy/qahramonlar (Oybek, Maksim). Ssenariy: `scripts/lines.txt`.
- **Ovoz qoidasi:** har bir videoda BITTA doimiy bepul ovoz (MMS-TTS o'zbek). Yagona vosita: `videos/tools/gen_voice.py <lines.txt> <voice dir>` (+ `tools/mms_tts.py`, model yo'li `MMS_DIR`). Boshqa ovoz aralashtirilmasin.
- Qurish: `scripts/make-timings.py` → `make-audio.py` → `cat parts/*.txt > scene.tpl.html` → `build.py`.
- CTA: «Keyingi qismini ko'rmoqchi bo'lsangiz, menga obuna bo'ling» + komentga «video» deb yozing (CTA qo'shimchasi).

## Blog reaksiya — «Blog yuritganda tanishlar reaksiyasi» (videos/blog-reaksiya)
- 57.2 s, 1080×1920. Namuna (real odam, obunachi soni oshgani sari do'stlar munosabati o'zgaradi) formatidan ilhomlangan, lekin o'z ssenariy va Roblox qahramonlarimiz (Oybek/Maksim). Yuqorida ko'tariluvchi hisoblagich 200 → 1 000 000.
- Ovoz: yagona bepul MMS-TTS (`tools/gen_voice.py`), subtitrlar lotinda, oxirida obuna CTA. Komment-bait: «Sizning ham shunaqa do'stingiz bormi? Komentga yozing».
- Qurish: make-timings → make-audio → cat parts → build.py.

## Skill: SODDA MOTION (foydalanuvchi yuborgan sodda-motion.md paketi)
- Paket tekshirildi (SKILL.md, 6 ta reference, `scripts/sodda.mjs` — ffmpeg/ffprobe va `npx hyperframes` ni chaqiradi; tarmoqqa chiqish, kalit/parol o'qish yo'q) va `~/.claude/skills/sodda-motion/` ga o'rnatildi (sessiya konteyneri vaqtinchalik; yangi sessiyada fayl qayta yuborilsa, shu tartibda o'rnatiladi).
- Ishlatish: `node ~/.claude/skills/sodda-motion/scripts/sodda.mjs passport|speech|doctor ...` — video tahlili (format, pauzalar, loudness, kadrlar varaqlari), nutq→matn (uz/ru/en), montaj/subtitr/tekshiruv tartibi. Foydalanuvchi videosini montaj/tahlil/subtitr so'rasa shu skill bo'yicha ishlanadi.
- `setup` (HyperFrames skill nusxalari, ~0.5 GB nutq modeli) bajarilmadi: bu repoda HyperFrames skill'lari allaqachon bor; nutqni tanish kerak bo'lsa o'zi o'rnatiladi.

## Soxta obunachi siri (videos/soxta-obunachi)
- 32.5 s, 9:16. Mavzu: Maksim «1 000 000 obunachi»ni 5 000 so'mga sotib oladi, lekin ko'rishlar 3, izohlarda botlar, sotuv 0 → «100 ta haqiqiy tomoshabin 1 mln botdan qimmat». Tuzilish: HOOK (hisoblagich 12 → 1 000 000) → MUAMMO → QIZIQISH → YECHIM → CTA.
- Foydalanuvchi mavzu bermagan — qo'llanma qoidasiga ko'ra savolsiz o'zim tanladim. Yagona bepul ovoz (tools/gen_voice.py), lotin subtitrlar, oxirida obuna CTA.

## yurak-yengil — «Yurak siri» (48 s, 9:16) — namunaviy video (c0cce4e1…mp4, uyqu/Edison mavzusi) talqinida
- Mavzu: nega yig'lagandan keyin ko'ngil yengil tortadi (ssenariy original, his-tuyg'uli: Oybek + yig'layotgan Maksim). Tuzilma: HOOK → MUAMMO → QIZIQISH → YECHIM → CTA.
- Sahnalar: kechki xona (yomg'ir, qizil torsher, to'q yashil chiziqli devor, to'q sariq parda) → binafsha «ruyo» dunyosi (stress sharlari chiqib, fonuslarga aylanadi) → quchoq, tong, yuraklar → CTA.
- OVOZ: yangi, avvalgilaridan farqli — MMS-TTS, lekin `VOICE_PITCH=1.14 VOICE_TEMPO=0.93` (yumshoqroq, balandroq). Eskilari: standart 0.90/1.2. `tools/gen_voice.py` shu env o'zgaruvchilarni o'qiydi (default o'zgarmagan).
  Buyruq: `MMS_DIR=<mms papka>/ VOICE_PITCH=1.14 VOICE_TEMPO=0.93 python3 -I ../tools/gen_voice.py scripts/lines.txt assets/voice`
- Subtitrlar: Lotin, qisqa bo'laklar (≤24 belgi), qalin oq + qora kontur. Musiqa: yumshoq pad + qo'ng'iroqcha (Am→C major 27 s dan).
- Tekshiruv: lint 0/1, runtime 0/0, layout 0/5 (safe-zone), motion 0/0, contrast 0/0, craft 0/0, audio 0/0; −13.1 LUFS, peak −1.1.

## tarakan-trend — «Bu shaharda» (2026-12-20)

- **Davomiyligi:** 77.0 s · 9:16 (1080×1920) · −14.4 LUFS, peak −1.0
- **Mavzu:** foydalanuvchi bergan mem-ssenariy (tarakan trendidan charchash → o'z trendini yaratish → kechasi yashirincha tarakan videosi).
- **Tuzilma:** HOOK (telefon ekranida tarakan memi) → MUAMMO (hamma joyda tarakan, Patrik telefondan chiqmaydi) → BURILISH («Bas!») → O'SISH (10 → 1000 → butun shahar) → G'ALABA (ura, robot xori) → YAKUN (kechasi yashirincha, buvi eshikda, «salom tarakanchikim»). **CTA yo'q** — yangi qoidaga muvofiq.
- **Yangi texnika (bu loyihada birinchi marta):**
  - `scripts/gen_voices.py` — **7 ta personaj ovozi** bitta bepul MMS modelidan: N narrator, G buvi (tremolo), P Patrik (past), W uzoqdagi ayol (aecho+lowpass), C tarakan (yuqori), S qichqiriq (vibrato+kompressor), R robot xori (ikki qatlam amix). `scripts/speakers.txt` har bir qatorga harf beradi.
  - `assets/voice/s19.mp3` — «Pa-pi!» robot xori TTS emas, **numpy bilan sintez qilingan** (arra to'lqin 168/268 Hz, bitcrush, 34 Hz LFO). Sabab: MMS modeli /p/ tovushini noto'g'ri o'qiydi.
  - **Aktyorlik qatlami** `p4_scenes.txt` da: `face()` (qovoq + qosh), `blink`, `eyesTo`, `brow`, `breathe`, `say()` (urug'li LCG bilan lab harakati), `smile/frown/tear/cryF`, `roach()` + `antWave`/`scuttle`.
  - **Guruh ko'rinishi:** `grp()`/`only(t, [...])` — har kadrda faqat kerakli personaj ko'rinadi, qolganlari yashiriladi. Bu personajlar bir-birini to'sib qolishining oldini oladi.
  - 3 ta sahna: stA xona, stB ko'cha, stC telefon ekrani; har birida o'z kamerasi.
  - `make-audio.py` — 112 BPM, bo'limli partitura (quirk / drive / triumph / robot / **night** (deyarli jim) / end).
- **Diqqat:** GSAP da `scale`/`scaleY` **absolyut** — `fig()` allaqachon `scale:0.8` bergani uchun 0.96 ga tvin qilish figurani kattalashtiradi. To'g'risi: `0.8 * koeffitsient`.
- **Tekshiruv:** lint 0/2 (z-index:-1 va fayl uzunligi — qabul qilingan), runtime 0/0, layout 0/2 (faqat TikTok o'ng chekka), motion 0/0, contrast 0/0, craft 0/0, audio 0/0.

---

## `jim-tovuq` — so'zsiz Roblox-noob film (40.5 s, 9:16)

**Nima bu.** Foydalanuvchi yuborgan 31 s lik Roblox «noob KFC yasaydi» videosini tahlil qilib,
o'sha uslubda HyperFrames'da noldan qurilgan film. **Inson ovozi yo'q, subtitr yo'q, CTA yo'q** —
har qanday tildagi odam tushunadi. Syujet: divanda o'yin o'ynab tovuq yeb o'tiradi → tovuq tugaydi →
oshxonaga tushadi → **butun pishirish jarayoni ko'rsatiladi** (un, sut, ko'piklagich, belash, qovurish,
chiqarish) → tovoqni to'ldirib qaytadi va kinoni davom ettiradi.

**Qahramon.** Klassik Roblox «noob»: sariq kub bosh, kо'k torso, sariq ajralgan qo'llar, yashil oyoqlar.
Hammasi CSS: `.pc` + `.yl/.bu/.gr` plastik soyalash (ichki yorug'lik + o'ng-pastki soya).
`noob(parent, x, baseY, z, scale)` — `e.P` (ll, lr, al, ar, to, hd) va `e.F` (yuz qismlari).

**Yuz tizimi — eng muhim qism.** Qora bosma yuz, `exp(kid, t, "nom")` bilan almashadi:
`cool · happy · chew · munch · flat · focus · angry · shock · sad · idea · bliss`.
Har biri qaysi elementlar ko'rinishini va qosh burchagini (`k`, `by`) belgilaydi. Komediya shu yerda.

**MUHIM GSAP saboqlari (keyingi loyihalarda vaqt tejaydi):**
1. **Qo'l burchagi ishorasi.** `transform-origin: 50% 7%` da **musbat rotation chap qo'lni TASHQARIGA**
   olib chiqadi. Ichkariga (pultni ushlash) uchun: chap `-44`, o'ng `+44`. Og'izga olib borish: o'ng `+104`.
   Tovoqqa tushish: o'ng `+7`.
2. **Uzun `yoyo+repeat` tvinlar boshqa tvinlar bilan urishadi.** `ar` ning 7 soniyalik titrash tvini
   2.5 s dagi «og'izga olib bor» tvinini bosib ketdi. Yechim: titrashni faqat bo'sh oynalarda
   (repeat sonini qisqartirib) qo'yish.
3. **`position: absolute` ni unutmang.** `.gb .gbody { left:0; top:8% }` da `position` yo'q edi —
   divlar oqimda tizilib, shisha tovoqning gardishi umuman ko'rinmadi. `.gb > div { position:absolute }` hal qildi.
4. **Rang o'zgarishi = qatlamlarni crossfade qilish**, CSS o'zgaruvchisini animatsiya qilish emas.
   Bir xil joyda `batt` → `half` → `gold` uchta nusxa, opacity bilan almashadi.
5. **Kamera cheklovi.** `cam(id,t,cx,cy,s,d)` da ko'rinadigan maydon `cy ± 960/s`. Dunyo shundan
   kattaroq bo'lmasa, kadr tagida qora chiziq chiqadi (A sahnasi 1700×2500 qilindi).

**Sahnalar (uchta dunyo, `cut()` bilan almashadi):**
- `#stA` mehmonxona 1700×2500 — devor, yog'och pol, yashil gilam, divan, TV (harakatlanuvchi
  yo'l o'yini), shisha tovoq (old planda, kadrdan chiqadi).
- `#stB` oshxona 1700×2100 — 45° stol, ikkita po'lat tovoq, ziravor qutisi, sut ko'zasi,
  ko'piklagich, sariq qo'l.
- `#stC` o'choq 1400×2100 — qora gaz plitasi, gaz halqasi, yog'li qozon, pufakchalar, bug', simto'r.

**Hikoya detali.** Tovoqda boshida 3 bo'lak: har tishlashda bittadan kamayadi (2.42, 8.5),
11.46 da oxirgisi ketadi va faqat ushoq qoladi. 34.60 da tovoq to'la (`FULL` guruhi).

**Tovush.** 108 BPM numpy partitura, 6 bo'lim: cozy · curious · cook · tense · win · warm.
72 ta SFX (crunch, pour, stir, shake, plop, sizzle, sweep, chime...) — **hech qanday inson ovozi yo'q**.
Render −20.7 LUFS chiqdi, shuning uchun `ffmpeg loudnorm` (ikki o'tishli) bilan **−13.6 LUFS / peak −1.0**
ga keltirildi. Keyingi safar: musiqa/SFX volume'larini boshidanoq ~1.8× ko'tarish kerak.

**Tekshiruv:** lint 0/1 (faqat fayl uzunligi), runtime/layout/motion/contrast/audio 0/0,
craft 0/5 — craft ogohlantirishlari **yolg'on** (kadrlar bilan tasdiqlandi: 0-kadrda qahramon bor,
harakat uzluksiz; tekshiruvchi faqat ildiz klip transformini sanaydi).

**Qayta qurish:**
```bash
cd videos/jim-tovuq
cat scripts/parts/p1_css.txt scripts/parts/p2_css_markup.txt \
    scripts/parts/p3_helpers.txt scripts/parts/p4_scenes.txt > scripts/scene.tpl.html
python3 -I scripts/build.py      # -> compositions/scene.html + index.html
python3 -I scripts/make-audio.py # -> assets/music/score.wav (40.5 s)
python3 -I scripts/make-sfx.py   # -> assets/sfx/*.wav (oshxona tovushlari)
```

### `jim-tovuq/brand/` — kanal brendi (2026-12-21)
- `avatar-ig.png` / `avatar-yt.png` — 1080×1920 emas, **1080×1080** profil rasmlari.
  Chekkasiz, faqat qahramon. IG to'q sariq, YT ko'k (doira kesimga kichikroq).
- `avatar-*-chicken.png` — qo'lida tovuq oyog'i bo'lgan eski variant.
- `avatar.html` + `shot.mjs` — manba. Qayta chizish: `node shot.mjs`
  (Playwright absolyut yo'l bilan import qilinadi: `/opt/node-tools/node_modules/playwright/index.mjs`).
- `BRAND.md` — kanal nomi variantlari, inglizcha YouTube matnlari (About,
  sarlavha, tavsif, teglar), o'zbekcha Instagram bio va heshteglar.

---

## `jim-televizor` — «Jim seriya» 2-qism (2026-12-21)

**42.0 s · 9:16 · ovozsiz (gap yo'q) · CTA yo'q · 1080×1920**
Render: `videos/jim-televizor/renders/jim-televizor.mp4` (19 MB, **commit qilinmaydi**).

**Hikoya.** O'yin o'ynab o'tirgan Roblox noob'ning televizori o'chib qoladi →
pult ham, tugma ham, rozetka ham yordam bermaydi → g'oyа → asboblar qutisi →
orqa qopqoqni 4 ta vint bilan ochadi → platada **kuygan kondensator** (shishgan, qorayg'an, tutayapti) →
payvandlagich bilan ikki oyog'ini eritadi, pinset bilan sug'uradi →
laganchadan yangisini oladi, o'rniga qo'yadi, payvandlaydi → qopqoqni yopadi →
tugmani bosadi → **jimlik** → televizor yonadi → o'yin davom etadi.
Birinchi qism bilan bog'liqlik: xuddi o'sha xona, stol ustida xuddi o'sha tovuqli tovoq.

**Uchta sahna (stage), har biri alohida kamera dunyosi:**
| Stage | Dunyo | Nima |
|---|---|---|
| A `#stA/#camA` | 1700×2500 | Mehmonxona: televizor, divan, gilam, tovoq, bola |
| B `#stB/#camB` | 1700×2400 | Televizorning orqasi: qopqoq, 4 vint, ichidagi bo'shliq |
| C `#stC/#camC` | 1700×2400 | Plataning makro plani: kondensatorlar, chiplar, asboblar |

**Aniq koordinatalar (yana tegishga to'g'ri kelsa).**
Stage C'da payvandlash nuqtalari `S1 (870, 1356)` va `S2 (940, 1356)` — kondensator tagida.
Payvandlagich `ironT(C, 1180, 560, 230, 760)`, `transform-origin: 50% 100%` →
**uchi** `(1295, 1320)`da. Shuning uchun S1 ga tushirish = `x:-425, y:36`, S2 = `x:-355, y:36`.
Pinset `tweez(C, 1160, 300, 150, 620)`, `transform-origin: 50% 0%` → **uchlari** `(1235, 920)`da.
Payvandlagichni **`rotation: 30`** bilan qiya ushlash kerak, aks holda sopi kondensatorni
"teshib o'tgandek" ko'rinadi.

**Dars: asbobni ko'z bilan emas, hisob bilan joylashtir.** Birinchi urinishda otvyortka ham,
payvandlagich ham, pinset ham nishondan 100–700 px chetda edi — chunki offsetlar "taxminan"
yozilgan edi. To'g'ri yo'l: elementning *ishchi uchi* dunyo koordinatasida qayerda ekanini
hisobla (`left + w/2`, `top + h` yoki `top`), nishon markazidan ayir — shu offset.

**Tovush.** 112 BPM numpy partitura, 11 bo'lim: cozy · dead · worry · sad · idea · work ·
wonder · fix · hold · win · warm. 96 ta SFX — **inson ovozi yo'q**.
38.00–38.85 orasida **ataylab mutlaq jimlik**, keyin televizor yonadi.
Musiqa `data-volume="0.70"` (1-qismda 0.42 edi) — shunda ham render −18.5 LUFS chiqdi,
`loudnorm` + `alimiter` bilan **−13.8 LUFS / peak −0.9 dBFS** ga keltirildi.
Keyingi safar: manba wav'larning o'zini yana ~1.6× ko'tarish kerak (data-volume 1.0 dan oshmaydi).

**Tekshiruv:** lint 0/1 (faqat fayl uzunligi), runtime/layout/motion/contrast/audio 0/0,
craft 0/5 — craft ogohlantirishlari yana **yolg'on** (1-qismdagi kabi).

**Qayta qurish:**
```bash
cd videos/jim-televizor
cat scripts/parts/p1_css.txt scripts/parts/p2_css_markup.txt \
    scripts/parts/p3_helpers.txt scripts/parts/p4_scenes.txt > scripts/scene.tpl.html
python3 -I scripts/build.py       # -> compositions/scene.html + index.html (42.0 s, 96 sfx)
python3 -I scripts/make-audio.py  # -> assets/music/score.wav (42.0 s)
python3 -I scripts/make-sfx.py    # -> assets/sfx/*.wav
```

---

## `jim-muzlatkich` — «Jim seriya» 3-qism (2026-12-21)

**42.0 s · 9:16 · ovozsiz (gap yo'q) · CTA yo'q · 1080×1920**
Render: `videos/jim-muzlatkich/renders/jim-muzlatkich.mp4` (21.5 MB, **commit qilinmaydi**).

**Hikoya.** Muzqaymoq olmoqchi bo'lib muzlatkichni ochadi → ichi iliq, muzqaymoq erib oqib ketgan →
chiroq yonib turibdi, demak tok bor → tushkunlik → g'oya → muzlatkichni tortib, orqasiga o'tadi →
kondensator panjarasi va ventilyator **qalin chang bilan qoplangan** → avval shnurni sug'uradi
(xavfsizlik detali) → cho'tka bilan beshta supurishda panjarani tozalaydi → ventilyatorga tiqilib
qolgan chang g'ujumini qo'li bilan sug'urib oladi → parrak bo'shab aylanadi → shnurni ulaydi →
kompressor yurib ketadi → kutadi (devordagi soat tez aylanadi) → **jimlik** → eshikni ochadi:
sovuq bug' to'kiladi, muzqaymoq qotib qolgan → yeb o'tiradi.
1-qismga ishora: muzlatkichning yuqori tokchasida xuddi o'sha tovuqli shisha tovoq.

**Uchta sahna:**
| Stage | Dunyo | Nima |
|---|---|---|
| A `#stA/#camA` | 1700×2600 | Oshxona: muzlatkich (old), shkaflar, devor soati |
| B `#stB/#camB` | 1700×2500 | Muzlatkichning orqasi: panjara, kompressor, ventilyator, shnur |
| C `#stC/#camC` | 1700×2900 | Makro: quvurlar + chang tasmalari (yuqorida), ventilyator (pastda) |

**Yangi texnik darslar**

1. **`position: absolute` ni UNUTMANG.** `mk()` bilan yaratilgan har bir bola div `bl` klassini
   olmasa, CSS'da o'zining `position: absolute` i bo'lishi shart. `.pipe`, `.fin`, `.dst` da
   bu yo'q edi — natijada ular bir-birining ustiga tik ustun bo'lib terilib ketdi. Bu xato
   **bir qarashda ko'rinmaydi**, faqat kadrda ko'rinadi.
2. **Chang/mo'yna qatlami:** bitta katta dog' emas, kichik doiralar to'ri. Dog' diametri
   `sqrt(w*h)/5.2` — patch kvadratmi yoki uzun tasmami, baribir to'g'ri o'lcham chiqadi.
   `min(w,h)*0.4` ishlatilsa kvadrat patchda ulkan shar chiqadi.
3. **Tozalanishni ko'rsatish:** chang tasmasiga `transform-origin: 100% 50%` qo'yib
   `scaleX: 1 → 0` — toza yuza chapdan o'ngga ochiladi, cho'tka harakati bilan mos tushadi.
   Oxirida `opacity: 0` ham qo'ying, aks holda ingichka chiziq qolishi mumkin.
4. **Asbob yo'lini kamera ko'rishi kerak.** Cho'tka dunyo bo'ylab x −150 dan 1690 gacha
   yurardi, kamera esa faqat 310–1390 ni ko'rardi — ya'ni supurishning yarmi kadrdan
   tashqarida edi. Avval kamera ko'rinish oralig'ini hisoblang, keyin harakat chegarasini.
5. **Ko'chadigan buyumni bitta guruhga soling.** Muzlatkichning 25 ta qismi alohida edi;
   tortish sahnasida kamerani siljitish bilan "aldash" ishlamadi. Barchasi `FR` div ichiga
   yig'ilgach, `tl.to(FR, {x, rotation})` bitta qatorda ishladi.
6. **Bug'/tuman oson haddan oshadi.** 8 ta radial dog' × 0.72 alfa = butun kadr oqarib ketdi.
   `.mist` alfasi 0.38, tween cho'qqisi 0.88, davomiyligi 1.25 s — shunda ko'rinadi, lekin
   kadrni yemaydi.

**Tovush — muammo hal bo'ldi.** 110 BPM, 16 bo'lim. 116 ta SFX, inson ovozi yo'q.
36.00–36.88 **mutlaq jimlik**, keyin eshik ochiladi.
Partiturada normallashtirishdan oldin **yumshoq to'yinish** qo'llandi
(`buf = tanh(buf*2.1)/tanh(2.1)`) — cho'qqilar bosilib, o'rtacha baland chiqdi.
Musiqa `data-volume="0.88"`. Natija: render **−13.9 LUFS / peak −1.3 dBFS** —
birinchi urinishdayoq me'yorda, `loudnorm` **umuman kerak bo'lmadi**.
(Taqqoslash: 1-qism −20.7, 2-qism −18.5 chiqqan va tuzatilgan edi.)

**Tekshiruv:** lint 0/1 (fayl uzunligi), qolganlari 0/0, craft 0/5 — yana o'sha yolg'on
ogohlantirishlar.

**Qayta qurish:**
```bash
cd videos/jim-muzlatkich
cat scripts/parts/p1_css.txt scripts/parts/p2_css_markup.txt \
    scripts/parts/p3_helpers.txt scripts/parts/p4_scenes.txt > scripts/scene.tpl.html
python3 -I scripts/build.py       # -> compositions/scene.html + index.html (42.0 s, 116 sfx)
python3 -I scripts/make-audio.py  # -> assets/music/score.wav (42.0 s)
python3 -I scripts/make-sfx.py    # -> assets/sfx/*.wav
```

---

## jim-yangi-yil — «Jim seriya» 4-qism (2026-12-22)

**Hikoya.** 31-dekabr, soat 23:38. Yalang'och archa turibdi. Noob o'yinchoq
osadi, mishura tortadi, girlyandani archaga yoyadi — **vilkani suqsa, yonmaydi**.
Tok bor-yo'qligini tekshiradi, girlyandani ko'zdan kechiradi → **makroda bitta
kuygan qora lampochka** topiladi. Buraб chiqaradi, yangisini qo'yadi →
**oltita lampochka birin-ketin yonadi**. Archa chaqnaydi, lekin yulduzga qo'li
yetmaydi — qutini tortib ustiga chiqadi va yulduzni qo'yadi. Soat 23:59 →
**00:00**, qo'ng'iroq. **Jimlik.** Derazada birinchi mushak. Tashqariga chiqamiz:
butun bino, yorug' deraza, osmonda mushakbozlik, qor yog'yapti.

**Uzunlik:** 52.0 s (foydalanuvchi «uzunlik muhim emas, Short bo'lsa bo'ldi»
degani uchun 42 dan uzaytirildi). CTA yo'q, gap yo'q, subtitr yo'q.

| Sahna | Olam | Nima bor |
|---|---|---|
| **A** — xona | 1800×3000 | devor, deraza (oy + yulduzlar), devor soati, tumba, rozetka, 5 pog'onali archa, girlyanda (14 lampochka × 2 qatlam), 5 o'yinchoq, 3 mishura, yulduz, karton quti, vilka, noob |
| **B** — girlyanda makro | 1700×**3400** | qalin sim, **6 ta yirik lampochka** (o'chgan / yongan / kuygan qora — uchta qatlam), katta qo'l, xira bargli fon (`.foli`) |
| **C** — tashqaridan | 1700×2800 | tungi osmon, uchta bino, yorug' katta deraza (ichida mitti archa + siluet), qor, 6 ta mushak portlashi |

### Shu qismda o'rganilgan narsalar

1. **Qo'l pivoti markazdan ancha chetda.** `kid.P.ar` ning yelkasi noob
   markazidan ~236 world px o'ngda. Qahramon kadr chetiga yaqin tursa yelka
   kadrdan chiqib ketadi va cho'zilish «havoga cho'zilgandek» ko'rinadi.
   **Chapdagi narsaga YUQORIGA cho'zilish uchun `kid.P.al` ishlating.**
   `ar` faqat tana oldidan pastga-chapga cho'zilishga yaroqli.
2. **Aylanish musbat = soat strelkasi yo'nalishi** (devor soati millari bilan
   tekshirildi). Osilib turgan qo'l +74 da pastga-chapga qaraydi.
3. **Bir xil rangdagi ikki narsa qo'shilib ketadi.** Vilka ham, rozetka ham
   krem rangda edi — kadrda bitta oq dog' bo'lib ko'rindi. O'zaro ta'sirlashadigan
   qismlarni qarama-qarshi tonda bering (vilka ko'mir rangga o'zgartirildi).
4. **2D da lampochkani to'liq aylantirmang.** `rotation: -540` buraш emas,
   yiqilish bo'lib ko'rinadi. To'g'risi: **±10° chayqalish + `scaleX` 0.88↔1
   puls** — bu aniq «burayapti» deb o'qiladi.
5. **Kamera chegarasi olam o'lchamini belgilaydi.** Biror narsani `s` masshtabda
   kadr markaziga qo'yish uchun `cy ≥ 960/s` VA `cy ≤ worldH − 960/s`.
   Lampochkalar qatorini s=0.70 da markazga olish uchun B olamini
   2600 → **3400** ga kattalashtirishga to'g'ri keldi.
6. **Makro kadrdagi bo'sh joyni xira dog'lar bilan to'ldiring** (`.foli` —
   fokusdan chiqqan barglar). Juda arzon, chuqurlik beradi.
7. **Mushaklarni «osmonga» emas, YAQIN kadr ko'radigan sohaga qo'ying.**
   Birinchi urinishda portlashlar kadrning chap-yuqori burchagidan tashqarida
   qolib ketgan edi. Har bir portlash uchun `screen = 540 + (wx−cx)·s` hisoblang.
8. **Har bir zarraga turlicha radius bering** (`rad * (0.70 + k*0.092)`) —
   aks holda portlash halqa bo'lib chiqadi, chaqnash emas.

### Tovush

110 → **112 BPM**, 20 bo'lim, **130 ta effekt**, inson ovozi yo'q.
Yangi asboblar: `sleigh()` (chana qo'ng'irog'i — yangi yil tovushi) va
`bellt()` (yarim tun qo'ng'irog'i, 48-nota).
**46.40–47.10 — JIMLIK** (musiqa konverti 0 ga tushadi), lekin qo'ng'iroq
SFX jimlik orasidan jaranglab turadi — eng kuchli tovush lahzasi.
3-qismdagi `tanh` to'yinishi saqlandi (k=2.1) → render **−14.5 LUFS /
peak −1.1 dBFS / LRA 6.2**, keyingi ishlov **kerak bo'lmadi**.

### Tekshiruv

`lint E0 W1` (529 qator), `runtime/layout/motion/contrast/audio E0 W0`,
`craft E0 W5` — o'sha uchala qismdagi kabi **soxta ogohlantirishlar**
(tekshirgich faqat ildiz klip transformini namuna oladi; kadrlar bilan
solishtirib tasdiqlandi). **Jami xato: 0.**

### Qayta qurish

```bash
cd videos/jim-yangi-yil
cat scripts/parts/p1_css.txt scripts/parts/p2_css_markup.txt \
    scripts/parts/p3_helpers.txt scripts/parts/p4_scenes.txt > scripts/scene.tpl.html
python3 -I scripts/build.py       # -> compositions/scene.html + index.html (52.0 s, 130 sfx)
python3 -I scripts/make-audio.py  # -> assets/music/score.wav (52.0 s)
python3 -I scripts/make-sfx.py    # -> assets/sfx/*.wav
```

---

## blocktown-yomgir — «Blocktown» 1-qism (2026-12-23)

Foydalanuvchining AI-video prompti asosida, lekin **kredit sarflamasdan**,
HyperFrames'da qo'lda qurildi (vidIQ balansi atigi 36 kredit edi).

**Hikoya.** Yomg'irli tun, neonli blokli shahar. Qora hudili yolg'iz qahramon
soyabon ostida ko'chada ketyapti. Ho'l asfaltda neon aks etadi. Ko'lmakda
uning teskari aksi — katta tomchi tushib aksni parchalaydi, u sekin qayta
yig'iladi. Qahramon to'xtab, soyabonni orqaga egib osmonga qaraydi, keyin
shahar ichiga singib ketadi. Gap yo'q, CTA yo'q.

**Uzunlik:** 32.0 s · 9:16 · **ikki fayl**: ovozli va butunlay ovozsiz
(prompt «no sound, silent video, mute» deganini hurmat qilib).

| Sahna | Olam | Nima bor |
|---|---|---|
| **A** — ko'cha | 3400×3200 | tungi osmon, uzoq siluetlar, 6 bino (yorug' derazalar), 6 neon belgi + ho'l yo'lda aksi, piyodayo'l, 3 chiroq ustuni (nur konusi), 4 ko'lmak + halqalar, 3 qatlam yomg'ir, qahramon + soyabon |
| **B** — ko'lmak makro | 1800×2400 | suv, neon aksi, **qahramonning teskari aksi** (ko'k siluet), suv yuzasi chiziqlari, tarqaluvchi halqalar |

### Yangi texnikalar

1. **Uzluksiz yomg'ir — bitta tween.** Har bir zarrani alohida aylantirish
   o'rniga: balandligi **2H** bo'lgan qatlam yasaladi, ichidagi naqsh **H**
   davriyligida ikki marta takrorlanadi, keyin qatlam `y: 0 → H` ga
   `repeat: ceil(DUR/per)` bilan suriladi. Chok ko'rinmaydi, 1 tween = 1 qatlam.
2. **Deterministik tasodif.** `Math.random()` taqiqlangani uchun oddiy LCG:
   `_s = (_s * 1103515245 + 12345) & 0x7fffffff`. Har renderda bir xil natija.
3. **Qahramon + soyabon bitta o'ramda.** `GUY` — 0×0 o'lchamli div,
   `transform-origin: 0 0`, chap-tepasi **oyoq ostidagi nuqtada**. Shunda
   `scale` oyoq ostida kichiklashtiradi (uzoqlashish effekti), `x/y` esa
   siljitadi. Bolalar manfiy koordinatalarda joylashadi.
4. **Ho'l asfaltda o'z aksi.** Soya qora yo'lda ko'rinmaydi. O'rniga oyoq
   ostidan pastga cho'zilgan gradient (`rgba(16,22,38,.82)` → shaffof) +
   tegish nuqtasida yupqa ko'k yaltiroq. Shusiz qahramon havoda osilib turadi.
5. **Neon aksi — radial gradient, chiziqli emas.** `linear-gradient` qattiq
   chekkali «tabletka» beradi. `radial-gradient(ellipse 46% 52% at 50% 2%, ...)`
   esa haqiqiy nur dog'i.
6. **Soyabon tebranishi alohida o'ramda** (`UMBW`), chunki soyabonning
   o'zida «orqaga egilish» tween'i bor — bitta `rotation` ustida ikki tween
   urushib qoladi (HANDOFF darsi #1).

### ⚠️ Uchinchi marta takrorlangan xato

`position: absolute` **uch marta** unutildi: `GUY`, `UMBW` va `.umb` da.
Loyiha CSS'ida `.tier`, `.clk`, `.umb` kabi klasslar faqat ko'rinishni
beradi — joylashuvni `mk()` qo'shadigan `bl` klassi beradi. **`mk()` ga
`bl` bermasangiz yoki inline `position:absolute` yozmasangiz, element
`static` bo'lib oqimda yo'qoladi.** Natija: qahramon ham, soyabon ham
kadrda umuman ko'rinmadi, lekin `check` 0 xato berdi — chunki tekshirgich
buni ko'rmaydi. **Doim kadrga qarang.**

### Tovush

Yomg'ir — uchta filtrlangan shovqin qatlami (1.8–11 kHz shitirlash,
0.6–2.6 kHz tomchilar, 45–260 Hz bosim) + uzoq shahar guvillashi.
Ustida 8 akkordli sokin garmoniya (Am–F–C–G), siyrak pianino kuyi,
ikki uzoq momaqaldiroq, tomchilar. Ko'lmak kadrida konvert 0.76 ga
tushadi — yomg'ir uzoqlashadi, tomchilar yaqinlashadi.
Render: **−13.3 LUFS / peak −1.6 dBFS**.

### Qayta qurish

```bash
cd videos/blocktown-yomgir
cat scripts/parts/p1_css.txt scripts/parts/p2_css_markup.txt \
    scripts/parts/p3_helpers.txt scripts/parts/p4_scenes.txt > scripts/scene.tpl.html
python3 -I scripts/build.py       # -> compositions/scene.html + index.html (32.0 s)
python3 -I scripts/make-audio.py  # -> assets/music/score.wav (32.0 s)
# ovozsiz nusxa:
ffmpeg -i renders/blocktown-yomgir.mp4 -an -c:v copy renders/blocktown-yomgir-ovozsiz.mp4
```

---

## jim-soya — «Jim seriya» 5-qism (2026-12-26)

**Vazifa boshqacha edi:** "shunaqa video yozki, tomoshabin o'tkazib yubora olmasin,
oxirigacha ko'rsin, like bossin, obuna bo'lsin." Ya'ni g'oya emas — **ushlab turish
tizimi** so'raldi. Epizod shunga qarab qurildi.

**Hikoya.** Quyoshli maydon. Noob qo'l silkitadi — **soyasi javob bermaydi**.
Sakraydi — soya qimirlamaydi. Chapga yuradi — soya o'ngga ketadi. Keyin soya
yerdan **tik turadi** va ketib qoladi. Noob yolg'iz qoladi, quyosh bulut ostida
qoladi. Soya qaytadi — qo'lida gul bor. Gulni yerga qo'yadi, gul **rangga
kiradi**. Noob jilmayadi. Ikkisi birga qo'l silkitadi — **oxirgi kadr birinchi
kadrning o'zi**, faqat endi qo'lida gul bor.

**Uzunlik:** 32.0 s · 9:16 · gapsiz · CTA yo'q · −13.4 LUFS / peak −1.0 / LRA 7.8

### Ushlab turish tizimi (har bir element nega bor)

| Vaqt | Nima | Nega |
|---|---|---|
| **0.00 s** | qo'li allaqachon tepada, soyaniki pastda | Anomaliya **nol kadrda**. Sarlavha, intro, tanishtirish yo'q. Ijtimoiy pleyerda birinchi kadr — muqova, shuning uchun savol o'sha yerda turishi kerak. |
| 1.7–4.4 s | qaraydi → sekin ko'taradi → sakraydi | Har 1.5–2 s da **yangi tekshirish**. Tomoshabin "endi javob beradimi?" deb kutadi. |
| 5.4–9.6 s | teskari yurish, oraliq kengayadi | Eskalatsiya: muammo kattalashadi. |
| **10.0 s** | soya tik turadi | Burilish. Bu yerda "nima bo'ldi?" degan savol "endi nima bo'ladi?" ga aylanadi. |
| 13.4–20.4 s | yolg'izlik, quyosh so'nadi, keng kadr | **Hissiy pastlik.** Like aynan shu yerda tug'iladi — kulgidan emas, achinishdan. |
| 20.6–26.4 s | soya qaytadi, gul olib keladi | Yechim kutilmagan: soya dushman emas edi. |
| **26.4 s** | gul rangga kiradi | Yagona rangli portlash — eng yorqin kadr eng oxirida. |
| **29–32 s** | birga silkitishadi, kadr = 0-kadr | **Loop.** YouTube qayta ko'rishni juda qattiq hisoblaydi. Gul farqi — "boshida gul bormidi?" deb qaytib ko'rishga undaydi. |

**CTA yo'q va bo'lmaydi.** Obuna "obuna bo'ling" deyilgani uchun emas, qahramon
yoqqani uchun bosiladi. Loop CTA'dan kuchliroq ishlaydi.

### Soya qanday qilingan — 6 urinishdan keyingi yechim

`shadowOf()` — **noob rigining qora nusxasi**, 0×0 o'ramda, `transform-origin: 50% 100%`.
Yakuniy sozlama: `SKEW = 0, SQSH = 0.86`, oyoqdan **+236 px o'ngda**.

Sinab ko'rilgan va **rad etilgan** yo'llar (keyingi safar takrorlamaslik uchun):

1. `skewX(-58) scaleY(0.44)` — geometrik jihatdan to'g'ri yotiq soya. **O'qilmaydi:**
   qismlar gorizontal tarqalib ketadi, bosh tanadan uzoqlashadi, natija — sochilgan
   parallelogrammlar.
2. `box-shadow: 0 0 0 16px` bilan qismlarni birlashtirish. **O'qilmaydi:** siluet
   plyus belgisiga aylanadi (tor bosh, keng qo'llar, tor oyoq).
3. Qo'llarni tanaga yaqinlashtirish. Plyus muammosi qoladi.
4. `skewX(-15) scaleY(0.80)` + bo'g'in bo'shliqlari. Yaxshiroq, lekin baribir lumpy.
5. **Ishlagan yo'l:** qiyalikni butunlay olib tashlash. Qora, yuzsiz, 14% pastroq
   nusxa — ko'z uni darhol "soya" deb o'qiydi, chunki **proporsiya saqlanadi**.

> **Dars:** yassi 2D blokli uslubda geometrik jihatdan to'g'ri soya o'qilmaydi.
> Multfilm tili aniqlikdan ustun turadi.

**Soya ko'rinmay qolgan ikki sabab** (ikkalasi ham kadrga qaraганda topildi):
- qahramon o'z soyasini **to'sib** turardi → soyani +236 px chetga surdik;
- `width: 100%` butun olam emas, **kamera kengligini** (1080 px) oladi → osmon,
  yer va maydon 3000 px li olamda 1080 px lik tasma bo'lib qolgan edi. Fon
  elementlariga **aniq piksel kengligi** berish kerak.

### Tovush

Marimba motivi (6 nota) boshida va oxirida **bir xil** — musiqa ham loop qiladi.
O'rtada: tarang minor variant → qorong'i dron + zarba (10.0 s) → siyrak pianino
(yolg'izlik, konvert 0.55 ga tushadi) → umid qaytishi → gul ochilganda shimmer.
55 ta tovush effekti, 7 lane. `k = 2.6` saturatsiya, `data-volume="0.96"`.

### Qayta qurish

```bash
cd videos/jim-soya
cat scripts/parts/p1_css.txt scripts/parts/p2_css_markup.txt \
    scripts/parts/p3_helpers.txt scripts/parts/p4_scenes.txt > scripts/scene.tpl.html
python3 -I scripts/build.py       # -> compositions/scene.html + index.html (32.0 s)
python3 -I scripts/make-audio.py  # -> assets/music/score.wav
```

---

## jim-uchish — «Jim seriya» 6-qism «UCHISH» (2026-12-27)

**Brif:** «20 yillik animator sifatida, eng chuqur animatsiyalardan foydalanib, 2D formatda».
Uch qismli turkumning birinchisi (UCHISH → TUSH → BIR YIL). Beovoz, personaj o'zgarmaydi.

**Hikoya:** noob qo'lda qanot yasaydi → yiqiladi → kattaroq yasaydi → yana yiqiladi →
yerda o'tirib bir **bargning spiral bo'lib tushishini** ko'radi → egri qanot yasaydi →
qoqmaydi, **yoyadi** — va uchadi. Yakun: bulutlar ustida, oltin kun botishi. CTA yo'q.

| Vaqt | Beat | Texnika |
|---|---|---|
| 0.0–3.2 | Shoxda, qanot bilan. Kamera orqaga | pull-back reveal |
| 3.2–8.5 | 1-urinish, qulash, buta | anticipation → squash → chang zarralari |
| 8.6–14.5 | Qayta qurish, bolg'a | ritmik montaj, uchqunlar |
| 14.5–17.2 | Sirg'alish — umid | torlar kiradi, mavzu yarmi |
| 17.2–19.0 | Shamol zarbasi, tumble | 1100° aylanish, `#speed` vinyetka |
| 19.0–21.3 | Tub nuqta | musiqa 0.52 ga tushadi |
| 21.4–26.0 | BARG spiral bo'lib tushadi | `spiral()` — 12 qadamli sinus yo'l |
| 26.0–30.4 | Fikr → egri qanot → sakrash | match cut, `back.out` pop |
| 31.5–42 | PARVOZ | **multiplane: 4 chuqurlik qatlami har xil tezlikda** |
| 42–48 | Kun botishi, kamera cheksiz orqaga | `BW` wrapper scale 1→0.34 |

### Yangi texnikalar (keyingi loyihalar uchun)

1. **Multiplane parallaks** — bitta kamera hamma narsani bir tezlikda siljitadi, shuning uchun
   chuqurlik HOSIL BO'LMAYDI. Yechim: har bir qatlamni alohida `drift()` bilan surish.
   Tezlik ∝ 1/masofa. Bu yerda: uzoq bulut −300 px, o'rta −1600, yaqin −4000 (bir xil vaqtda).
2. **Kamera orqaga ketishi = wrapper scale.** Haqiqiy kamerani kichraytirsak dunyo chetlari
   ko'rinadi. O'rniga: osmon to'liq kadrda qoladi, qolgan hamma narsa `BW` wrapper ichida
   `scale: 1 → 0.34` bilan kichrayadi. Chet yo'q, cheksiz chuqurlik hissi bor.
3. **Qanot rigi.** Yelka nuqtasida 0×0 wrapper, undan 5 ta slat yelpig'ich bo'lib chiqadi.
   `dir: ±1` — chap qanotda `left` manfiy va `transform-origin: 100% 50%`.
   `scaleX(-1)` ISHLAMAYDI: GSAP matritsasi T·R·Sk·Sc, ya'ni aks ettirilgandan keyin
   aylantiradi, shuning uchun ikki qanot bir tomonga qoqadi.
4. **`.sl` slat balandligi 52 px bo'lsa cho'pga o'xshaydi.** 100–124 px va ustma-ust qo'yilsa
   qanotga o'xshaydi. Kontrast uchun `0 7px 0 rgba(...)` pastki soya shart.
5. **O'tirish pozasi:** `kid.P.to` ni `y` bo'yicha surish MUMKIN EMAS — bosh, qo'l va oyoq
   alohida element, tanani surganda bo'yin uziladi. To'g'ri yo'l: oyoqni 78° burish +
   butun `KID` ni `y: FALL + 215` ga tushirish.
6. **Mavzu (motif) qaytishi.** 6 notali melodiya 0.3 s da yolg'iz marimbada, 30.8 s da
   to'liq orkestrda qaytadi. Hissiy yakunni shu yaratadi, tasvir emas.
7. **`.cl { border-radius: 999px }` katta bulutda to'rtburchak beradi** (radius balandlikning
   yarmida cheklanadi). `border-radius: 50%` — haqiqiy ellips.

### ⚠️ `position: absolute` — BESHINCHI MARTA
Bu safar `.gndA` va `.farg` da yo'q edi → yer butunlay yo'qoldi, kadr pastida qora chiziq.
**Qoida: p2 dagi HAR BIR yangi class `position: absolute` bilan boshlanadi.**

### Audio
`make-audio.py`: 23 akkordli garmoniya, 6 notali MOTIF, `strg()` torlar, `horn()` cholg'u,
`box()` musiqa qutisi (barg sahnasi), `riser()`, `dim_hit()` (shamol zarbasi).
`k = 1.9`, `data-volume = 0.90` → **−13.1 LUFS / peak −1.0 dBFS**.
`sfx.py`: 101 cue, 11 lane.

### Qayta qurish
```bash
cd videos/jim-uchish
cat scripts/parts/p1_css.txt scripts/parts/p2_css_markup.txt \
    scripts/parts/p3_helpers.txt scripts/parts/p4_scenes.txt > scripts/scene.tpl.html
python3 -I scripts/build.py && python3 -I scripts/make-audio.py
```

---

## jim-tush — «Jim seriya» 7-qism «TUSH» (2026-12-28)

Uch qismli turkumning ikkinchisi (UCHISH → **TUSH** → BIR YIL). Beovoz, personaj o'zgarmagan.

**Hikoya:** uxlayotgan noob → xona to'lqinlanadi → pol suvga aylanadi, karavot suzadi →
devorlar gulbarg kabi ochiladi → yorqin tush o'rmoni, oyoq ostida bloklar paydo bo'ladi →
**OLAM AG'DARILADI**, u shiftda yurishda davom etadi → yo'l tugaydi, pastga qadam tashlaydi →
rang halqalaridan o'tib **fonarlar maydoni**ga chiqadi → bitta fonarga qo'l cho'zadi →
uyg'onadi: oddiy xona, hech narsa yo'q → qo'lini ochadi — **yorug'lik o'sha yerda.**

### Yangi texnikalar

1. **180° gravitatsiya ag'darilishi — simmetrik yo'l.** Olam RC=(1260,1870) atrofida
   aylanadi, personajning `BOD2` si −180° ga teskari aylanadi, shuning uchun u ekranda
   tik turadi va «shift»da yuradi. Hal qiluvchi nuqta: **yo'l bloklari RC ga nisbatan
   simmetrik joylashtirilgan** (x = 300…2220, qadam 240, markaz 1260), shuning uchun
   180° dan keyin ular **xuddi shu koordinatalarda** qoladi va kamera o'zgarmagan
   koordinata tizimida ishlayveradi. Aks holda har bir kamera kalit kadrini
   (2·RCx − x, 2·RCy − y) bo'yicha qayta hisoblash kerak bo'lardi.
2. **Ag'darilgandan keyin ekranda o'ngga yurish = dunyoda x KAMAYISHI.** Aks ettirish
   yo'nalishni teskari qiladi; `walk()` ning o'zi simmetrik, shuning uchun ko'rinishi bir xil.
3. **Aylanadigan olamning osmoni 9200×9200 bo'lishi shart.** 4800×4600 osmon 180°
   aylanganda kadrning yarmini ochiq qoldirdi — qora burchak. Aylanish markazidan eng uzoq
   nuqtagacha bo'lgan masofaning **ikki barobari** kerak.
4. **Tunnel (ring pass).** 13 ta halqa, 0.17 s oraliq, `scale .14 → 5.4`, yarmi kameradan
   **oldinda** (z+24), yarmi orqada — shundagina «ichidan o'tish» hissi paydo bo'ladi.
5. **Fonar = gradient + ikki qatlamli bloom.** Tekis `background: #ffd98a` kulrang dog'
   bo'lib ko'rindi. To'g'risi: `radial-gradient(circle at 40% 34%, #fffdf2, #ffe6a8 34%, #ffc766)`
   + `box-shadow: 0 0 38px 13px rgba(255,198,110,.62), 0 0 90px 30px rgba(255,170,70,.26)`.
   **Uzoq qatlamga `blur()` qo'ymang** — bloomni o'ldiradi.
6. **Musiqadagi eng kuchli vosita — JIMLIK.** 37.6–42.0 da musiqa 0.46 ga tushadi va
   faqat qush ovozi qoladi. Tushdan keyingi bo'shliq. Yakundagi mavzu shundan keyin
   ikki barobar kuchli eshitiladi.
7. **Mavzu teskari chalinadi.** Ag'darilish paytida MOTIF notalari teskari tartibda va
   1.22× cho'zilgan holda chalinadi — olam ag'darilgani quloqqa ham yetadi.

### ⚠️ Takrorlangan xatolar
- **`mush(ROT, x, y, sc, z, col)` — argument tartibi.** `(…, sc, col, z)` deb chaqirgan edim:
  `z-index:#7de3ff` (yaroqsiz) va `background:8` (shaffof) → **daraxtlar umuman ko'rinmadi.**
  Yordamchi funksiya yozgandan keyin uni **birinchi marta chaqirganda** argumentlarni sanab chiqing.
- **Dunyo balandligi kamera masshtabidan kelib chiqadi.** `s = 0.70` da ko'rinish
  1920/0.70 = 2743 px. Dunyo 2600 edi → pastda qora chiziq. Qoida: `worldH ≥ 1920 / s_min`.
- **O'tirish pozasi:** son matras sathida bo'lishi kerak → `KID.y = matrasY + oyoq·sc − KID.top`.
  Bu yerda 215 px. (UCHISH da ham xuddi shu raqam chiqqan edi.)

### Audio
`make-audio.py`: 22 akkordli garmoniya (ag'darilishda **butun tonli** akkordlar — noaniqlik),
6 notali beshik mavzusi, musiqa qutisi (`box`), torlar, cholg'u. `k = 3.0`, `data-volume = 1.0`
→ **−13.6 LUFS / peak −1.4 dBFS / LRA 6.9**. `sfx.py`: 116 cue, 12 lane.

---

## jim-biryil — «Jim seriya» 8-qism «BIR YIL» (2026-12-28)

Uch qismli turkumning uchinchisi (UCHISH → TUSH → **BIR YIL**). Beovoz, personaj o'zgarmagan.

**Asosiy qoida: KAMERA BIR MARTA HAM QIMIRLAMAYDI.** Bitta `camSet(540, 960, 1.0)`,
52 soniya davomida birorta `cam()` chaqirig'i yo'q. Hamma o'zgarish kadr ichida sodir bo'ladi.
Bu cheklov emas — bu vosita: qimirlamaydigan ramka vaqt o'tishini ko'rsatishning eng kuchli yo'li.

| Vaqt | Fasl | Nima bo'ladi |
|---|---|---|
| 0–7 | Bahor | Keladi, chuqur qaziydi, urug' ekadi, tuproqni bosadi |
| 8–12 | Yomg'ir | Osmon kulrangga aylanadi, 56 tomchi, yerda ko'pik halqalari, **nihol chiqadi** |
| 12–22 | Yoz | Rang to'yinadi, quyosh ko'tariladi, chang zarrachalari suzadi, daraxt bo'yi bilan teng |
| 22–34 | Kuz | Amber rang, shamol, yashil→sariq to'lqin, 34 barg + 8 ta aniq uzilish |
| 34–43.6 | Qish | Ko'k-kulrang, qor, yalang'och shoxlar, **musiqa 0.44 ga tushadi** |
| 43.6–52 | Bahor | Qor eriydi, **gullaydi** — daraxt endi undan baland |

### Texnikalar

1. **Fasl o'zgarishi = qatlam crossfade.** Har bir element uchun 4–6 ta rang qatlami
   ustma-ust turadi (`skSP/skSU/skRA/skAU/skWI/skS2`, `grSP/grSU/grAU/grWI/grS2`,
   `hlSP/hlAU/hlWI`). Bitta `xfade(show, hide, t, d)` yordamchisi hammasini boshqaradi.
   Rangni tween qilishdan ko'ra qatlamni crossfade qilish ancha ishonchli.
2. **Besh zarracha tizimi** bitta `fallRun()`/`riseRun()` bilan: yomg'ir (56), qor (76),
   barg (34), gulbarg (42), chang (22). Har biri `fromTo` + `repeat` — seekable qoladi.
   Yon tebranish va aylanish alohida tweenlarda, aks holda `y` bilan to'qnashadi.
3. **Daraxt bitta guruh, uch rang qatlami.** `GRN`/`ORN`/`PNK` — bir xil 8 ta blob,
   faqat rangi boshqa. Fasl o'zgarganda to'lqin bo'lib (har biri 0.26 s kechikib)
   crossfade bo'ladi — bir vaqtda emas. Daraxt butun film davomida
   `scale 0.001 → 0.78` ga uzluksiz o'sadi.
4. **Qor shoxning BOLASI bo'lishi kerak.** Avval qorni alohida element qilib
   qo'ygandim — shox burchagini hisoblab joylashtirish kerak bo'ldi va u yonida suzdi.
   To'g'risi: `mk(branchEl, "snowcap", …)` — shox bilan birga aylanadi.

### ⚠️ Yalang'och daraxt «elektr ustuni» bo'lib qolgan edi
Ikki xato birgalikda:
- **Shox chapga cho'zilishi uchun `left = x − uzunlik` bo'lishi kerak.** `left = x` deb
  yozsak, shox tananing O'NG tomoniga chiziladi, `transform-origin: 100% 50%` esa
  bo'shliqdagi nuqtaga tushadi. Natijada hamma shox bir tomonda — narvon.
- **Burchak ishorasi:** `transform-origin: 100% 50%` (chap shox) uchun yuqoriga
  ko'tarilish **musbat** burchak; `0% 50%` (o'ng shox) uchun **manfiy**. Men teskarisini
  yozgandim, shuning uchun hamma shox osilib turardi.
Barglar bilan bu ko'rinmaydi — faqat qishda ochiladi. **Yalang'och holatni alohida
tekshiring.**

### Audio
22 akkordli garmoniya, 7 notali xalq kuyi mavzusi. Kuzda mavzu **yarim ton pastga**
siljiydi (`semi=-1`) — minorga og'ish. Qishda musiqa 0.44 ga tushadi va faqat
musiqa qutisining uch notasi qoladi. Bahor qaytganda **qushlar qaytadi** —
eng kuchli audio lahza. `k = 3.4`, `data-volume = 1.0` →
**−14.0 LUFS / peak −1.0 dBFS / LRA 8.0**. `sfx.py`: 101 cue, 12 lane.

---

## jim-iz — «Jim seriya» 9-qism «IZ» (2026-12-28, shanba uchun)

Birinchi marta BURILISHI bor jim qism. Qor tekisligi, u izlarni topadi, quvadi,
oxirida izlar o'ziniki ekanini tushunadi.

### Hikoya qurilishi
| Vaqt | Nima |
|---|---|
| 0–3.5 | Yolg'iz turadi. Shamol **qizil ro'molchasini uchiradi** — tomoshabin ko'radi, u ko'rmaydi |
| 3.5–6 | Izlarni ko'radi. Umid |
| 6–20 | Quvadi. Tezlashadi. Yuguradi |
| 20–27 | Qorda qizil narsa. Oladi. **O'z ro'molchasi** |
| 27.5–30 | Oyog'ini iz yoniga qo'yadi. Mos keladi |
| 30–34.5 | **TEPADAN KO'RINISH** — mukammal doira, ichida bitta nuqta |
| 34.5–42 | O'tiradi. Keyin turadi. Ro'molchani o'raydi |
| 42–46 | **Doiradan chiqadi.** Tepadan: doira va undan chiqib ketgan to'g'ri chiziq |

### Tomoshabin uchun ishora (ikkinchi ko'rishda)
Ikki tosh + qurigan buta **1200 px oraliqda uch marta** takrorlanadi. Ro'molcha ham
uch nusxada: 310, 1510, 2710 — ya'ni 520 (boshlanish) dan aynan ikki aylanish.
13-soniyada u yugurib o'z ro'molchasi yonidan o'tadi va sezmaydi. Geometriya
izchil: kim tekshirsa, to'g'ri chiqadi.

### Tepadan ko'rinish: zoom markazini qahramonga bog'lash
Birinchi urinishda `scale 3.9 → 1.0` ni doira markazi atrofida qildim —
**kadr butunlay bo'sh chiqdi**, chunki scale 2.5 da 400 px radius 1000 px ga
aylanadi va butun halqa kadrdan tashqarida qoladi.

To'g'risi: `transform-origin` ni **qahramonning halqadagi nuqtasiga** qo'yish va
`x/y` ni teskari siljitish:
```js
const KX = cos(KA)*RADI, KY = sin(KA)*RADI;
tl.set(TDW, { transformOrigin: KX+"px "+KY+"px", scale: 2.55, x: -KX, y: -KY+20 });
tl.to(TDW, { scale: 1.0, x: 0, y: 0, duration: 3.30 });
```
Shunda qahramon butun zoom davomida kadr markazida qoladi, halqa esa uning
atrofida ochiladi. Boshida egri chiziq, oxirida to'liq doira.

### Kadr to'ldirish
Birinchi versiyada `s = 0.78`, `cy = 1400` edi — **kadrning pastki 45% i bo'sh qor**.
Qoida: yon ko'rinishli sahnada yer chizig'i kadrning **70–75%** ida bo'lsin.
`cy = GY - 400`, `s = 1.00` shuni beradi. Personaj kadr balandligining 33% ini egallaydi.

### Musiqa: mavzuning o'zi doira
`MOTIF = A C D F D A` — ko'tariladi va **boshlangan notasiga qaytadi**. Butun film
davomida shu qaytish takrorlanadi. Oxirida, u doiradan chiqqanda, `FINAL = A C D F G A'`
— qaytmaydi, yuqoriga ketadi. Hikoyaning butun ma'nosi shu ikki notada.
`k = 3.2`, `data-volume = 1.0` → **−13.1 LUFS / peak −1.1 dBFS / LRA 7.3**.
`sfx.py`: 118 cue, 9 lane. Qadamlar tezligi hikoya bilan birga o'zgaradi:
0.27 → 0.205 → 0.168 s oralig'ida.
