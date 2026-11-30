# Нормы Яндекса и Google (сверено по первоисточникам 29.11.2026)

Не сверено и в нормы не внесено: «заявления Google 2026» из чужих скиллов, поведение Яндекса при 5xx у robots.txt, коды API на живом аккаунте.

Отправная точка для исследователя: перепроверить свежесть, не искать заново. Даты в скобках — когда источник был сверен.

## Индексация и дубли

- **robots.txt** — 200, `text/plain`, абсолютный `Sitemap:`. `Host` Яндекс не поддерживает с 2018 (заменён 301 на главное зеркало), `Crawl-delay` не учитывает с 22.02.2018. Не закрывать CSS/JS и картинки. Disallow прячет `noindex` и canonical. (yandex.ru/support/webmaster/ru/controlling-robot/robots-txt)
- **robots.txt по стандарту RFC 9309** (общее для всех роботов): робот берёт группу со своим именем, а если её нет — `*`; одноимённые группы сливаются, но группа робота с `*` не складывается. Побеждает самое длинное совпадение пути, при равной длине — Allow. Разбирается не меньше 500 КиБ, кэш до 24 часов. Яндекс то же пишет прямо: `User-agent: Yandex` (все роботы Яндекса) отменяет `*`, а группа конкретного робота (`YandexBot` — основной индексирующий) отменяет для него и `Yandex`, и `*` (сверено 29.11.2026). Расширения Яндекса (Clean-param, устаревшие Host и Crawl-delay) — отдельно от стандарта. (rfc-editor.org/rfc/rfc9309; yandex.ru/support/webmaster/ru/robot-workings/user-agent)
- **Ответ robots.txt не 200.** RFC 9309: 4xx — можно обходить всё; 5xx и сетевые ошибки — полный запрет, после 30 дней недоступности — по кэшу или как отсутствующий. Google (сверено 29.11.2026): 4xx, кроме 429, — «файла нет»; 5xx — первые 12 часов обход остановлен, затем до 30 дней последняя удачная копия; про 429 явной строки нет. Яндекс: «если ответ не 200, сайт считается открытым для индексирования»; отдельного описания 5xx в справке нет. Вывод для аудита: требовать 200, не полагаться на поведение при ошибке. (developers.google.com/crawling/docs/robots-txt/robots-txt-spec; yandex.ru/support/webmaster/ru/controlling-robot/robots-txt)
- **Clean-param** — только Яндекс; синтаксис `Clean-param: p1&p2 [путь]`; Яндекс сам отбрасывает `utm_*`, `ysclid`, `yrclid`. С 11.12.2025 в Вебмастере есть «Настройка GET-параметров» — при противоречии побеждает правило, запрещающее индексацию. Склеивает параметризованные адреса с основным — не применять к страницам, которые должны индексироваться. (yandex.ru/support/webmaster/ru/robot-workings/clean-param; webmaster.yandex.ru/blog/clean-param)
- **canonical** — у Яндекса рекомендация; игнорируется при чужом домене/поддомене, цепочке, нескольких canonical, сильном различии контента; между http и https не работает (нужен 301/302). У Google сила сигналов: редирект > canonical > sitemap. Самоссылающийся абсолютный canonical на индексируемых страницах. Не совмещать с `noindex`. (yandex.ru/support/webmaster/ru/robot-workings/canonical; developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- **Фильтры и фасеты** — Google: либо закрыть в robots.txt, либо индексировать по правилам (404 для пустых комбинаций); canonical/nofollow «менее эффективны в долгосрочной перспективе». Срез списка без собственного текста — дубль; индексировать только с уникальными заголовком, H1 и абзацем. (developers.google.com/crawling/docs/faceted-navigation)
- **Редиректы** — Яндекс: 301/308 постоянные, 302/303/307 временные, мета-refresh — временный; держать постоянный редирект не меньше 6 месяцев. Google: 301/308 — сильный сигнал, до 10 переходов. (yandex.ru/support/webmaster/ru/robot-workings/managing-redirects)
- **Коды ответа** — 4xx выводит из индекса; 200 со «страница не найдена» — soft 404; 429/5xx замедляют обход.
- **Sitemap** — ≤50 МБ и ≤50 000 URL на файл; `changefreq`/`priority` Google игнорирует; `lastmod` — только честная дата изменения содержимого, иначе не указывать; только канонические адреса с 200. (developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- **IndexNow** — Яндекс и Bing, не Google; для маленького сайта достаточно «Переобхода страниц» в Вебмастере (3–7 дней). (yandex.ru/support/webmaster/ru/indexing-options/index-now)
- **Лимиты** — Googlebot читает первые 2 МБ HTML с заголовками (блог Google, март 2026); Яндекс: ответ ≤3 с, страница ≤10 МБ. (developers.google.com/search/blog/2026/03/crawler-blog-post; yandex.ru/support/webmaster/ru/indexing-options/server-response)
- **Исключённые страницы** в Вебмастере на позиции не влияют, квот на индекс нет, решение автоматическое и может «мигать». ИКС на ранжирование не влияет (обновление 27.02.2026).

## Причины исключения в Яндекс Вебмастере (сверено 29.11.2026)

Разбирать исключённые надо по причинам, а не общим числом. Статус в интерфейсе — код в выгрузке — код в API, если отличается:

| Статус | Выгрузка | API | Что делать |
|---|---|---|---|
| Малоценная или маловостребованная | LOW_DEMAND | LOW_QUALITY | см. ниже |
| Дубль | DUPLICATE | | склеить: 301, canonical, Clean-param |
| Неканоническая | NOT_CANONICAL | | норма, если canonical поставлен намеренно |
| Clean-param | CLEAN_PARAMS | | норма |
| Редирект | REDIRECT_NOTSEARCHABLE | | норма для старых адресов |
| Запрещено элементом noindex | META_NO_INDEX | NO_INDEX | проверить, что намеренно |
| Запрет в robots.txt (страница / сайт) | ROBOTS_TXT_ERROR / ROBOTS_HOST_ERROR | ROBOTS_URL_ERROR | проверить, что намеренно |
| Ошибка HTTP / подключения / не удалось скачать | HTTP_ERROR / HOST_ERROR / PARSER_ERROR | | техника: коды ответа, доступность, размер |
| Неглавный адрес (зеркало) | NOT_MAIN_MIRROR | | норма для зеркал |
| Статус неизвестен | OTHER | | ждать следующего обхода |

Только в API есть ещё NOTHING_FOUND. Коды выгрузки и API на живом аккаунте не сверялись — при первом использовании проверь по ответу.

**«Малоценная» и «маловостребованная» — один статус, но два разных случая** с разным лечением (yandex.ru/support/webmaster/ru/site-indexing/low-demand). Малоценная — дубль или роботу не виден контент (текст в картинках, в JS, во фрейме, пустой title и h1): чинить технику или закрыть страницу (canonical, Clean-param, 301, noindex). Маловостребованная — контент есть, но запросов под него нет: менять содержание под реальные запросы («Подбор слов» в Wordstat) или принять, что страница нужна не поиску. Различает их агент по самой странице: виден ли текст в `sitecheck.py` (`text_chars`), не дубль ли она.

## Метаданные и сниппет

- **title / description** — жёстких лимитов ни у Яндекса, ни у Google нет («по ширине экрана»); 60/160 — конвенция инструментов. Главное слово в начале, бренд в конце через разделитель; description не повторяет title. Ориентир видимости: заголовок ~60–70 знаков, описание в Google ~150–160 (две строки), Яндекс показывает больше. (yandex.ru/support/webmaster/ru/search-results/title; developers.google.com/search/docs/appearance/title-link)
- **Название сайта в Google** берётся из `WebSite` (`name`, `alternateName`, `url`) на главной, `og:site_name` и `<title>`; без этого поддомен подписывается основным доменом. (developers.google.com/search/docs/appearance/site-names)
- **Фавикон для Яндекса** — SVG или PNG 120×120 (также 32/16), ссылка в `<head>` главной, 200 без редиректа; в выдаче примерно через 2 недели. (yandex.ru/support/webmaster/ru/search-results/favicon)
- **Open Graph** — `og:title`, `og:description`, абсолютный `og:image` (1200×630 для горизонтальной обложки) с `width/height/alt`, `og:url`, `og:site_name`, `og:locale`. Мессенджеры кэшируют картинку по адресу.
- `meta keywords` Google не учитывает; у Яндекса «может влиять», эффект не доказан.

## Разметка

- Яндекс: разметка на ранжирование не влияет, сниппеты модерируются, ~2 недели. Поддерживает Schema.org Movie, BreadcrumbList (≤3 элементов, без главной), Open Graph; валидатор в Вебмастере. Отдельной страницы для Person/Review в справке нет.
- Google: Review snippet для Movie поддерживается; запрет self-serving касается LocalBusiness/Organization. `AggregateRating` требует числа голосов — одну оценку размечать как `Review` с `author: Person`, `reviewRating`, `bestRating/worstRating`. Movie carousel — только мобильные, нужна страница-список с `ItemList`. `ProfilePage` + `Person` + `sameAs` — для автора/бренда. FAQ rich result выключен 07.05.2026, HowTo раньше; ряд типов снят в 2025 — проверить актуальный список. (developers.google.com/search/docs/appearance/structured-data/*)
- JSON-LD рендерить сервером, экранировать `<` (как `\u003c`), проверять по view-source.

## Скорость и мобильность

- Core Web Vitals (Google, p75 мобильный): LCP ≤2,5 с, INP ≤200 мс, CLS ≤0,1; TTFB ≤0,8 с — ориентир. Яндекс CWV не публикует: скорость — «показатель качества», смотреть Метрику и Вебмастер. (web.dev/articles/defining-core-web-vitals-thresholds)
- Картинки: WebP/AVIF, `srcset`, размеры заданы, LCP-картинка без `lazy`, осмысленный `alt`. Не закрывать оптимизатор картинок фреймворка в robots.
- Адаптивность: viewport, без горизонтальной прокрутки на 320 px, цели нажатия ≥48 px (Lighthouse).

## Контент и ИИ-тексты

- Google: ИИ-текст не запрещён; нарушение — scaled content abuse (масса страниц без добавленной ценности). Рекомендует раскрывать, как создан контент. (developers.google.com/search/docs/fundamentals/using-gen-ai-content)
- Яндекс: нейросети не негативный фактор, если текст качественный и проверен; «ЭПОС» — экспертность, полезность, оригинальность, содержательность. Каталоги без своих текстов и малоинформативные фильтры — признаки некачественного сайта. (webmaster.yandex.ru/blog/updating-search-algorithms-and-high-quality-content-on-websites; yandex.ru/support/webmaster/ru/epos)

## ИИ-поиск (сверено 29.11.2026)

- **Боты раздельно: обучение и поиск.** Политика по ним — решение владельца, по умолчанию всё разрешено. OpenAI: `GPTBot` — обучение, `OAI-SearchBot` — поиск ChatGPT, `ChatGPT-User` — запрос человека (robots.txt к нему «может не применяться»). Anthropic: `ClaudeBot` — обучение, `Claude-SearchBot` — поиск, `Claude-User` — запрос человека. Perplexity: `PerplexityBot` — поиск, не обучение; `Perplexity-User` robots.txt в основном не соблюдает. Apple: `Applebot-Extended` — запрет обучения. (platform.openai.com/docs/bots; support.claude.com/en/articles/8896518; docs.perplexity.ai/guides/bots; support.apple.com/en-us/119829)
- **Google.** `Google-Extended` — токен без своего робота: управляет обучением Gemini и использованием вне Поиска, на Поиск, AI Overviews и AI Mode не влияет. Показ в AI Overviews, AI Mode и Discover — переключатель в Search Console (с 31.08.2026) и обычные `nosnippet`, `data-nosnippet`, `max-snippet`, `noindex`. Особых оптимизаций и файлов для ИИ-обзоров Google не требует: страница должна быть в индексе и пригодна для сниппета. (developers.google.com/search/docs/appearance/ai-features; developers.google.com/crawling/docs/google-extended)
- **Яндекс.** Отдельного робота и запрета для обучения YandexGPT в справке нет. `YandexAdditional` и `YandexAdditionalBot` ограничивают показ в быстрых ответах и в Алисе AI; `*` они не читают — нужна своя группа; действует через 2–14 дней. Отчёт «Видимость сайта в Алисе AI» в Вебмастере: доля упоминаний, примеры запросов и страниц, данные за 3 месяца, раз в неделю, только по запросам, где сайт уже высоко. (yandex.ru/support/webmaster/ru/service/alice-answers)
- **Гипотезы, не нормы:** присутствие в индексе Bing или Brave как замена видимости в ИИ-ответах; `llms.txt` (не вредит, но не ранжирует); «оптимальная длина абзаца для ИИ». Видимость в ИИ меряется по конкретным запросам и с оговоркой о малой выборке.

## По типу сайта (включать только для своего)

- **Многоязычность.** Яндекс поддерживает `<link rel="alternate" hreflang>` в `<head>`: коды ISO 639-1 и ISO 3166-1 (или ISO 3166-2:RU), `x-default`, ссылки взаимные; hreflang в карте сайта Яндекс больше не поддерживает; это рекомендация, не директива. (yandex.ru/support/webmaster/ru/yandex-indexing/locale-pages)
- **Локальный бизнес.** Карточка в Яндекс Бизнесе — бесплатно, модерация до 3 дней, нужен реальный адрес; одинаковые название, адрес и телефон на сайте, в карточках и каталогах. (yandex.ru/support/business-priority/ru/add-company/add-org)
- **Магазин.** «Товары и цены» в Вебмастере закрыты: товарный YML-фид подаётся в кабинет Яндекс Товаров; в Вебмастере остались «Товарный сниппет» и «Поиск по товарам». Разметка `Product` с `offers` (цена, наличие) — по видимым на странице данным. (yandex.ru/support/merchants/ru/connect/feed-load; yandex.ru/support/webmaster/ru/search-appearance/product)
- **Программные страницы.** Тест подмены — если заменить название сущности и страница осталась осмысленной для другой, она шаблонная; запуск пачками, проверка индексации и «малоценных» выборкой. Эвристика из обзора чужих скиллов, не норма поисковика.
- **Миграция.** Карта «старый адрес → новый» до переезда, 301 одним шагом, редирект держать не меньше 6 месяцев (у Яндекса), карта сайта с новыми адресами, переобход.

## Мифы и устаревшее

Турбо-страницы (закрыты 01.04.2025); `Host`; Clean-param для Google; `changefreq`/`priority`; «ИКС влияет на позиции»; «исключённые страницы вредят»; «Яндекс использует CWV»; «лимит HTML Googlebot 15 МБ»; «ЧПУ обязательно» (рекомендация, не требование); FAQ-разметка ради сниппета; canonical вместо 301 между http и https; «Товары и цены» в Вебмастере (закрыты, фид — в Яндекс Товары); раздельные статусы «малоценная» и «маловостребованная» (статус один); составные баллы SEO 0–100.

## Фреймворки

- **Next.js App Router (15–16):** `app/robots.ts`, `app/sitemap.ts` (`MetadataRoute`, поле `other` для `Clean-param`), `generateMetadata`, `metadata.verification` (выводит `yandex-verification` и `google-site-verification`), `alternates.canonical` при `metadataBase`; страничный `openGraph` заменяет корневой целиком. Стриминг метаданных: для ботов из `htmlLimitedBots` (по умолчанию есть `yandex`, Google-боты, соцсети) `<head>` отдаётся целиком. `permanentRedirect` даёт 308 в теле страницы до Suspense, в `generateMetadata` не вызывается. Карта сайта на запрос — `export const dynamic = 'force-dynamic'`. Иконки — `app/icon.svg`, `app/apple-icon.png`, `app/favicon.ico`. Свежая копия без `.next` требует `next typegen` перед `tsc`.

## Дополнения 30.11.2026 (аудит личного блога)

- **Яндекс Вебмастер — сбой осень 2026:** с 11.10 сервис был недоступен, к 23.11 вернулась часть отчётов; «Файлы Sitemap», «Переобход», «Обход по счётчикам» могут работать только на чтение. Данные за 11.10–23.11 неполные — не считать падением. (webmaster.yandex.ru/blog)
- **Favicon Google:** форматы без SVG (с 28.08.2026) — ICO/PNG ≥48 px.
- **Course info** выведен Google (2025), Course list — только английский; **Event** — не для онлайн без места.
- **Hugo ≥0.146:** встроенные шаблоны без `_internal/`; встроенный `schema.html` — микроданные, не JSON-LD; `opengraph.html` не выводит `og:image:width/alt`; `enableRobotsTXT` по умолчанию false; lastmod без git = front matter `lastmod` или `date`.
- **Google и ИИ (15.05.2026):** llms.txt, «чанкинг», особая разметка для ИИ не нужны; важен «non-commodity content».
