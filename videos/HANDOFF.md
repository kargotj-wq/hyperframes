# HANDOFF — video loyihalari holati

Bu fayl ishni boshqa agent (yoki odam) davom ettirishi uchun yozilgan. Branch: `claude/pensive-shannon-5cqn6z`.
Foydalanuvchi o'zbek tilida (kirill va lotin aralash) yozadi — javoblar o'zbekcha, foydalanuvchi yozuviga mos.

## SERIAL QOIDALARI (foydalanuvchi talabi, 2026-12-17 dan boshlab — BUZILMAYDI)
Har kun yangi video chiqadi. Bugundan boshlab:
1. **Personajlar o'zgarmaydi.** Hech qachon qayta dizayn qilinmaydi. Dizayn manbasi — CSS kodning o'zi, uni nusxalang:
   - **Alex** (bosh qahramon, «13-уй сири»dagi hikoyachi ham u): ko'k hoodie (kapyushon, cho'ntak, ikki oq ip), qora tikanli soch, qora shim, oq krossovka. CSS: `videos/house13/compositions/scene.html` (`.fig`, `heroHTML`) yoki `videos/portal/compositions/scene.html` (`#alex`).
   - **Max**: qizil kepka (oq nuqtali, jigarrang soyabon), qizil kurtka (oq zip), to'q shim. CSS: `videos/portal/compositions/scene.html` (`#max`).
   - **Shadow**: qora kapyushon, yuz o'rniga bo'shliq, yorqin binafsha ko'zlar, qora plash. CSS: portal `#shadow`.
   - **Bot**: kichik uchuvchi oltin-oq robot, ko'k yonuvchi ko'zlar, antenna. CSS: portal `#bot`.
   - Uslub: blokli 2D (Roblox ilhomi), plastik yaltiroqlik (`::before` gradient), yerdagi soya, «stud» tekstura, oldingi reja siluetlari, kinematik yorug'lik. Hech qachon 3D/foto-realizm emas.
2. **Ovoz o'zgarmaydi:** hikoyachi — AnyToSpeech Gemini **«Fenrir»**, `uz-UZ`, `vibe`: hushed/tense storyteller. Boshqa ovoz sinab ko'rilmaydi (foydalanuvchi tanlagan).
3. **Videolar uzluksiz bog'lanadi (serial).** Har yangi video oldingi video cliffhangeridan boshlanadi (yoki unga aniq ishora qiladi) va o'zi ham cliffhanger bilan tugaydi. Davomiylik tartibi hozircha:
   - «Faqat bittasi qoladi» (arena, mustaqil), «Portal» 1-ep (Alex, Max, Shadow, Bot; Shadow Alexga ishora qiladi, qora ekran, binafsha ko'zlar), «13-уй сири» 1-qism (Alex 13-uy yerto'lasiga tushadi, lyuk yopiladi, **ikki qizil ko'z**).
   - Keyingi video: «13-уй сири» 2-qismi bo'lishi kerak — qizil ko'zlar nima ekanini ochadi (qora ekrandan davom). Agar foydalanuvchi boshqacha demasa shunday qiling.
   - Har videoda kimdir/nimadir avvalgisiga ulanadi (masalan Bot yoki Shadow cameo) — bu «umumiy olam» (shared universe) tuyg'usini beradi.
4. Har video oxirida: keyingi qism uchun **obuna bo'ling** CTA (yozuv + ovoz) — yuqoridagi qoida bilan birga.
5. Har videodan keyin shu faylni yangilang: nima bo'ldi, qaysi cliffhanger, keyingi qism nimadan boshlanadi.

## Umumiy qoidalar

- Barcha loyihalar HyperFrames (HTML → video). Avval `skills/hyperframes/SKILL.md` va loyiha ichidagi `CLAUDE.md`/`AGENTS.md` ni o'qing.
- CLI: `node /home/user/hyperframes/skills/hyperframes/scripts/plugin-cli.mjs <buyruq>` (v0.10.46).
  - `check --json` — lint + brauzer tekshiruvi (xatosiz o'tishi shart). Hisobot: `.hyperframes/artifacts/checks/*.json` (eng yangisini **mtime** bo'yicha oling, nomi bo'yicha emas).
  - `snapshot --at 1,5,10 -o DIR` — kadrlarni PNG qilib ko'rish.
  - `render -o renders/NOM.mp4 --skill=hyperframes` — render (Portal ~3,7 daqiqa).
- Kompozitsiya qoidalari: har kompozitsiyaga bitta pauzadagi GSAP timeline `window.__timelines[id]`; `Date.now()`/`Math.random()` yo'q (seeded `rnd()` ishlating); GSAP faqat transform/opacity; bir xil elementda bir vaqtda ikki yozuvchi tween bo'lmasin (nisbiy `"+=…"` qiymatlar lint xatosi beradi).
- Git: `videos/` gitignore'da → `git add -f`. Commit xabari oxirida attributsiya qatorlari. PR faqat so'ralsa.
- **Hech qachon** `git add` qilmang: `packages/producer/tests/style-4-prod/output/compiled.html` va `style-7-prod/output/compiled.html`. Bular Git LFS fayllari; bu muhitda `smudge --skip` tufayli "o'zgargan" ko'rinadi, aslida mazmuni HEAD bilan bir xil. Stop-hook shu sababli ogohlantiradi — bu soxta signal.
- Sirlar (API kalitlar) chatga yozilmaydi va commit qilinmaydi. Foydalanuvchining shaxsiy ovoz yozuvi commit qilinmagan (maxfiy).

## Loyihalar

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

## KEYINGI VIDEOLAR UCHUN DOIMIY QOIDALAR (foydalanuvchi talabi, 2026-12-17)
1. **Har bir gap ekranda yozuv (subtitr) bo'lib chiqsin** — hikoyachi aytgan har bir jumla ovoz bilan sinxron, o'qiladigan katta shriftda (xavfsiz zona y 288–1248, x 120–888; shrift `Montserrat 900`, kirill+lotin fayllar `videos/house13/assets/fonts/`).
2. **Oxirida «Keyingi qismini ko'rmoqchi bo'lsangiz menga obuna bo'ling» yozuvi chiqsin va shu reklama matni ovozda ham o'qilsin** (Fenrir, `uz-UZ`). Obuna tugmasi/CTA kartasi ekranda ko'rinsin.
3. Bu 45 s ichiga sig'ishi kerak: hikoyani ~36–38 s ga qisqartiring, oxirgi ~6–8 s CTA uchun.
4. Ertangi video — yangi hikoya (davomi emas, agar foydalanuvchi boshqacha demasa); skriptni avval foydalanuvchiga ko'rsating.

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



## YANGI DOIMIY QOIDA (19-dekabr 2026): subtitrlar Lotin yozuvida
- Foydalanuvchi talabi: bundan keyingi barcha videolarda ekrandagi subtitrlar (har bir gapirilgan gap) **o‘zbek Lotin** yozuvida bo‘lsin; Kirill yozish shart emas.
- Amalda: `scripts/make-timings.py` dagi `CAPS` ro‘yxatiga TTS matnining o‘zi (Lotin) yoziladi; CTA tugmasi/yozuvlari ham Lotinda («OBUNA BO‘LING», «OBUNA BO‘LDINGIZ ✓»). Tepa yozuv (`#badge`) foydalanuvchi qanday bersa shunday.
- Shrift: `H13 Display` (Montserrat 900) latin subseti `ʻ` (U+02BB) va `'` ni qamrab oladi; Kirill face'larini olib tashlash shart emas.
- Eski videolar (2–5-qism, koreys reklama) Kirill subtitrli, foydalanuvchi so‘ramaguncha qayta yasalmaydi.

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

## Qoida: «Claude'da video qilish» qo'llanmasi (foydalanuvchi PDF'i) — har bir yangi videoda amal qilinadi
Foydalanuvchi so'rov shabloni: `[skill] skill bilan. Video qil: [mavzu]. Matn: "[gap]". Uzunligi: [soniya]. Format: 9:16 (Reels) yoki 16:9. Uslub: [kino/neon/minimal]. Rang: [rang].`
1. **Savol-javob yo'q.** So'rov (mavzu/matn/uzunlik) birinchi xabarda kelsa, savol bermasdan darrov ishni boshlash; yetishmagan maydonga o'zim oqilona standart tanlayman va oxirida aytaman.
2. **Qisqa video:** foydalanuvchi uzunlik aytmasa 10–15 soniya (qo'llanma tavsiyasi). Aniq uzunlik aytilsa — shuni bajarish.
3. **Format:** standart 9:16 (Reels/TikTok/Shorts); 16:9 faqat so'ralsa (YouTube).
4. **Tahrir oson:** «matnni kattaroq qil / tezroq qil / rangni o'zgartir» kabi so'rovlarda faqat o'sha joyni o'zgartirib qayta render qilish.
5. **Shablon saqlanadi:** yaxshi chiqqan uslub/rang loyihada saqlanadi, keyingi videoda faqat matn almashadi.
6. Natija: tayyor mp4 (`SendUserFile`) + Instagram hashtaglari.
Eslatma: avvalgi doimiy qoidalar kuchda — lotin subtitrlar, bitta bepul ovoz, oxirida obuna CTA, qahramonlar o'zgarmaydi. Qo'llanmadagi skill nomlari (cinematic-html-video, pro-video-montage, ghost-editor) bu muhitda yo'q; ularning o'rniga HyperFrames ishlatiladi.

## Qoida: «Claude Code'ga skill o'rnatish (GitHub orqali)» qo'llanmasi (foydalanuvchi PDF'i)
Foydalanuvchi GitHub'dagi skill'ni o'rnatishni so'rasa, shu tartibda ishlayman:
1. Repozitoriydan kerakli skill papkasini topish; ichida **SKILL.md** borligini tekshirish.
2. `git clone https://github.com/OWNER/REPO.git` — vaqtincha alohida bo'sh papkaga (loyiha ichiga emas).
3. Skill papkasini `~/.claude/skills/<skill-nomi>/` ga nusxalash (Windows: `%USERPROFILE%\.claude\skills\`), natija `.claude/skills/<nom>/SKILL.md` bo'lishi kerak; papkalar ichma-ich takrorlanmasin.
4. Tekshirish: `/skills` ro'yxatida ko'rinishi (ko'rinmasa — Claude Code'ni qayta ochish; SKILL.md nomi aynan shunday va to'g'ri joyda ekanini ko'rish).
5. **Xavfsizlik (majburiy):** o'rnatishdan oldin SKILL.md va barcha qo'shimcha skriptlarni o'qib chiqaman; tushunarsiz buyruqlarni ishga tushirmayman; maxfiy API kalitlarni begona fayllarga kiritmayman.
Eslatma: bulutli sessiyadagi konteyner vaqtinchalik — o'rnatilgan skill sessiya tugagach saqlanmaydi; foydalanuvchining shaxsiy kompyuteriga o'rnatish uchun yuqoridagi Windows buyruqlari (PowerShell) beriladi. Loyiha ichida esa `CLAUDE.md` dagi `npx hyperframes skills update` tartibiga amal qilinadi.

## Skill: SODDA MOTION (foydalanuvchi yuborgan sodda-motion.md paketi)
- Paket tekshirildi (SKILL.md, 6 ta reference, `scripts/sodda.mjs` — ffmpeg/ffprobe va `npx hyperframes` ni chaqiradi; tarmoqqa chiqish, kalit/parol o'qish yo'q) va `~/.claude/skills/sodda-motion/` ga o'rnatildi (sessiya konteyneri vaqtinchalik; yangi sessiyada fayl qayta yuborilsa, shu tartibda o'rnatiladi).
- Ishlatish: `node ~/.claude/skills/sodda-motion/scripts/sodda.mjs passport|speech|doctor ...` — video tahlili (format, pauzalar, loudness, kadrlar varaqlari), nutq→matn (uz/ru/en), montaj/subtitr/tekshiruv tartibi. Foydalanuvchi videosini montaj/tahlil/subtitr so'rasa shu skill bo'yicha ishlanadi.
- `setup` (HyperFrames skill nusxalari, ~0.5 GB nutq modeli) bajarilmadi: bu repoda HyperFrames skill'lari allaqachon bor; nutqni tanish kerak bo'lsa o'zi o'rnatiladi.

## O'rganilgan qo'llanmalar (foydalanuvchi yuborgan 4 ta fayl) va ulardan olingan qoidalar
1. **SHOX MOTION skill (SHOX-TelefonMOTION-SKILL.md)** — telefon uchun motion-dizayn yo'riqnomasi. O'rnatilmadi (chat-yo'naltirilgan, bizda HyperFrames bor). Qabul qilingan: ijodiy konsepsiya (hook 1–3 s, bitta vizual g'oya, aniq CTA), «bajar, maslahat bilan cheklanma», **halol yetkazish** (faylni haqiqatan yaratmasdan «yaratdim» demaslik), subtitrlar telefonda o'qiladigan, 9:16 standart, so'ralmasa ortiqcha savol yo'q.
2. **Tel-multic-skill.md** — Roblox/anime/Minecraft/pixel multfilm → MP4. O'rnatilmadi. Bizda allaqachon kuchliroq quvur bor (HyperFrames). Undan faqat: original qahramonlar (mualliflik huquqi), qahramon doimiyligi, harakat tekshiruvi (bo'sh kadr/yaltirash yo'q), yakuniy faylni haqiqatan tekshirish. Uning «jim video, 16:9, 30 s» standartlari bizning doimiy qoidalarimizga (ovozli, lotin subtitr, 9:16, CTA) yo'l beradi.
3. **«Instagram'imni Claude'ga ulamoqchiman» PDF (6-dars)** — Windsor.ai connector orqali Instagram Insights ulash. Bu sessiyada Windsor connector yo'q; ulanishni foydalanuvchining o'zi Claude ilovasida (Customize → Connectors) bajaradi, parolni chatga yozmaydi. Ulangach tahlil/izoh-javob tayyorlanadi, lekin hech narsa foydalanuvchi tasdig'isiz nashr qilinmaydi/yuborilmaydi.
4. **«Claude bilan Instagramni rivojlantirish» (premium)** — kontent promptlari. Qabul qilingan: ssenariy tuzilishi HOOK → MUAMMO → QIZIQISH → YECHIM → CTA; hook usullari (xato, savol, kutilmagan fikr, qarama-qarshilik); yolg'on va'da/clickbait yo'q; **topshirishdan oldin o'z ishini tomoshabin sifatida tanqid qilib tuzatish**; natijani o'lchash (qamrov, tomosha vaqti, saqlash, ulashish, obuna); 15/30/45 s variantlar; 30 kunlik reja so'ralsa Hook+ssenariy+CTA bilan. Eslatma: Claude obunachini o'zi ko'paytirmaydi.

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

## YANGI QOIDA (foydalanuvchidan, 20-dekabr): videolar oxirida «obuna bo'ling / layk bosing» chaqirig'i KERAK EMAS
- Bundan keyingi videolarda CTA sahnasi (obuna tugmasi, kursor, qo'ng'iroqcha, «KEYINGI QISM TEZDA!») va ovozli «obuna bo'ling» gapi qo'shilmaydi. Video kuchli yakuniy gap/tasvir bilan tugaydi.
- Eski qoida (har videoda CTA) bekor qilingan. Faqat foydalanuvchi alohida so'rasa qaytariladi. Tayyor loyihalardagi CTA qismi (`__CTAV__`, `#stCTA`) shablondan olib tashlanadi.
- `videos/CLAUDE-CHATGA-TASHLASH-UCHUN.md` ham yangilandi.

---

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
