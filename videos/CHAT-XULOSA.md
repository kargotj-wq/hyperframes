# Chat xulosasi — «13-уй сири» seriali va boshqa videolar (HyperFrames)

Bu fayl boshqa chatga tashlash uchun. U yerdagi Claude shu loyiha haqida bilib olishi kerak.

## 1. Asosiy ish
Foydalanuvchi har kuni qisqa vertikal (9:16, 1080×1920) animatsion serial yasatadi: **«13-уй сири»**. Har kuni Kirill yozuvida ssenariy jadvalini tashlaydi (vaqt / ekrandagi harakat / ovoz matni). Men uni HyperFrames'da (HTML → video) yasayman, tekshiraman, render qilaman, `SendUserFile` bilan yuboraman, git'ga commit/push qilaman va `videos/HANDOFF.md` ni yangilayman. Keyin foydalanuvchi odatda YouTube/Instagram sarlavha, tavsif va heshtag so‘raydi.

Foydalanuvchi o‘zbek tilida yozadi (Kirill, Lotin, ba’zan inglizcha aralash). **Javobni uning oxirgi xabari yozuvida bering** (Kirill yozsa Kirillda, Lotin yozsa Lotinda).

## 2. DOIMIY QOIDALAR (har videoda)
1. Aytilgan har bir gap ekranda subtitr bo‘lib ham chiqadi.
   **YANGI (19-dekabrdan): subtitrlar LOTIN yozuvida bo‘lsin (o‘zbek Lotin), Kirill emas.** Subtitr matni TTS matni bilan bir xil Lotin matn. Apostrof uchun `'` yoki `ʻ` ishlating (Montserrat latin subsetida bor). CTA yozuvlari ham Lotinda: «OBUNA BO‘LING» / «OBUNA BO‘LDINGIZ ✓». Foydalanuvchi o‘zi bergan tepa yozuv (`#badge`) qanday kelsa, shunday qoladi.
2. Har video oxirida yozma + ovozli reklama: «Keyingi qismini ko‘rmoqchi bo‘lsangiz, menga obuna bo‘ling!». CTA sahnasida «ОБУНА БЎЛИНГ» tugmasi, kursor bosadi, «ОБУНА БЎЛДИНГИЗ ✓» ga aylanadi, qo‘ng‘iroqcha va yakuniy yozuv bor.
3. Personajlar o‘zgarmaydi: Ойбек/Alex (ko‘k hoodie, qora tikanli soch), Max (qizil kepka va kurtka), Shadow (qora kapyushon, binafsha ko‘z), Bot (oltin-oq robot), niqobli xaker (qora niqob, yashil nurli ko‘z yo‘li, to‘q kulrang hoodie, yashil chiziqlar, «</>» belgisi; Shadow emas).
4. Ovoz o‘zgarmaydi: AnyToSpeech Gemini **«Fenrir»**, `uz-UZ`.
5. Videolar serial sifatida uzluksiz bog‘lanadi (har biri oldingi cliffhanger'dan boshlanadi).
6. Uslub: «professional Roblox animatsiya», blokli 2D, plastik yaltiroqlik, yer soyalari, kinematografik yorug‘lik. 3D yoki fotorealizm emas.
7. Ekranning tepasida kun yorlig‘i (`#badge`), masalan «13-УЙ СИРИ | ФИНАЛ».

## 3. Tayyor qismlar (branch `claude/pensive-shannon-5cqn6z`, hammasi push qilingan)
- 2-qism (`videos/house13-p2`), qahramon nomi Ойбек.
- 3-qism (`house13-p3`), niqobli xaker tanishtirildi.
- 4-qism / 4-КУН «Бўм-бўш шаҳар» (`house13-p4`), 52.8 s.
- **5-qism / ФИНАЛ «Ҳақиқат»** (`house13-p5`), 49.5 s, −12.4 LUFS. Syujet: seyf nuri so‘nadi, ichida yashil tugma va ekran, xaker ekranda kuladi va hammasi shaharni qutqarish uchun sinov bo‘lganini aytadi, Ойбек yashil tugmani bosadi, osmon ko‘k bo‘ladi, odamlar va mashinalar qaytadi, bankdan chiqadi, telefonga «2-СИНОВ БОШЛАНДИ» xabari keladi, oxirida uzoqda 13-uy ko‘rinadi, CTA «2-МАВСУМ ТЕЗДА!». 2-mavsum uchun ochiq ilgak.
- **Final afishasi** `videos/house13-p5/poster/afisha-13-uy-siri-final.png` (+ `afisha.html`).
- **Koreys tili reklama-skiti** (`videos/koreys-tili`), mustaqil, serialdan tashqari. Foydalanuvchi yuborgan namuna video (3D blokli, qizil beanie'li bola, «hamma ingliz tilini o‘rganadi, men koreys tilini») ssenariysi bizning Ойбек va Maks bilan qayta yasaldi. 25.6 s, −13.8 LUFS. Haqiqiy «TOPIK GRAND» brendi ISHLATILMADI, neytral «КОРЕЙС ТИЛИ КУРСИ» lavhasi qo‘yildi. Foydalanuvchi o‘z brendini aytsa almashtiriladi.
- Hammasi uchun heshtag/sarlavha/tavsif variantlari berilgan. Final uchun Lotin va Kirill tavsiflari yozilgan.

## 4. Texnik ish tartibi
- **CLI:** `node /home/user/hyperframes/skills/hyperframes/scripts/plugin-cli.mjs <cmd>` — `check --json`, `snapshot --at t1,t2 -o DIR`, `render -o renders/NAME.mp4 --skill=hyperframes`. Check hisobotlari `.hyperframes/artifacts/checks/*.json` (eng yangisini mtime bo‘yicha oling; kategoriyalar: lint, runtime, layout, motion, contrast, craft, audio).
- **Loyiha tuzilishi:** `scripts/make-timings.py` (ffprobe uzunliklar + Kirill subtitr bo‘laklari → `timings.json`), `scripts/make-audio.py` (numpy/scipy bilan musiqa va SFX), `scripts/build.py` (`scene.tpl.html` → `compositions/scene.html` + `index.html`), `assets/voice/sNN.mp3`.
- **TTS:** `mcp__AnyToSpeech_MCP__speech_synthesize`, `voice:"Fenrir"`, `language:"uz-UZ"`, mood teglari qavs ichida, TTS matni Lotin, subtitr Kirill. Fayllar `https://anytospeech.com/uploads/<fayl>.mp3` dan curl bilan.
- **Qoidalar:** bitta pauza qilingan GSAP timeline `window.__timelines[id]`; `Math.random` yo‘q (mulberry32); qatlam xossalarini animatsiya qilmang; bir elementning bir xossasida tweenlar ustma-ust tushmasin; ustma-ust SFX uchun alohida track; SFX davomiyligi wav uzunligidan oshmasin; subtitr xavfsiz zonada (`.cap` top 352, 768 px), badge qora kapsula.
- **Render:** ~1–4 daqiqa. Ovoz nazorati: `ffmpeg -i X.mp4 -af ebur128=peak=true -f null -` (maqsad −12.5…−14.5 LUFS, pik ≈ −1 dBFS).
- **Git:** `videos/` .gitignore'da, shuning uchun `git add -f`. Renderlar commit qilinmaydi. Ikkita LFS fayl `packages/producer/tests/style-{4,7}-prod/output/compiled.html` ga tegilmaydi (assume-unchanged). Commit oxiri: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` va `Claude-Session: https://claude.ai/code/session_01Dob7xLHDLvRDrN1TPrVGo3`. Push: `git push -u origin claude/pensive-shannon-5cqn6z`. Foydalanuvchi so‘ramaguncha PR ochilmaydi.

## 5. Maxfiylik va cheklovlar
- API kalitlar chatga yozilmaydi va commit qilinmaydi. Foydalanuvchi shaxsiy ma’lumotlari (email va h.k.) tashqi servislarga yuborilmaydi.
- Foydalanuvchining shaxsiy ovoz yozuvi commit qilinmagan.
- Haqiqiy brend/logotiplar (masalan TOPIK GRAND) ruxsatsiz ishlatilmaydi.

## 6. Ochiq masalalar / keyingi qadamlar
- Serial finali tugadi, 2-mavsum «2-СИНОВ БОШЛАНДИ» ilgagi bilan ochiq. Foydalanuvchi davom etishni so‘rasa, 2-mavsum 1-qismi shu ilgakdan boshlanadi.
- Koreys reklamasi uchun foydalanuvchi brend nomi/logotipini bersa, `scene.tpl.html` dagi `sg` blokini almashtirish kerak.
- Foydalanuvchining oxirgi xabarlari: final uchun «afisha / opisaniya (tavsif) / heshtag» so‘rovi. Hammasi bajarilgan.
