# PROGRESS

## Done (2026-10-26)
- Reviewed the two AI drafts (moved to `00_admin/source_ai_drafts/`); critique in `00_admin/course_review.md`.
- Architecture: 9 phases (0–8), 38 modules + CMA (C01–C06) and R (R01–R08) tracks; `00_admin/syllabus.md`.
- Full folder skeleton; every unwritten module has a placeholder README.
- Admin docs: README, syllabus, assessment, Persian style guide, glossary, module template.
- Phase 1: M01 and M02 fully written (lesson, references, videos, exercises, solutions).
- Synthetic data for phase 1: `data/phase1/screening_sample.csv` (kappa = 0.677), `extraction_reports.md`, `rob_judgements.csv`.

## Next steps
- On user request only: write P1-M03 … M08 (planned R code: rentrez, irr, PRISMA2020, synthesisr, estmeansd, robvis — all tested installable).
- `tools/check_links.sh` to recheck links (run from Iran for YouTube).
- Optional: `_quarto.yml` to render the repo as an RTL Persian book.

## Bugs / open issues
- YouTube links unverifiable from this server (marked 🔎).
- pedro.org.au video page timed out from server.

## Update (2026-11-15)
- Added P1-M03 as a Persian self-study module: lesson, references, verified resource pages, protocol workbook, exercises, and explained solutions.
- Added protocol-planning companions in the central CMA 4 and R tracks; no statistical computation is required for this module.
- Crossref verified the two PRISMA-P DOIs. Video landing pages checked; playback not verified.
- Added a portable copy of the author's newer writing/teaching style, which takes precedence over conflicting older conventions.
- Confirmed scope: all four core areas taught fully over time; self-study; undergraduate through specialist audience; Iran and international burden examples.
- Existing M01–M02 still need revision to the new style. Other modules and software tutorials remain unfinished.
- GitHub target: https://github.com/raminabiri/Advanced_research_Methodology ; Streamlit dashboard deferred.

## Tool workshops and resource migration (2026-11-15)
- Added 21 real-paper tool examples across 12 workshops, each with a filled selected-row teaching table, exercise and explained answer. These are not complete official assessments or final ratings.
- Added tool map and machine-readable coverage/source metadata for future Streamlit integration. Core unwritten lessons remain unwritten.
- Clarified QUADAS-3, draft status of ROBINS-I V2, PRESS/PRISMA-S, SWiM and PRISMA-ScR placement.
- Added complementary scoping/qualitative pathway deliverables to the syllabus.
- Deleted 8 separate references/videos files (including template files) after migrating existing content into lesson endings; updated navigation and templates.

## Local structure update — writing paused at user request
- Embedded seven online-tool modules: Rayyan, Covidence, TERA, RevMan, Meta-Mar, MetaInsight, GRADEpro.
- Added detailed plans for M39 MASEM and M40 power/precision planning.
- Expanded M31 network and M34 Bayesian plans to cover a complete real-data workflow.
- These are scaffolds and curricula, not completed lessons, exercises, official filled forms or executed online sessions.
- Updated syllabus and navigation. User explicitly prohibits commit/push for this update and requests a stop after embedding, until they ask to continue.

## Two-module local completion — M09 and M10
- Completed the two requested modules: effect measures and fixed/random-effects models; expanded explanation, worked real BCG examples, standalone exercises and explained answers.
- Added separate central CMA and R practical guides, exercises and answers for each module.
- Executed both R scripts with R 4.6.1 and metafor 5.2.1; checked per-study logRR/variance against manual formulas and FE pooling/weight totals against definitions.
- Stored real-data derived reference tables and environment information under data/phase2.
- CMA guides are written; CMA GUI execution and video playback were not verified.
- No commit or push. Stop after reporting these two modules; await further user direction.

## Publication authorized
- User requested commit and push of pending course work. This supersedes the earlier temporary publication prohibition.
- Publication includes M09/M10 (phase 2), central CMA/R companions, prior local phase 0/1 lessons and the explicitly planned online/advanced module structure.
- No further lesson writing is authorized by the publication-only request.

## Local completion through phase 4
- Wrote remaining M11–M17, all C01–C06 and R01–R08, each with worked examples, exercises, explained solutions and resources at the lesson end.
- Added four real metadat datasets with provenance. Added six written online companions (Rayyan, Covidence, TERA, RevMan, Meta-Mar, GRADEpro); MetaInsight remains phase 7 planned.
- Executed all eight R lessons in clean processes; checked package agreement, rare-event accounting, multivariate structure and CI/PI interpretation. Added and executed permutation/Peters analyses.
- Rendered Persian Quarto HTML with official CLI 1.11.9. Kept expected scientific/package warnings documented.
- Wrote validation reports and dashboard-ready module metadata. CMA GUI, online-account execution, independent expert review and video playback are not claimed.
- Current work is local; no commit/push in this writing turn. Stop at phase 4; no further phase drafting.


## ادامهٔ نگارش پس از فاز۴ — 2026-11-15

با درخواست «ادامه بده»، نسخهٔ نخست فازهای۵تا۸ نوشته شد: ۵ماژول آمبرلا،۷ماژول بار بیماری،۸ماژول روش پیشرفته و۳ماژول پروژهٔ نهایی. در مجموع۵۶ماژول اصلی درس، تمرین و پاسخ دارند؛ هفتمین ابزار برخط MetaInsight نیز نوشته شد.

۱۳کد اصلی تازه از Rscriptهای جداگانه اجرا شدند. داده‌های واقعی Dementia، Senn، دوز–پاسخ و ماتریس‌های Becker09 همراه منشأ افزوده شدند. سناریوهای DALY/PAF/روند/تجزیه،IPD و توان برچسب ساختگی دارند. همهٔ منابع و آموزش دیداری در پایان درس‌اند.

مدل اسپلاین اولیه همگرا نشد؛ مثال نهایی با یک گره اجرا شد و آزمون درست غیرخطی بودن افزوده شد. مدل اصلی MASEM اشباع بود؛ محدودیت تفسیر و مدل محدودتر افزوده شد. فایل brms افزوده اجرا نشده است؛ رابط‌های CMA/ابزارهای برخط و دانلود GBD تأیید نشده‌اند. بازبینی علمی جداگانه همچنان انجام نشده است.

این نوبت محلی است و کامیت/پوش انجام نشد. داشبورد Streamlit ساخته نشده است. مسیرهای مکمل مرور حیطه‌ای و سنتز کیفی همچنان توسعهٔ جداگانه‌اند. گزارش: `00_admin/specialist_validation.md`.


## درخواست انتشار — 2026-11-15

کاربر کامیت و پوش همهٔ تغییرات آماده تا پایان فاز۸ را درخواست کرد. بررسی ساختار، پیوندها و هش کدهای اجراشده موفق بود. انتشار بر پایهٔ شاخهٔ main مخزن raminabiri/Advanced_research_Methodology انجام می‌شود؛ تاریخچهٔ GitHub مرجع شناسهٔ کامیت است.


## نمونهٔ بازنویسی اجرایی M01 — 2026-11-15

کاربر پس از نقد کمبود عمق، نوشتن و انتشار یک درس نمونه از ابتدای مرور نظام‌مند را تأیید کرد. M01 بازنویسی شد: درس گام‌به‌گام، پروندهٔ ورزش/افسردگی با سه مرور واقعی و ثبت اجرای PubMed، جدول و یادداشت تصمیم پرشده، کاربرگ، تمرین مستقل ویتامین D با پاسخ پرشده و چهار لینک مستقیم YouTube. خروجی خام جست‌وجو و ستون‌های شاهد از سناریوی آموزشی جدا هستند.

این تنها نمونهٔ بازنویسی است؛ تأیید کفایت آموزشی کاربر دریافت نشده و بقیهٔ درس‌ها با این الگو بازنویسی نشده‌اند. شمار فایل‌ها و موفقیت بررسی ساختار جای ارزیابی عمق آموزش را نمی‌گیرند. منابع و فیلم‌ها در پایان lesson.md هستند.


## ادامهٔ بازنویسی — 2026-11-16

با درخواست «ببین کجای کاری و ادامه بده»، M02 از نقطهٔ توقف نمونهٔ M01 بازنویسی شد. درس بر پروندهٔ ورزش/افسردگی، تعریف عملیاتی، تفکیک ورود مطالعه از تحلیل و کنترل مشترک بنا شده است. معیارهای پرشده، قالب خالی و نقشهٔ مقایسه‌ها در data/systematic_review_case/m02_question افزوده شدند؛ تمرین‌های مرزی ساختگی و انتقال با پاسخ تشریحی نوشته شدند.

راهنمای رسمی Cochrane فصل ۳ و متن اصلی Blumenthal2007 خوانده و با نکات به‌کاررفته تطبیق داده شدند. منابع قبلی و محدودیت بررسی فیلم‌ها نگه داشته شدند. معیارهای نسخهٔ ۱ انتخاب آموزشی‌اند؛ مرور تازه یا ثبت پروتکل نیستند. این ادامه تأیید ضمنی کیفیت M01 نیست. کار محلی است؛ Git در این محیط قابل دسترسی نیست و انتشار تازه انجام نشده است. گام بعدی: بازبینی M03 با همین ورودی‌ها، سپس ادامهٔ مرحله‌به‌مرحلهٔ بازنویسی.


## بازنویسی فاز ۱ — 2026-11-16

درخواست تازه، ادامهٔ بازنویسی همهٔ فازها و اعلام پایان هر فاز است. فاز ۱ محلی بازنویسی شد: M03 پروندهٔ اصلی ورزش/افسردگی و پروتکل پرشده دارد؛ BCG پروندهٔ انتقال جداست. متن اصلی M04 تا M08 بازنویسی و آزمون انتقال با پاسخ تشریحی افزوده شد. کارگاه‌های مقالهٔ واقعی و منابع قبلی نگه داشته شدند. قالب تحویل و گزیدهٔ شاهد خطر سوگیری افزوده شد؛ رتبهٔ رسمی کامل ادعا نشده است.

بررسی ساختار و رد اجرای قبلی با check_course انجام می‌شود؛ این بررسی تأیید عمق آموزشی یا داوری علمی جداگانه نیست. وضعیت بازنویسی در 00_admin/rewrite_status.json از وجود نسخهٔ نخست جدا شده است. گام بعدی فاز ۲ است؛ فاز صفر نیز پیش از پایان کل کار بازبینی می‌شود. انتشار تازه انجام نشده است.


## بازنویسی فاز ۲ — 2026-11-16

نه ماژول M09 تا M17 بازبینی و بخش‌های اجرای فشرده با کارگاه محاسبه/تصمیم بازنویسی شدند. تمرین انتقال و پاسخ تشریحی اختصاصی هر درس افزوده شد؛ سناریوهای ساخته‌شده برچسب دارند. دادهٔ واقعی BCG و خروجی‌های موجود، با فرض‌ها و مقیاس‌های روشن به درس متصل‌اند. کدهای R تغییر نکردند؛ تأیید علمی جداگانه و اجرای رابط CMA ادعا نشده است. گام بعد مسیر CMA و سپس R است.


## بازنویسی فاز ۳ — 2026-11-16

شش ماژول مسیر CMA بازبینی و کار عملی آن‌ها با مراحل تصمیم و کنترل روشن بازنویسی شد. جدول رخداد/کل BCG از خام ساخته و قالب تنظیم‌ها افزوده شد؛ فایل اختصاصی CMA و اجرای رابط ساخته/ادعا نشده است. راهنمای رسمی بعضی صفحات با ابزار وب در دسترس نبود؛ نام و مکان گزینهٔ تأییدنشده اضافه نشد. مسیر R گام بعد است.


## بازنویسی فاز ۴ — 2026-11-16

هشت درس R با شرح خواندن کد واقعی، عیب‌یابی ورودی، مقیاس و نگاشت خروجی بازنویسی شدند. مثال‌های جداگانهٔ مرکزدهی، وارون‌سازی کران و ترتیب V روشن شد. تمرین و پاسخ انتقال برای هر درس افزوده شد. هیچ analysis.R، shared.R یا qmd تغییر نکرد؛ هش کدهای موجود و گزارش اجرای قبلی کنترل می‌شود و بازاجرای تازه ادعا نشده است. گام بعد فاز۵ است.


## بازنویسی فاز ۵ — 2026-11-16

پنج ماژول آمبرلا با حل مرحله‌ای هویت مرور/مطالعه، CCA و خواندن خروجی واقعی بازنویسی شدند؛ تمرین انتقال و پاسخ افزوده شد. کارگاه‌های مقالهٔ واقعی نگه داشته شدند. طبقه‌بندی آماری از GRADE و گزیدهٔ فرم از ارزیابی رسمی کامل جداست. کدهای اجراشده تغییر نکردند. گام بعد فاز۶ است.


## بازنویسی فاز ۶ — 2026-11-16

هفت ماژول بار بیماری با محاسبهٔ واحدمحور، تفاوت شمار/نرخ، انتشار نااطمینانی، PAF، استانداردسازی، روند و تفسیر ملی/استانی گسترش و بازنویسی شدند. تمرین انتقال و پاسخ مرحله‌ای افزوده شد. ورودی‌های عددی کارگاه همچنان ساختگی‌اند؛ دریافت GBD یا بازاجرای CODEm/DisMod-MR ادعا نشده است. گام بعد فاز۷ است.


## بازنویسی فاز ۷ — 2026-11-16

هشت ماژول تخصصی با حل عددی و پیوند به کد/خروجی واقعی بازنویسی و تمرین انتقال با پاسخ افزوده شدند. حساسیت/ویژگی ازPPV،رتبه شبکه ازقطعیت،قیددرست اسپلاین،کوواریانس،پیشین/پسین،سطح فرد،مدل اشباع وMCSE روشن شدند. کدها تغییر نکردند؛brms اجرا نشده است. گام بعد پروژهٔنهایی و سپس بازبینی پیش‌نیازها وکارگاه‌های برخط است.


## بازنویسی فاز ۸ — 2026-11-16

سه درس نگارش، ارائه/داوری و دفاع بازنویسی و تمرین انتقال افزوده شدند. نمونهٔ پروژهٔ پرشدهٔ BCG با جدول ادعا/مدرک و پاسخ داور ساختگی آماده است. قالب خالی برای پروژهٔ شخصی جداست. هیچ ارسال مقاله، داوری واقعی یا تأیید علمی کامل ادعا نشده است. بازبینی پیش‌نیازهای فازصفر وکارگاه‌های برخط درادامه انجام می‌شود.


## بازنویسی فاز ۰ — 2026-11-16

دو درس پیش‌نیاز با محاسبهٔ روشن چهارخانه، تمایز کمیت/مخرج/نااطمینانی و آزمون بازیابی پروژه بازنویسی شدند. تمرین انتقال و پاسخ افزوده شد؛ مسیر CMA به R وابسته نیست. این بازبینی برای پیوستگی با فازهای بعد انجام شد.


## بازنویسی فاز کارگاه‌های برخط — 2026-11-16

هفت کارگاه اختیاری با نگاشت ورودی، کنترل روش و مدرک تحویل بازبینی و تمرین انتقال/پاسخ افزوده شدند. نمونه‌های واقعی و دادهٔ کتابخانه حفظ شده‌اند. حساب‌ها و رابط‌ها اجرا نشده‌اند و نام/جای گزینه‌های تأییدنشده اضافه نشده است.


## پایان دور بازنویسی محلی — 2026-11-16

همهٔ فازهای صفر تا۸، ۵۶ ماژول اصلی و هفت کارگاه برخط در وضعیت بازنویسی محلی ثبت شدند. گزارش یکپارچه در 00_admin/rewrite_report.md است. کنترل‌های محاسبه و نگاشت و ساختار در outputs/validation/rewrite_2026-11-16/checks.json ثبت شده‌اند. بررسی کامل ساختار/پیوند محلی و هش کدهای قبلی با tools/check_course.py موفق بود. داوری علمی جداگانه، تأیید نهایی نویسنده، اجرای رابط‌های مستندنشده و انتشار تازه ادعا نشده است.


## آغاز بازبینی پایانی — 2026-11-16

پس از پرسش کاربر دربارهٔ انجام تأیید پایانی و آزمون رابط‌ها، بررسی داخلی آغاز شد. هشت کد در اجرای تازه و جدا موفق شدند؛ ثبت در outputs/validation/final_audit/initial_audit.json است. بسته‌های تخصصی متعدد در مسیر پیش‌فرض فعلی و Quarto درPATH موجود نیستند. هیچ رابط یا حسابی اجرا نشده و تأیید نهایی همهٔ محتوا اعلام نمی‌شود. گزارش‌های اجرای تاریخی دست‌نخورده‌اند.


## تکمیل فاز ۱ و روشن‌کردن پیش‌نیاز — 2026-12-01

در پی توضیح نویسنده، P0-M01 از درس مقدماتی آمار به فهرست و خودسنجی پیش‌نیازها تبدیل شد؛ یادگیرنده برای شروع لازم نیست مرور نظام‌مند را بداند و در این دوره هم درس آمار یا روش تحقیق دریافت نمی‌کند. پیش‌نیازهای محدود در [فهرست فاز ۱](phase1_sr_foundations/README.md) و [سرفصل](00_admin/syllabus.md) نوشته شدند.

دو مسیر انتخابی برای پرسش‌های متفاوت افزوده شدند: [P1-M09 مرور حیطه‌ای](phase1_sr_foundations/M09_scoping_review/README.md) و [P1-M10 سنتز شواهد کیفی](phase1_sr_foundations/M10_qualitative_evidence_synthesis/README.md). هرکدام درس، تمرین و پاسخ دارند و به CMA یا R نیاز ندارند. جدول نقشهٔ ابزارها و فرادادهٔ ۵۸ ماژول به‌روز شد؛ هر دو مسیر به‌عنوان نگارش محلی و بازبینی مستقلِ ناتمام علامت خورده‌اند.

شش DOI تازه با API کراس‌رف از نظر فراداده بررسی شدند و در data/continuation_sources.json ثبت شدند. صفحهٔ PRISMA-ScR با پاسخ موفق باز شد؛ صفحهٔ راهنمای JBI در محیط پاسخ ۴۰۳ داد و صفحهٔ Cochrane کیفی در زمان وارسی پاسخ نداد. شناسهٔ ویدئوی تازه‌ای افزوده نشد. آزمون `python tools/check_course.py` برای ساختار و پیوندها اجرا شد؛ اجرای کد آماری یا رابط نرم‌افزار برای این دو روش لازم نیست.


## تکمیل و انتشار فاز ۲ — 2026-12-02

نه ماژول P2-M09 تا P2-M17 با درس، تمرین، پاسخ تشریحی و پیوند به مسیرهای مستقل CMA و R در مخزن منتشر شدند. سه DOI ارجاع‌شده در درس‌ها با Crossref تطبیق داده و در `data/continuation_sources.json` ثبت شدند.

پس از همگام‌سازی، `python tools/check_course.py` با موفقیت ۵۸ ماژول و پیوندهای محلی را بررسی کرد؛ ۱۳ اجرای تخصصی R و هشت مثال اجرایی نیز با شواهد ثبت‌شده هم‌خوان بودند. این کنترل‌ها جای داوری مستقل متخصص یا آزمون با یادگیرنده را نمی‌گیرند. رابط CMA و ابزارهای نیازمند حساب اجرا نشده‌اند.

[فهرست فاز ۲](phase2_meta_analysis_theory/README.md) · [گزارش بازنویسی](00_admin/rewrite_report.md)


## تکمیل و انتشار فاز ۳ — 2026-12-02

شش ماژول مسیر CMA، از راه‌اندازی و ورود داده تا پروژهٔ کامل، با درس، تمرین و پاسخ منتشر شدند. کار عملی جداگانهٔ M09 و M10 با درس‌های نظری پیوند دارد؛ مسیر CMA به مسیر R وابسته نیست.

کنترل عددی با محاسبهٔ دستی و بازتحلیل R انجام شده است؛ این نتیجه اجرای رابط CMA 4 را نشان نمی‌دهد. CMA در محیط تولید در دسترس نبود و مسیرهای رابط، مجوزها و فایل پروژهٔ اختصاصی آزمایش نشدند. بررسی کامل دوره پس از همگام‌سازی ۵۸ ماژول و پیوندها را با موفقیت وارسی کرد.

[فهرست فاز ۳](phase3_cma_track/README.md) · [دامنه و محدودیت اجرا](phase3_cma_track/VALIDATION.md)


## تکمیل و انتشار فاز ۴ — 2026-12-02

هشت ماژول مسیر R، از آماده‌سازی داده تا گزارش بازتولیدپذیر، با درس، تمرین و پاسخ منتشر شدند. اسکریپت‌های تحلیل تغییر نکردند و شواهد اجرای ثبت‌شده همچنان با هش‌ها هم‌خوان‌اند. تنظیم‌های راست‌چین در منبع Quarto هم منتشر شدند.

Quarto در محیط انتشار پیدا نشد؛ بنابراین رندر تازه انجام ندادم و گزارش HTML پیشین را نگه داشتم. بررسی `python tools/check_course.py` پس از همگام‌سازی موفق بود؛ داوری مستقل متخصص و آزمون با یادگیرنده همچنان انجام نشده‌اند.

[فهرست فاز ۴](phase4_r_track/README.md) · [گزارش اعتبارسنجی R](phase4_r_track/VALIDATION.md)
