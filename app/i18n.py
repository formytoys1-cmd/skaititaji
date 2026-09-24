"""Мультиязычность (i18n): LV / RU / EN.

Простой словарь переводов по ключам + помощник ``t(lang, key)``. Язык хранится
в cookie ``lang`` (по умолчанию — латышский). Названия типов счётчиков берутся
из полей модели (name_lv/ru/en) через ``meter_name``.
"""
from __future__ import annotations

LANGS = ["lv", "ru", "en"]
LANG_NAMES = {"lv": "LV", "ru": "RU", "en": "EN"}
DEFAULT_LANG = "lv"


def normalize_lang(value: str | None) -> str:
    v = (value or "").lower()[:2]
    return v if v in LANGS else DEFAULT_LANG


T: dict[str, dict[str, str]] = {
    # ---- Навигация / подвал ---------------------------------------------- #
    "nav.my_flat": {"lv": "Mans dzīvoklis", "ru": "Моя квартира", "en": "My flat"},
    "nav.management": {"lv": "Pārvalde", "ru": "Управление", "en": "Management"},
    "nav.admin": {"lv": "Admin", "ru": "Админ", "en": "Admin"},
    "nav.console": {"lv": "Konsole", "ru": "Консоль", "en": "Console"},
    "nav.logout": {"lv": "Iziet", "ru": "Выйти", "en": "Log out"},
    "nav.demo": {"lv": "Demo", "ru": "Демо", "en": "Demo"},
    "nav.login": {"lv": "Ieeja", "ru": "Вход", "en": "Log in"},
    "nav.help": {"lv": "Palīdzība", "ru": "Помощь", "en": "Help"},
    # ---- PWA / офлайн / установка ----------------------------------------- #
    "offline.title": {"lv": "Nav savienojuma", "ru": "Нет соединения",
                      "en": "You're offline"},
    "offline.body": {
        "lv": "Šķiet, ka interneta savienojums ir zudis. Pārbaudiet tīklu un mēģiniet vēlreiz.",
        "ru": "Похоже, пропало интернет-соединение. Проверьте сеть и попробуйте снова.",
        "en": "It looks like your internet connection is gone. Check your network and try again.",
    },
    "offline.retry": {"lv": "Mēģināt vēlreiz", "ru": "Повторить", "en": "Retry"},
    "offline.home": {"lv": "Uz sākumu", "ru": "На главную", "en": "Go home"},
    "pwa.install": {"lv": "Instalēt lietotni", "ru": "Установить приложение",
                    "en": "Install app"},
    "pwa.install_ios": {
        "lv": "Lai instalētu: nospiediet «Kopīgot» un «Pievienot sākuma ekrānam».",
        "ru": "Чтобы установить: нажмите «Поделиться», затем «На экран Домой».",
        "en": "To install: tap Share, then “Add to Home Screen”.",
    },
    "pwa.dismiss": {"lv": "Aizvērt", "ru": "Закрыть", "en": "Dismiss"},
    # ---- Страница «Поделиться» / QR -------------------------------------- #
    "share.nav": {"lv": "Kopīgot", "ru": "Поделиться", "en": "Share"},
    "share.title": {"lv": "Kopīgot piekļuvi", "ru": "Поделиться доступом",
                    "en": "Share access"},
    "share.subtitle": {
        "lv": "Noskenējiet QR ar telefonu, lai atvērtu vietni vai instalētu lietotni.",
        "ru": "Отсканируйте QR телефоном, чтобы открыть сайт или установить приложение.",
        "en": "Scan the QR with your phone to open the site or install the app.",
    },
    "share.qr_site": {"lv": "Vietne", "ru": "Сайт", "en": "Website"},
    "share.qr_site_hint": {
        "lv": "Atveriet skaitītāju nodošanas vietni.",
        "ru": "Открыть сайт подачи показаний счётчиков.",
        "en": "Open the meter-reading website.",
    },
    "share.qr_app": {"lv": "Lietotne telefonā", "ru": "Приложение на телефон",
                     "en": "Phone app"},
    "share.qr_app_hint": {
        "lv": "Instalējiet kā lietotni sākuma ekrānā (iOS/Android).",
        "ru": "Установите как приложение на домашний экран (iOS/Android).",
        "en": "Install as an app on your home screen (iOS/Android).",
    },
    "share.install_title": {"lv": "Kā instalēt lietotni",
                            "ru": "Как установить приложение",
                            "en": "How to install the app"},
    "share.install_ios": {
        "lv": "iPhone (Safari): pieskarieties «Kopīgot» → «Pievienot sākuma ekrānam».",
        "ru": "iPhone (Safari): нажмите «Поделиться» → «На экран Домой».",
        "en": "iPhone (Safari): tap Share → “Add to Home Screen”.",
    },
    "share.install_android": {
        "lv": "Android (Chrome): izvēlne → «Instalēt lietotni» (vai poga lapā).",
        "ru": "Android (Chrome): меню → «Установить приложение» (или кнопка на странице).",
        "en": "Android (Chrome): menu → “Install app” (or the button on the page).",
    },
    "share.copy": {"lv": "Kopēt saiti", "ru": "Копировать ссылку", "en": "Copy link"},
    "share.copied": {"lv": "Nokopēts!", "ru": "Скопировано!", "en": "Copied!"},
    "share.print": {"lv": "Drukāt", "ru": "Печать", "en": "Print"},
    "share.download_qr": {"lv": "Lejupielādēt QR", "ru": "Скачать QR",
                          "en": "Download QR"},
    "share.stores_soon": {
        "lv": "App Store un Google Play versijas top — pagaidām instalējiet kā PWA.",
        "ru": "Версии для App Store и Google Play готовятся — пока установите как PWA.",
        "en": "App Store and Google Play versions are coming — install as a PWA for now.",
    },
    "footer.copy": {
        "lv": "© Skaitītāji — demo. Integrācija: Visma Horizon REST API.",
        "ru": "© Skaitītāji — демо. Интеграция: Visma Horizon REST API.",
        "en": "© Skaitītāji — demo. Integration: Visma Horizon REST API.",
    },
    "footer.tagline": {
        "lv": "Skaitītāju rādījumu nodošanas platforma",
        "ru": "Платформа подачи показаний счётчиков",
        "en": "Meter reading submission platform",
    },
    # ---- Лендинг --------------------------------------------------------- #
    "landing.eyebrow": {
        "lv": "Ūdens · Siltums · Enerģija",
        "ru": "Вода · Тепло · Энергия",
        "en": "Water · Heat · Energy",
    },
    "landing.title": {
        "lv": "Skaitītāju rādījumu nodošana — ērti, ātri, caurspīdīgi",
        "ru": "Подача показаний счётчиков — удобно, быстро, прозрачно",
        "en": "Submit meter readings — easy, fast, transparent",
    },
    "landing.desc": {
        "lv": "Platforma dzīvokļu īpašniekiem un apsaimniekotājiem. Nododiet aukstā un "
              "karstā ūdens rādījumus dažās sekundēs. Viegli pievienojami jauni "
              "skaitītāju tipi un jebkura organizācija. Integrācija ar Visma Horizon.",
        "ru": "Платформа для жильцов и управляющих. Подавайте показания холодной и "
              "горячей воды за секунды. Легко добавляются новые типы счётчиков и любая "
              "организация. Интеграция с Visma Horizon.",
        "en": "A platform for residents and property managers. Submit cold and hot "
              "water readings in seconds. Easily add new meter types and any "
              "organization. Integration with Visma Horizon.",
    },
    "landing.enter_demo": {
        "lv": "Ienākt demo (viesis) →",
        "ru": "Войти в демо (гость) →",
        "en": "Enter demo (guest) →",
    },
    "landing.why": {"lv": "Kāpēc šī platforma", "ru": "Почему эта платформа",
                    "en": "Why this platform"},
    "landing.why_sub": {
        "lv": "Balstīta uz Latvijas tirgus un likumdošanas analīzi.",
        "ru": "Основана на анализе латвийского рынка и законодательства.",
        "en": "Based on analysis of the Latvian market and legislation.",
    },
    "landing.supported": {
        "lv": "Atbalstītie skaitītāju tipi",
        "ru": "Поддерживаемые типы счётчиков",
        "en": "Supported meter types",
    },
    "feat.types.t": {"lv": "Jebkurš skaitītāja tips", "ru": "Любой тип счётчика",
                     "en": "Any meter type"},
    "feat.types.d": {
        "lv": "Konfigurējami skaitītāju tipi — ūdens, elektrība, gāze, siltums. "
              "Jauns tips = viens ieraksts, bez koda izmaiņām.",
        "ru": "Настраиваемые типы счётчиков — вода, электричество, газ, тепло. "
              "Новый тип = одна запись, без изменений кода.",
        "en": "Configurable meter types — water, electricity, gas, heat. "
              "A new type = one record, no code changes.",
    },
    "feat.multi.t": {"lv": "Daudznomnieku (multi-tenant)", "ru": "Мультиарендность",
                     "en": "Multi-tenant"},
    "feat.multi.d": {
        "lv": "Katra organizācija (apsaimniekotājs, kooperatīvs, ūdenssaimniecība) — "
              "atsevišķa telpa ar savu zīmolu un iestatījumiem.",
        "ru": "Каждая организация (управляющий, кооператив, водовод) — отдельное "
              "пространство со своим брендом и настройками.",
        "en": "Each organization (manager, cooperative, water utility) — a separate "
              "space with its own branding and settings.",
    },
    "feat.visma.t": {"lv": "Visma Horizon integrācija", "ru": "Интеграция Visma Horizon",
                     "en": "Visma Horizon integration"},
    "feat.visma.d": {
        "lv": "Rādījumi automātiski nonāk grāmatvedības sistēmā (NĪP/KNS moduļi) bez "
              "manuālas ievades.",
        "ru": "Показания автоматически попадают в учётную систему (модули NĪP/KNS) без "
              "ручного ввода.",
        "en": "Readings automatically flow into the accounting system (NĪP/KNS "
              "modules) without manual entry.",
    },
    "feat.dash.t": {"lv": "Vadītāja panelis", "ru": "Панель управляющего",
                    "en": "Manager dashboard"},
    "feat.dash.d": {
        "lv": "Redziet, cik rādījumu nodoti, kuri vēl nav, patēriņa anomālijas un "
              "parādnieki.",
        "ru": "Видно, сколько показаний сдано, кто ещё нет, аномалии потребления и "
              "должники.",
        "en": "See how many readings are submitted, who hasn't yet, consumption "
              "anomalies and debtors.",
    },
    "feat.auth.t": {"lv": "Droša autorizācija", "ru": "Безопасный вход",
                    "en": "Secure authentication"},
    "feat.auth.d": {
        "lv": "Sagatavots Smart-ID / eParaksts / banku autentifikācijai (eIDAS).",
        "ru": "Готово к Smart-ID / eParaksts / банковскому входу (eIDAS).",
        "en": "Ready for Smart-ID / eParaksts / bank authentication (eIDAS).",
    },
    "feat.lang.t": {"lv": "LV / RU / EN", "ru": "LV / RU / EN", "en": "LV / RU / EN"},
    "feat.lang.d": {
        "lv": "Daudzvalodu saskarne, kas svarīga Latvijas kontekstā.",
        "ru": "Многоязычный интерфейс, важный в латвийском контексте.",
        "en": "A multilingual interface, important in the Latvian context.",
    },
    # ---- Вход ------------------------------------------------------------ #
    "login.title": {"lv": "Ieeja", "ru": "Вход", "en": "Log in"},
    "login.subtitle": {"lv": "Ievadiet e-pastu un paroli.",
                       "ru": "Введите e-mail и пароль.",
                       "en": "Enter your e-mail and password."},
    "login.email": {"lv": "E-pasts", "ru": "E-mail", "en": "E-mail"},
    "login.password": {"lv": "Parole", "ru": "Пароль", "en": "Password"},
    "login.enter": {"lv": "Ieiet", "ru": "Войти", "en": "Log in"},
    "login.show": {"lv": "Rādīt", "ru": "Показать", "en": "Show"},
    "login.hide": {"lv": "Slēpt", "ru": "Скрыть", "en": "Hide"},
    "login.demo_access": {"lv": "Demo piekļuve (parole visiem:",
                          "ru": "Демо-доступ (пароль у всех:",
                          "en": "Demo access (password for all:"},
    "login.quick_hint": {
        "lv": "Nospiediet pogu — lauki aizpildīsies automātiski, tad «Ieiet».",
        "ru": "Нажмите кнопку — поля заполнятся автоматически, затем «Войти».",
        "en": "Click a button — fields fill in automatically, then «Log in».",
    },
    "login.role_admin": {"lv": "Admins / moderators", "ru": "Админ / модератор",
                         "en": "Admin / moderator"},
    "login.role_manager": {"lv": "Apsaimniekotājs", "ru": "Управляющий",
                           "en": "Property manager"},
    "login.role_resident": {"lv": "Iedzīvotājs", "ru": "Житель", "en": "Resident"},
    "login.planned": {
        "lv": "Ražošanā plānots: Smart-ID · eParaksts · banku autentifikācija",
        "ru": "В продакшене планируется: Smart-ID · eParaksts · вход через банк",
        "en": "Planned for production: Smart-ID · eParaksts · bank authentication",
    },
    "login.social": {
        "lv": "Pieteikties ar pārbaudītu pakalpojumu:",
        "ru": "Войти через проверенный сервис:",
        "en": "Sign in with a trusted service:",
    },
    "login.continue_with": {
        "lv": "Turpināt ar", "ru": "Продолжить с", "en": "Continue with",
    },
    "login.no_account": {"lv": "Nav konta?", "ru": "Нет аккаунта?",
                         "en": "No account?"},
    "login.see_demo": {"lv": "Skatīt demo piekļuvi →", "ru": "Посмотреть демо-доступ →",
                       "en": "See demo access →"},
    "login.wake": {
        "lv": "Ja lapa neatveras uzreiz — bezmaksas serveris «pamostas» ~30 sek. "
              "Uzgaidiet un atsvaidziniet lapu.",
        "ru": "Если страница открывается не сразу — бесплатный сервер «просыпается» "
              "~30 сек. Подождите и обновите страницу.",
        "en": "If the page doesn't open immediately — the free server «wakes up» in "
              "~30 sec. Wait and refresh.",
    },
    # ---- Кабинет жителя -------------------------------------------------- #
    "res.title": {"lv": "Skaitītāju rādījumu nodošana",
                  "ru": "Подача показаний счётчиков",
                  "en": "Submit meter readings"},
    "res.period": {"lv": "Periods", "ru": "Период", "en": "Period"},
    "res.window_open": {"lv": "● Nodošana atvērta", "ru": "● Приём открыт",
                        "en": "● Submission open"},
    "res.window_closed": {
        "lv": "Ārpus nodošanas perioda (rādījumi tiks pieņemti)",
        "ru": "Вне периода подачи (показания будут приняты)",
        "en": "Outside the submission window (readings still accepted)",
    },
    "res.window_closes": {
        "lv": "aizvērsies", "ru": "закроется", "en": "closes",
    },
    "res.window_opens": {
        "lv": "atvērsies", "ru": "откроется", "en": "opens",
    },
    "res.window_period": {
        "lv": "Nodošanas periods", "ru": "Период подачи", "en": "Submission window",
    },
    "res.window_day": {
        "lv": "datums", "ru": "число", "en": "of the month",
    },
    "res.no_flat": {"lv": "Jūsu kontam nav piesaistīts neviens dzīvoklis.",
                    "ru": "К вашему аккаунту не привязана ни одна квартира.",
                    "en": "No apartment is linked to your account."},
    "res.flat": {"lv": "Dzīvoklis", "ru": "Квартира", "en": "Apartment"},
    "res.meters": {"lv": "skaitītāji", "ru": "счётчиков", "en": "meters"},
    "res.prev": {"lv": "Iepr.", "ru": "Пред.", "en": "Prev."},
    "res.submitted": {"lv": "Nodots", "ru": "Подано", "en": "Submitted"},
    "res.consumption": {"lv": "Patēriņš", "ru": "Расход", "en": "Consumption"},
    "res.submit": {"lv": "Nodot rādījumus", "ru": "Подать показания",
                   "en": "Submit readings"},
    "res.rule": {
        "lv": "Rādījums nevar būt mazāks par iepriekšējo. Pārāk liels patēriņš tiek "
              "atzīmēts kā anomālija.",
        "ru": "Показание не может быть меньше предыдущего. Слишком большой расход "
              "помечается как аномалия.",
        "en": "A reading can't be lower than the previous one. Excessive consumption "
              "is flagged as an anomaly.",
    },
    "res.less": {"lv": "Mazāks par iepriekšējo", "ru": "Меньше предыдущего",
                 "en": "Lower than previous"},
    "res.anomaly": {"lv": "Anomālija", "ru": "Аномалия", "en": "Anomaly"},
    "res.verified_until": {"lv": "Verificēts līdz", "ru": "Поверка до",
                           "en": "Verified until"},
    "res.verify_soon": {"lv": "drīz jāverificē", "ru": "скоро поверка",
                        "en": "verification due soon"},
    "res.verify_expired": {"lv": "verifikācija beigusies",
                           "ru": "поверка истекла", "en": "verification expired"},
    "res.photo_title": {
        "lv": "Foto augšupielāde ar atpazīšanu",
        "ru": "Загрузка фото с распознаванием",
        "en": "Photo upload with recognition",
    },
    "res.photo_multi": {"lv": "Var pievienot vairākas bildes", "ru": "Можно загрузить несколько фото", "en": "You can upload multiple photos"},
    "res.photo_hint": {
        "lv": "Nofočējiet skaitītāju no telefona vai augšupielādējiet gatavas bildes. Sistēma piedāvās atpazīto rādījumu, pēc tam jūs apstiprināt vai labojat.",
        "ru": "Сфотографируйте счётчик с телефона или загрузите готовые фото. Система предложит распознанное значение, затем вы подтверждаете или исправляете.",
        "en": "Take a meter photo from your phone or upload existing images. The system suggests the recognized value, then you confirm or edit it.",
    },
    "res.photo_pick": {"lv": "Izvēlēties foto", "ru": "Выбрать фото", "en": "Choose photos"},
    "res.photo_recognize": {"lv": "Atpazīt datus", "ru": "Распознать данные", "en": "Recognize data"},
    "res.photo_review_title": {"lv": "Foto atpazīšanas pārbaude", "ru": "Проверка распознавания фото", "en": "Photo recognition review"},
    "res.photo_review_sub": {"lv": "Periods", "ru": "Период", "en": "Period"},
    "res.photo_back": {"lv": "← Atpakaļ uz kabinetu", "ru": "← Назад в кабинет", "en": "← Back to dashboard"},
    "res.photo_confirm": {"lv": "Apstiprināt šo rādījumu", "ru": "Подтвердить это показание", "en": "Confirm this reading"},
    "res.photo_meter": {"lv": "Skaitītājs", "ru": "Счётчик", "en": "Meter"},
    "res.photo_value": {"lv": "Atpazītais rādījums", "ru": "Распознанное показание", "en": "Recognized reading"},
    "res.photo_candidates": {"lv": "Atrasti varianti", "ru": "Найденные варианты", "en": "Detected candidates"},
    "res.photo_review_hint": {
        "lv": "Pirms nosūtīšanas pārbaudiet skaitītāju un vērtību katrai bildei.",
        "ru": "Перед отправкой проверьте счётчик и значение для каждой фотографии.",
        "en": "Before submitting, verify meter and value for each photo.",
    },
    "res.photo_submit": {"lv": "Saglabāt apstiprinātos rādījumus", "ru": "Сохранить подтверждённые показания", "en": "Save confirmed readings"},
    "res.photo_no_meters": {
        "lv": "Jūsu kontam nav aktīvu skaitītāju foto atpazīšanai.",
        "ru": "К вашему аккаунту не привязаны активные счётчики для распознавания фото.",
        "en": "No active meters are linked to your account for photo recognition.",
    },
    "res.photo_no_files": {"lv": "Lūdzu pievienojiet vismaz vienu foto.", "ru": "Пожалуйста, добавьте хотя бы одно фото.", "en": "Please add at least one photo."},
    "res.photo_too_many": {
        "lv": "Vienā reizē drīkst augšupielādēt ne vairāk kā {max_files} foto.",
        "ru": "За один раз можно загрузить не более {max_files} фото.",
        "en": "You can upload at most {max_files} photos at once.",
    },
    "res.photo_not_image": {"lv": "Fails nav attēls.", "ru": "Файл не является изображением.", "en": "File is not an image."},
    "res.photo_low_quality": {
        "lv": "Attēls ir neskaidrs vai skaitītāja cipari nav salasāmi. Lūdzu, nofotografējiet tuvāk, labā apgaismojumā un bez atspīduma.",
        "ru": "Фото получилось нечётким или цифры счётчика не читаются. Переснимите ближе, при хорошем освещении и без бликов.",
        "en": "The photo is blurry or the meter digits are not readable. Retake it closer, in good light and without glare.",
    },
    "res.serial_photo_unclear": {
        "lv": "Numurs fotoattēlā nav pilnībā salasāms — pārbaudiet pirms iesniegšanas.",
        "ru": "Номер на фотографии читается не полностью — проверьте его перед отправкой.",
        "en": "The number in the photo is not fully readable — verify it before submitting.",
    },
    "res.photo_too_large": {
        "lv": "Bilde ir pārāk liela (maks. {max_mb} MB).",
        "ru": "Фото слишком большое (макс. {max_mb} МБ).",
        "en": "Image is too large (max {max_mb} MB).",
    },
    "res.photo_missing_data": {
        "lv": "Trūkst skaitītāja vai rādījuma vērtības.",
        "ru": "Не выбран счётчик или не заполнено значение.",
        "en": "Meter or reading value is missing.",
    },
    "res.photo_bad_value": {"lv": "Nederīga rādījuma vērtība.", "ru": "Некорректное значение показания.", "en": "Invalid reading value."},
    "res.photo_meter_forbidden": {
        "lv": "Skaitītājs nav pieejams šim kontam.",
        "ru": "Счётчик недоступен для этого аккаунта.",
        "en": "Meter is not available for this account.",
    },
    "res.photo_meter_missing": {"lv": "Skaitītājs nav atrasts.", "ru": "Счётчик не найден.", "en": "Meter not found."},
    "res.photo_saved": {
        "lv": "Saglabāti {count} rādījumi par periodu {period}.",
        "ru": "Сохранено {count} показаний за период {period}.",
        "en": "Saved {count} readings for period {period}.",
    },
    "res.photo_nothing_confirmed": {
        "lv": "Nav apstiprināts neviens foto rādījums.",
        "ru": "Не подтверждено ни одно фото-показание.",
        "en": "No photo readings were confirmed.",
    },
    # ---- Консоль модератора: файловое поле -------------------------------- #
    "inbox.choose_files": {"lv": "Izvēlēties failus", "ru": "Выбрать файлы",
                           "en": "Choose files"},
    "inbox.no_file": {"lv": "Fails nav izvēlēts", "ru": "Файл не выбран",
                      "en": "No file chosen"},
    "inbox.files_n": {"lv": "faili izvēlēti", "ru": "файлов выбрано",
                      "en": "files selected"},
    "inbox.attach_hint": {
        "lv": "Pievienot failus (formas, ekrānšāviņi) — nav obligāti",
        "ru": "Прикрепить файлы (формы, скриншоты) — необязательно",
        "en": "Attach files (forms, screenshots) — optional",
    },
    "inbox.reply_title": {"lv": "Atbilde aģentam", "ru": "Ответ агенту",
                          "en": "Reply to agent"},
    "inbox.newest_top": {"lv": "Jaunākie ziņojumi augšā",
                         "ru": "Новые сообщения сверху",
                         "en": "Newest messages on top"},
    "inbox.send": {"lv": "Sūtīt aģentam", "ru": "Отправить агенту",
                   "en": "Send to agent"},
    "inbox.change_status": {"lv": "Mainīt statusu", "ru": "Изменить статус",
                            "en": "Change status"},
    "inbox.apply": {"lv": "Piemērot", "ru": "Применить", "en": "Apply"},
    "inbox.attachments": {"lv": "Pievienotie faili", "ru": "Прикреплённые файлы",
                          "en": "Attached files"},
    "inbox.all_threads": {"lv": "Visi norādījumi", "ru": "Все обращения",
                          "en": "All threads"},
    "inbox.author_agent": {"lv": "Aģents", "ru": "Агент", "en": "Agent"},
    "inbox.author_moderator": {"lv": "Moderators", "ru": "Модератор",
                               "en": "Moderator"},
    "inbox.new_reply": {"lv": "Jauna aģenta atbilde!", "ru": "Новый ответ агента!",
                        "en": "New agent reply!"},
    # ---- Консоль: заголовки, форма, список -------------------------------- #
    "inbox.console_title": {"lv": "Moderatora konsole", "ru": "Консоль модератора",
                            "en": "Moderator console"},
    "inbox.console_sub": {
        "lv": "Nosūtiet norādījumus aģentam pilnai vai daļējai vietnes pārstrādei. Aģents atbild šeit.",
        "ru": "Отправляйте агенту указания на полную или частичную переработку сайта. Агент отвечает здесь.",
        "en": "Send the agent instructions for full or partial site rework. The agent replies here.",
    },
    "inbox.new_instruction": {"lv": "Jauns norādījums", "ru": "Новое указание",
                              "en": "New instruction"},
    "inbox.form_hint": {
        "lv": "Aizpildiet un nosūtiet — aģents saņems paziņojumu.",
        "ru": "Заполните и отправьте — агент получит уведомление.",
        "en": "Fill in and send — the agent will be notified.",
    },
    "inbox.title_ph": {"lv": "Virsraksts (īss)", "ru": "Заголовок (кратко)",
                       "en": "Title (short)"},
    "inbox.kind": {"lv": "Veids", "ru": "Тип", "en": "Type"},
    "inbox.scope_partial": {"lv": "Daļēja pārstrāde", "ru": "Частичная переработка",
                            "en": "Partial rework"},
    "inbox.scope_full": {"lv": "Pilna pārstrāde", "ru": "Полная переработка",
                         "en": "Full rework"},
    "inbox.scope_bug": {"lv": "Kļūdas labojums", "ru": "Исправление ошибки",
                        "en": "Bug fix"},
    "inbox.scope_idea": {"lv": "Ideja / priekšlikums", "ru": "Идея / предложение",
                         "en": "Idea / suggestion"},
    "inbox.priority": {"lv": "Prioritāte", "ru": "Приоритет", "en": "Priority"},
    "inbox.prio_normal": {"lv": "Prioritāte: parasta", "ru": "Приоритет: обычный",
                          "en": "Priority: normal"},
    "inbox.prio_high": {"lv": "Prioritāte: augsta", "ru": "Приоритет: высокий",
                        "en": "Priority: high"},
    "inbox.prio_low": {"lv": "Prioritāte: zema", "ru": "Приоритет: низкий",
                       "en": "Priority: low"},
    "inbox.high_priority": {"lv": "augsta prioritāte", "ru": "высокий приоритет",
                            "en": "high priority"},
    "inbox.area_ph": {
        "lv": "Zona / lapa (piem. iedzīvotāja panelis)",
        "ru": "Зона / страница (напр. кабинет жителя)",
        "en": "Area / page (e.g. resident dashboard)",
    },
    "inbox.body_ph": {"lv": "Detalizēti aprakstiet, ko izmainīt...",
                      "ru": "Подробно опишите, что изменить...",
                      "en": "Describe in detail what to change..."},
    "inbox.threads": {"lv": "Norādījumi", "ru": "Обращения", "en": "Threads"},
    "inbox.no_threads": {
        "lv": "Vēl nav norādījumu. Izveidojiet pirmo pa kreisi.",
        "ru": "Обращений пока нет. Создайте первое слева.",
        "en": "No threads yet. Create the first one on the left.",
    },
    "inbox.msg_count": {"lv": "ziņas", "ru": "сообщ.", "en": "msgs"},
    "inbox.last": {"lv": "pēdējais", "ru": "последний", "en": "last"},
    "inbox.created": {"lv": "izveidots", "ru": "создано", "en": "created"},
    "inbox.zone": {"lv": "zona", "ru": "зона", "en": "area"},
    "inbox.reply_ph": {"lv": "Atbilde vai precizējums aģentam...",
                       "ru": "Ответ или уточнение агенту...",
                       "en": "Reply or clarification to the agent..."},
    "inbox.status_done": {"lv": "Pieņemts (done)", "ru": "Принято (done)",
                          "en": "Accepted (done)"},
    "inbox.status_reject": {"lv": "Atcelt (rejected)", "ru": "Отклонить (rejected)",
                            "en": "Reject (rejected)"},
    "inbox.status_reopen": {"lv": "Atkārtoti aģentam (new)",
                            "ru": "Снова агенту (new)", "en": "Back to agent (new)"},
    # Ярлыки статусов треда (бейджи)
    "inbox.st_new": {"lv": "Jauns", "ru": "Новое", "en": "New"},
    "inbox.st_in_progress": {"lv": "Darbā", "ru": "В работе", "en": "In progress"},
    "inbox.st_needs_clarification": {"lv": "Gaida precizējumu",
                                     "ru": "Ждёт уточнения", "en": "Needs clarification"},
    "inbox.st_ready": {"lv": "Pārbaudei", "ru": "На проверку", "en": "For review"},
    "inbox.st_done": {"lv": "Pabeigts", "ru": "Завершено", "en": "Done"},
    "inbox.st_rejected": {"lv": "Atcelts", "ru": "Отменено", "en": "Cancelled"},
    # Flash-уведомления консоли
    "inbox.flash_created": {"lv": "Norādījums nosūtīts aģentam",
                            "ru": "Указание отправлено агенту",
                            "en": "Instruction sent to the agent"},
    "inbox.flash_msg_sent": {"lv": "Ziņa nosūtīta aģentam",
                             "ru": "Сообщение отправлено агенту",
                             "en": "Message sent to the agent"},
    "inbox.flash_not_found": {"lv": "Norādījums nav atrasts.",
                              "ru": "Обращение не найдено.",
                              "en": "Thread not found."},
    "inbox.flash_status_changed": {"lv": "Statuss mainīts",
                                   "ru": "Статус изменён", "en": "Status changed"},
    "inbox.flash_bad_status": {"lv": "Nederīgs statuss.",
                               "ru": "Недопустимый статус.", "en": "Invalid status."},
    "inbox.flash_files": {"lv": "fails(-i)", "ru": "файл(ов)", "en": "file(s)"},
    # ---- История и график (B) -------------------------------------------- #
    "res.history": {"lv": "Rādījumu vēsture", "ru": "История показаний",
                    "en": "Reading history"},
    "res.history_link": {"lv": "Vēsture un grafiks", "ru": "История и график",
                         "en": "History & chart"},
    "res.no_history": {"lv": "Vēl nav rādījumu vēstures.",
                       "ru": "Истории показаний пока нет.",
                       "en": "No reading history yet."},
    "res.period_col": {"lv": "Periods", "ru": "Период", "en": "Period"},
    "res.reading_col": {"lv": "Rādījums", "ru": "Показание", "en": "Reading"},
    "res.chart_title": {"lv": "Patēriņa grafiks", "ru": "График расхода",
                        "en": "Consumption chart"},
    "res.estimated": {"lv": "aprēķināts (§41)", "ru": "расчётное (§41)",
                      "en": "estimated (§41)"},
    "res.avg_12m": {"lv": "Vidēji (12 mēn.)", "ru": "Средн. (12 мес.)",
                    "en": "Avg (12 mo.)"},
    "res.export_csv": {"lv": "Eksportēt CSV", "ru": "Экспорт в CSV",
                       "en": "Export CSV"},
    # ---- §41 прогноз (C) -------------------------------------------------- #
    "res.forecast": {
        "lv": "Ja nenodosiet, tiks aprēķināts vidējais",
        "ru": "Если не подадите — начислим среднее",
        "en": "If not submitted, average will be estimated",
    },
    "res.forecast_note": {
        "lv": "Saskaņā ar MK noteikumiem (§41), ja rādījums nav nodots, patēriņu "
              "aprēķina pēc vidējā par pēdējiem 12 mēnešiem.",
        "ru": "Согласно правилам КМ (§41), если показание не подано, расход "
              "рассчитывают по среднему за последние 12 месяцев.",
        "en": "Per Cabinet rules (§41), if no reading is submitted, consumption is "
              "estimated from the last 12-month average.",
    },
    # ---- Печатная форма (D) ---------------------------------------------- #
    "res.print": {"lv": "Drukāt veidlapu", "ru": "Печать формы",
                  "en": "Print form"},
    "res.print_link": {"lv": "Druka", "ru": "Печать", "en": "Print"},
    "res.print_title": {"lv": "Skaitītāju rādījumu nodošanas veidlapa",
                        "ru": "Форма подачи показаний счётчиков",
                        "en": "Meter reading submission form"},
    "res.col_serial": {"lv": "Skait. Nr.", "ru": "№ счёт.", "en": "Meter No."},
    "res.col_verified": {"lv": "Der. līdz", "ru": "Поверка до", "en": "Valid until"},
    "res.col_start": {"lv": "Sākumā", "ru": "Начало", "en": "Start"},
    "res.col_end": {"lv": "Beigas", "ru": "Конец", "en": "End"},
    "res.col_type": {"lv": "Pakalpojums", "ru": "Услуга", "en": "Service"},
    "res.print_hint": {
        "lv": "Aizpildiet aili «Beigas» un iesniedziet apsaimniekotājam.",
        "ru": "Заполните столбец «Конец» и передайте управляющему.",
        "en": "Fill in the «End» column and hand it to the manager.",
    },
    "res.do_print": {"lv": "Drukāt", "ru": "Печать", "en": "Print"},
    "res.signature": {"lv": "Paraksts", "ru": "Подпись", "en": "Signature"},
    "res.date": {"lv": "Datums", "ru": "Дата", "en": "Date"},
    # ---- Помощь / мануалы ------------------------------------------------ #
    "help.title": {"lv": "Palīdzība un pamācības", "ru": "Помощь и инструкции",
                   "en": "Help & manuals"},
    "help.subtitle": {
        "lv": "Vienkāršas soli-pa-solim pamācības ar attēliem.",
        "ru": "Простые пошаговые инструкции с картинками.",
        "en": "Simple step-by-step guides with pictures.",
    },
    "help.for_resident": {"lv": "Iedzīvotājam: kā nodot rādījumus",
                          "ru": "Жителю: как подать показания",
                          "en": "For residents: how to submit readings"},
    "help.for_manager": {"lv": "Apsaimniekotājam: panelis un sinhronizācija",
                         "ru": "Управляющему: панель и синхронизация",
                         "en": "For managers: dashboard and sync"},
    "help.for_admin": {"lv": "Administratoram: konsole un tipi",
                       "ru": "Администратору: консоль и типы",
                       "en": "For admins: console and types"},
    "help.open": {"lv": "Atvērt pamācību →", "ru": "Открыть инструкцию →",
                  "en": "Open the guide →"},
    "help.back": {"lv": "← Visas pamācības", "ru": "← Все инструкции",
                  "en": "← All guides"},
    "help.step": {"lv": "Solis", "ru": "Шаг", "en": "Step"},
    # ---- Доступность / EU / cookie --------------------------------------- #
    "a11y.skip": {"lv": "Pāriet uz saturu", "ru": "Перейти к содержимому",
                  "en": "Skip to content"},
    "nav.privacy": {"lv": "Privātums", "ru": "Приватность", "en": "Privacy"},
    "nav.accessibility": {"lv": "Pieejamība", "ru": "Доступность",
                          "en": "Accessibility"},
    "lang.aria": {"lv": "Valoda", "ru": "Язык", "en": "Language"},
    "lang.lv_full": {"lv": "Latviešu valoda", "ru": "Латышский язык",
                     "en": "Latvian"},
    "lang.ru_full": {"lv": "Krievu valoda", "ru": "Русский язык", "en": "Russian"},
    "lang.en_full": {"lv": "Angļu valoda", "ru": "Английский язык", "en": "English"},
    "cookie.text": {
        "lv": "Šī vietne izmanto tikai nepieciešamās sīkdatnes (sesija un valodas "
              "izvēle). Analītikas vai reklāmas sīkdatnes netiek izmantotas.",
        "ru": "Этот сайт использует только необходимые cookie (сессия и выбор "
              "языка). Аналитических и рекламных cookie нет.",
        "en": "This site uses only essential cookies (session and language "
              "choice). No analytics or advertising cookies.",
    },
    "cookie.ok": {"lv": "Sapratu", "ru": "Понятно", "en": "Got it"},
    "cookie.more": {"lv": "Uzzināt vairāk", "ru": "Подробнее", "en": "Learn more"},
    # ---- Приватность ----------------------------------------------------- #
    "privacy.title": {"lv": "Privātuma politika", "ru": "Политика приватности",
                      "en": "Privacy policy"},
    "privacy.intro": {
        "lv": "Mēs cienām jūsu privātumu un apstrādājam personas datus saskaņā ar "
              "ES Vispārīgo datu aizsardzības regulu (GDPR, 2016/679).",
        "ru": "Мы уважаем вашу приватность и обрабатываем персональные данные в "
              "соответствии с Общим регламентом ЕС по защите данных (GDPR, "
              "2016/679).",
        "en": "We respect your privacy and process personal data in accordance "
              "with the EU General Data Protection Regulation (GDPR, 2016/679).",
    },
    # ---- Декларация доступности ------------------------------------------ #
    "acc.title": {"lv": "Pieejamības paziņojums", "ru": "Декларация доступности",
                  "en": "Accessibility statement"},
    "acc.intro": {
        "lv": "Šī vietne cenšas nodrošināt atbilstību WCAG 2.2 AA līmenim un ES "
              "Tīmekļvietņu pieejamības direktīvai (2016/2102).",
        "ru": "Этот сайт стремится соответствовать уровню WCAG 2.2 AA и Директиве "
              "ЕС о доступности веб-сайтов (2016/2102).",
        "en": "This website strives to conform to WCAG 2.2 level AA and the EU Web "
              "Accessibility Directive (2016/2102).",
    },
    # ---- Announcement bar / 404 / trust --------------------------------- #
    "announce.label": {"lv": "Paziņojums", "ru": "Объявление", "en": "Announcement"},
    "announce.dismiss": {"lv": "Aizvērt paziņojumu", "ru": "Закрыть объявление",
                         "en": "Dismiss announcement"},
    "announce.window_open": {
        "lv": "Rādījumu nodošana ir atvērta līdz mēneša {day}. datumam.",
        "ru": "Приём показаний открыт до {day} числа месяца.",
        "en": "Reading submission is open until day {day} of the month.",
    },
    "trust.title": {"lv": "Uzticama un atbilstoša", "ru": "Надёжно и соответствует",
                    "en": "Trusted & compliant"},
    "trust.wcag": {"lv": "Pieejamība WCAG 2.2 AA", "ru": "Доступность WCAG 2.2 AA",
                   "en": "WCAG 2.2 AA accessible"},
    "trust.gdpr": {"lv": "GDPR atbilstība", "ru": "Соответствие GDPR",
                   "en": "GDPR compliant"},
    "trust.visma": {"lv": "Visma Horizon integrācija", "ru": "Интеграция Visma Horizon",
                    "en": "Visma Horizon integration"},
    "trust.langs": {"lv": "3 valodas: LV / RU / EN", "ru": "3 языка: LV / RU / EN",
                    "en": "3 languages: LV / RU / EN"},
    "err404.title": {"lv": "Lapa nav atrasta", "ru": "Страница не найдена",
                     "en": "Page not found"},
    "err404.text": {
        "lv": "Diemžēl šāda lapa neeksistē vai ir pārvietota.",
        "ru": "К сожалению, такой страницы нет или она перемещена.",
        "en": "Sorry, this page doesn't exist or has moved.",
    },
    "err404.home": {"lv": "Uz sākumu", "ru": "На главную", "en": "Go home"},
    "landing.trust_intro": {
        "lv": "Veidots pēc augstākajiem standartiem:",
        "ru": "Построено по высоким стандартам:",
        "en": "Built to high standards:",
    },
    # ---- Регистрация жителя / управление -------------------------------- #
    "nav.register": {"lv": "Reģistrēties", "ru": "Регистрация", "en": "Sign up"},
    "nav.objects": {"lv": "Objekti", "ru": "Объекты", "en": "Properties"},
    "reg.title": {"lv": "Reģistrācija", "ru": "Регистрация", "en": "Sign up"},
    "reg.subtitle": {
        "lv": "Izveidojiet kontu, lai nodotu sava dzīvokļa rādījumus.",
        "ru": "Создайте аккаунт, чтобы подавать показания вашей квартиры.",
        "en": "Create an account to submit your apartment's readings.",
    },
    "reg.name": {"lv": "Vārds, uzvārds", "ru": "Имя и фамилия", "en": "Full name"},
    "reg.email": {"lv": "E-pasts", "ru": "E-mail", "en": "E-mail"},
    "reg.password": {"lv": "Parole", "ru": "Пароль", "en": "Password"},
    "reg.pw_len": {"lv": "Vismaz 8 rakstzīmes", "ru": "Минимум 8 символов",
                   "en": "At least 8 characters"},
    "reg.pw_letter": {"lv": "Satur burtu", "ru": "Содержит букву",
                      "en": "Contains a letter"},
    "reg.pw_digit": {"lv": "Satur ciparu", "ru": "Содержит цифру",
                     "en": "Contains a digit"},
    "reg.pw_show": {"lv": "Rādīt paroli", "ru": "Показать пароль",
                    "en": "Show password"},
    "reg.account": {"lv": "Konta numurs", "ru": "Номер лицевого счёта",
                    "en": "Account number"},
    "reg.account_hint": {
        "lv": "Konta numuru izsniedz jūsu apsaimniekotājs (norādīts rēķinā).",
        "ru": "Номер счёта выдаёт ваш управляющий (указан в квитанции).",
        "en": "Your property manager provides the account number (on your invoice).",
    },
    "reg.submit": {"lv": "Reģistrēties", "ru": "Зарегистрироваться", "en": "Sign up"},
    "reg.have_account": {"lv": "Jau ir konts?", "ru": "Уже есть аккаунт?",
                         "en": "Already have an account?"},

    # ------------------------------------------------------------------ #
    # Панель управляющего (mgr.*)
    # ------------------------------------------------------------------ #
    "mgr.panel": {"lv": "pārvaldes panelis", "ru": "панель управляющего",
                  "en": "manager panel"},
    "mgr.period": {"lv": "Periods", "ru": "Период", "en": "Period"},
    "mgr.integration": {"lv": "Integrācija", "ru": "Интеграция", "en": "Integration"},
    "mgr.window_btn": {"lv": "Nodošanas periods", "ru": "Период подачи",
                       "en": "Submission window"},
    "mgr.sync_btn": {"lv": "Sinhronizēt ar Visma Horizon",
                     "ru": "Синхронизировать с Visma Horizon",
                     "en": "Sync with Visma Horizon"},
    "mgr.objects_card": {"lv": "Objekti — mājas, dzīvokļi, skaitītāji",
                         "ru": "Объекты — дома, квартиры, счётчики",
                         "en": "Objects — buildings, units, meters"},
    "mgr.objects_card_desc": {
        "lv": "Izveidojiet struktūru, lai iedzīvotāji varētu reģistrēties un nodot rādījumus",
        "ru": "Создайте структуру, чтобы жители могли регистрироваться и подавать показания",
        "en": "Set up the structure so residents can register and submit readings",
    },
    "mgr.stat_progress": {"lv": "Nodošanas gaita", "ru": "Ход подачи",
                          "en": "Submission progress"},
    "mgr.stat_submitted": {"lv": "Nodoti / skaitītāji", "ru": "Подано / счётчики",
                           "en": "Submitted / meters"},
    "mgr.stat_pending": {"lv": "Vēl nav nodoti", "ru": "Ещё не поданы",
                         "en": "Not submitted yet"},
    "mgr.stat_anomalies": {"lv": "Anomālijas", "ru": "Аномалии", "en": "Anomalies"},
    "mgr.meters_status": {"lv": "Skaitītāju statuss", "ru": "Статус счётчиков",
                          "en": "Meter status"},
    "mgr.col_unit": {"lv": "Dzīvoklis", "ru": "Квартира", "en": "Unit"},
    "mgr.col_type": {"lv": "Tips", "ru": "Тип", "en": "Type"},
    "mgr.col_meter": {"lv": "Skaitītājs", "ru": "Счётчик", "en": "Meter"},
    "mgr.col_reading": {"lv": "Rādījums", "ru": "Показание", "en": "Reading"},
    "mgr.col_consumption": {"lv": "Patēriņš", "ru": "Расход", "en": "Consumption"},
    "mgr.col_status": {"lv": "Statuss", "ru": "Статус", "en": "Status"},
    "mgr.st_waiting": {"lv": "Gaida", "ru": "Ожидает", "en": "Waiting"},
    "mgr.st_anomaly": {"lv": "Anomālija", "ru": "Аномалия", "en": "Anomaly"},
    "mgr.st_synced": {"lv": "Sinhronizēts", "ru": "Синхронизировано", "en": "Synced"},
    "mgr.st_submitted": {"lv": "Nodots", "ru": "Подано", "en": "Submitted"},
    "mgr.integ_log": {"lv": "Integrācijas žurnāls", "ru": "Журнал интеграции",
                      "en": "Integration log"},
    "mgr.no_sync": {"lv": "Vēl nav sinhronizāciju.", "ru": "Синхронизаций пока нет.",
                    "en": "No synchronizations yet."},
    # Объекты (список домов)
    "mgr.objects": {"lv": "Objekti", "ru": "Объекты", "en": "Objects"},
    "mgr.objects_h": {"lv": "Objekti (mājas)", "ru": "Объекты (дома)",
                      "en": "Objects (buildings)"},
    "mgr.objects_hint": {
        "lv": "Izveidojiet mājas, dzīvokļus un skaitītājus, lai iedzīvotāji varētu nodot rādījumus.",
        "ru": "Создайте дома, квартиры и счётчики, чтобы жители могли подавать показания.",
        "en": "Create buildings, units and meters so residents can submit readings.",
    },
    "mgr.add_building": {"lv": "Pievienot māju", "ru": "Добавить дом",
                         "en": "Add building"},
    "mgr.address": {"lv": "Adrese", "ru": "Адрес", "en": "Address"},
    "mgr.name": {"lv": "Nosaukums", "ru": "Название", "en": "Name"},
    "mgr.ext_id": {"lv": "Ārējais ID (Visma)", "ru": "Внешний ID (Visma)",
                   "en": "External ID (Visma)"},
    "mgr.add": {"lv": "Pievienot", "ru": "Добавить", "en": "Add"},
    "mgr.houses": {"lv": "Mājas", "ru": "Дома", "en": "Buildings"},
    "mgr.no_buildings": {"lv": "Vēl nav māju. Pievienojiet pirmo pa kreisi.",
                         "ru": "Домов пока нет. Добавьте первый слева.",
                         "en": "No buildings yet. Add the first one on the left."},
    "mgr.units_suffix": {"lv": "dzīvokļi", "ru": "квартир", "en": "units"},
    # Дом (квартиры + генерация)
    "mgr.add_unit": {"lv": "Pievienot dzīvokli", "ru": "Добавить квартиру",
                     "en": "Add unit"},
    "mgr.unit_no": {"lv": "Dzīvokļa Nr.", "ru": "№ квартиры", "en": "Unit no."},
    "mgr.account_number": {"lv": "Konta numurs", "ru": "Номер счёта",
                           "en": "Account number"},
    "mgr.account_hint": {"lv": "Ar šo numuru iedzīvotājs reģistrējas.",
                         "ru": "По этому номеру житель регистрируется.",
                         "en": "Residents register using this number."},
    "mgr.area": {"lv": "Platība m²", "ru": "Площадь м²", "en": "Area m²"},
    "mgr.generate_units": {"lv": "Ģenerēt dzīvokļus", "ru": "Сгенерировать квартиры",
                           "en": "Generate units"},
    "mgr.generate_hint": {
        "lv": "Piem. 119. sērija: 2 kāpņutelpas × 10 stāvi × 4 dzīvokļi = 80.",
        "ru": "Напр. 119 серия: 2 подъезда × 10 этажей × 4 квартиры = 80.",
        "en": "E.g. series 119: 2 entrances × 10 floors × 4 units = 80.",
    },
    "mgr.entrances": {"lv": "Kāpņutelpas", "ru": "Подъезды", "en": "Entrances"},
    "mgr.floors": {"lv": "Stāvi", "ru": "Этажи", "en": "Floors"},
    "mgr.per_floor": {"lv": "Dz./stāvā", "ru": "Кв./этаж", "en": "Units/floor"},
    "mgr.start_from": {"lv": "Sākt no Nr.", "ru": "Начать с №", "en": "Start from no."},
    "mgr.users_per_unit": {"lv": "Lietotāji/dz.", "ru": "Польз./кв.",
                           "en": "Users/unit"},
    "mgr.account_prefix": {"lv": "Konta prefikss", "ru": "Префикс счёта",
                           "en": "Account prefix"},
    "mgr.units_count": {"lv": "Dzīvokļi", "ru": "Квартиры", "en": "Units"},
    "mgr.no_units": {"lv": "Vēl nav dzīvokļu.", "ru": "Квартир пока нет.",
                     "en": "No units yet."},
    "mgr.meters_suffix": {"lv": "skaitītāji", "ru": "счётчиков", "en": "meters"},
    # Квартира (счётчики)
    "mgr.add_meter": {"lv": "Pievienot skaitītāju", "ru": "Добавить счётчик",
                      "en": "Add meter"},
    "mgr.meter_no": {"lv": "Skaitītāja Nr.", "ru": "№ счётчика", "en": "Meter no."},
    "mgr.location": {"lv": "Atrašanās vieta", "ru": "Расположение", "en": "Location"},
    "mgr.initial_reading": {"lv": "Sākuma rādījums", "ru": "Начальное показание",
                            "en": "Initial reading"},
    "mgr.meters_count": {"lv": "Skaitītāji", "ru": "Счётчики", "en": "Meters"},
    "mgr.no_meters": {"lv": "Vēl nav skaitītāju.", "ru": "Счётчиков пока нет.",
                      "en": "No meters yet."},
    "mgr.account": {"lv": "Konts", "ru": "Счёт", "en": "Account"},
    "mgr.initial_short": {"lv": "sākums", "ru": "начало", "en": "start"},
    # Настройки окна
    "mgr.settings": {"lv": "Iestatījumi", "ru": "Настройки", "en": "Settings"},
    "mgr.window_settings_h": {"lv": "Nodošanas perioda iestatījumi",
                              "ru": "Настройки периода подачи",
                              "en": "Submission window settings"},
    "mgr.window_settings_desc": {
        "lv": "Norādiet, kurās mēneša dienās iedzīvotāji var nodot rādījumus. Periods var šķērsot mēneša robežu (piem. no 25. līdz 5.).",
        "ru": "Укажите, в какие дни месяца жители могут подавать показания. Период может переходить через границу месяца (напр. с 25 по 5).",
        "en": "Set which days of the month residents can submit readings. The window may cross a month boundary (e.g. 25th to 5th).",
    },
    "mgr.day_from": {"lv": "No dienas", "ru": "С дня", "en": "From day"},
    "mgr.day_to": {"lv": "Līdz dienai", "ru": "По день", "en": "To day"},
    "mgr.day_hint": {"lv": "Diena no 1 līdz 28 (lai eksistētu jebkurā mēnesī).",
                     "ru": "День от 1 до 28 (чтобы существовал в любом месяце).",
                     "en": "Day from 1 to 28 (so it exists in any month)."},
    "mgr.save": {"lv": "Saglabāt", "ru": "Сохранить", "en": "Save"},
    "mgr.current_status": {"lv": "Pašreizējais statuss", "ru": "Текущий статус",
                           "en": "Current status"},
    "mgr.window_open_status": {"lv": "Nodošana atvērta", "ru": "Приём открыт",
                               "en": "Submission open"},
    "mgr.window_closed_status": {"lv": "Ārpus perioda", "ru": "Вне периода",
                                 "en": "Outside the window"},
    "mgr.will_close": {"lv": "Aizvērsies", "ru": "Закроется", "en": "Closes"},
    "mgr.will_open": {"lv": "Atvērsies", "ru": "Откроется", "en": "Opens"},
    "mgr.period_label": {"lv": "Periods", "ru": "Период", "en": "Window"},
    "mgr.date_col": {"lv": "datums", "ru": "число", "en": "date"},

    # ------------------------------------------------------------------ #
    # Администрирование (adm.*)
    # ------------------------------------------------------------------ #
    "adm.title": {"lv": "Platformas administrācija", "ru": "Администрирование платформы",
                  "en": "Platform administration"},
    "adm.console": {"lv": "Moderatora konsole", "ru": "Консоль модератора",
                    "en": "Moderator console"},
    "adm.console_desc": {"lv": "Nosūtīt norādījumus aģentam vietnes pārstrādei",
                         "ru": "Отправить указания агенту по доработке сайта",
                         "en": "Send instructions to the agent to improve the site"},
    "adm.orgs": {"lv": "Organizācijas (nomnieki)", "ru": "Организации (арендаторы)",
                 "en": "Organizations (tenants)"},
    "adm.kind": {"lv": "Veids", "ru": "Тип", "en": "Kind"},
    "adm.houses": {"lv": "Mājas", "ru": "Дома", "en": "Buildings"},
    "adm.available": {"lv": "Pieejama", "ru": "Доступна", "en": "Available"},
    "adm.not_available": {"lv": "Nav pieejama", "ru": "Недоступна", "en": "Not available"},
    "adm.configured_hidden": {"lv": "Konfigurēts (paslēpts)", "ru": "Настроено (скрыто)",
                              "en": "Configured (hidden)"},
    "adm.types_catalog": {"lv": "Skaitītāju tipu katalogs", "ru": "Каталог типов счётчиков",
                          "en": "Meter type catalog"},
    "adm.active": {"lv": "Aktīvs", "ru": "Активен", "en": "Active"},
    "adm.inactive": {"lv": "Neaktīvs", "ru": "Неактивен", "en": "Inactive"},
    "adm.add_type": {"lv": "Pievienot skaitītāja tipu", "ru": "Добавить тип счётчика",
                     "en": "Add meter type"},
    "adm.add_type_hint": {"lv": "Jauns tips bez koda izmaiņām — demonstrē paplašināmību.",
                          "ru": "Новый тип без изменения кода — демонстрирует расширяемость.",
                          "en": "A new type without code changes — shows extensibility."},
    "adm.unit_field": {"lv": "Vienība", "ru": "Единица", "en": "Unit"},
    "adm.icon_field": {"lv": "Ikona", "ru": "Иконка", "en": "Icon"},
    "adm.digits": {"lv": "Zīmes", "ru": "Знаки", "en": "Digits"},
    "adm.color": {"lv": "Krāsa", "ru": "Цвет", "en": "Color"},
    "adm.category": {"lv": "Kategorija", "ru": "Категория", "en": "Category"},
    "adm.anomaly_threshold": {"lv": "Anomālijas slieksnis", "ru": "Порог аномалии",
                              "en": "Anomaly threshold"},
    "adm.add_type_btn": {"lv": "Pievienot tipu", "ru": "Добавить тип", "en": "Add type"},
    "adm.digits_suffix": {"lv": "zīmes", "ru": "знаков", "en": "digits"},
    "adm.open_api": {"lv": "Atvērtais API", "ru": "Открытый API", "en": "Open API"},

    # ------------------------------------------------------------------ #
    # eIDAS
    # ------------------------------------------------------------------ #
    "eidas.title": {"lv": "Ienākt ar eIDAS", "ru": "Вход через eIDAS",
                    "en": "Sign in with eIDAS"},
    "eidas.subtitle": {"lv": "Banka / Smart-ID / eParaksts",
                       "ru": "Банк / Smart-ID / eParaksts",
                       "en": "Bank / Smart-ID / eParaksts"},
    "eidas.person_code": {"lv": "Personas kods / identifikators",
                          "ru": "Персональный код / идентификатор",
                          "en": "Personal code / identifier"},
    "eidas.continue": {"lv": "Turpināt", "ru": "Продолжить", "en": "Continue"},
    "eidas.back_to_password": {"lv": "← Ienākt ar e-pastu un paroli",
                               "ru": "← Войти по e-mail и паролю",
                               "en": "← Sign in with e-mail and password"},

    # ------------------------------------------------------------------ #
    # Подтверждение e-mail / OAuth-завершение
    # ------------------------------------------------------------------ #
    "verify.sent_title": {"lv": "Pārbaudiet savu e-pastu", "ru": "Проверьте свою почту",
                          "en": "Check your e-mail"},
    "verify.sent_desc": {
        "lv": "Nosūtījām apstiprinājuma saiti uz jūsu e-pastu. Atveriet to, lai aktivizētu kontu un pieteiktos.",
        "ru": "Мы отправили ссылку для подтверждения на вашу почту. Откройте её, чтобы активировать аккаунт и войти.",
        "en": "We sent a confirmation link to your e-mail. Open it to activate your account and sign in.",
    },
    "verify.demo_mode": {
        "lv": "Demo režīms (e-pasts nav konfigurēts): apstipriniet tieši šeit —",
        "ru": "Демо-режим (почта не настроена): подтвердите прямо здесь —",
        "en": "Demo mode (e-mail not configured): confirm right here —",
    },
    "verify.resend_link": {"lv": "Nesaņēmāt vēstuli? Nosūtīt vēlreiz",
                           "ru": "Не получили письмо? Отправить снова",
                           "en": "Didn't get the e-mail? Resend"},
    "verify.resend_title": {"lv": "Nosūtīt apstiprinājumu vēlreiz",
                            "ru": "Отправить подтверждение снова",
                            "en": "Resend confirmation"},
    "verify.resend_desc": {
        "lv": "Ievadiet e-pastu — ja konts eksistē un nav apstiprināts, nosūtīsim jaunu saiti.",
        "ru": "Введите e-mail — если аккаунт существует и не подтверждён, отправим новую ссылку.",
        "en": "Enter your e-mail — if the account exists and is unconfirmed, we'll send a new link.",
    },
    "verify.send_link": {"lv": "Nosūtīt saiti", "ru": "Отправить ссылку",
                         "en": "Send link"},
    "oauth.complete_title": {"lv": "Pabeigt reģistrāciju", "ru": "Завершить регистрацию",
                             "en": "Complete registration"},
    "oauth.success_with": {"lv": "Pieteikšanās veiksmīga", "ru": "Вход выполнен",
                           "en": "Signed in"},
    "oauth.provide_account": {
        "lv": "Norādiet dzīvokļa konta numuru, lai pabeigtu reģistrāciju.",
        "ru": "Укажите номер лицевого счёта квартиры, чтобы завершить регистрацию.",
        "en": "Provide the unit account number to complete registration.",
    },
}


def t(lang: str, key: str) -> str:
    lang = normalize_lang(lang)
    entry = T.get(key)
    if not entry:
        return key
    return entry.get(lang) or entry.get(DEFAULT_LANG) or key


def meter_name(meter_type, lang: str) -> str:
    """Название типа счётчика на нужном языке (из модели)."""
    lang = normalize_lang(lang)
    if meter_type is None:
        return ""
    return {
        "lv": meter_type.name_lv,
        "ru": meter_type.name_ru,
        "en": meter_type.name_en,
    }.get(lang, meter_type.name_lv)
