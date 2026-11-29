# Нормы Яндекса и Google (сверено по первоисточникам 29.11.2026)

Отправная точка для исследователя: перепроверить свежесть, не искать заново. Даты в скобках — когда источник был сверен.

## Индексация и дубли

- **robots.txt** — 200, `text/plain`, абсолютный `Sitemap:`. `Host` Яндекс не поддерживает с 2018 (заменён 301 на главное зеркало). Не закрывать CSS/JS и картинки. Disallow прячет `noindex` и canonical. (yandex.ru/support/webmaster/ru/controlling-robot/robots-txt)
- **Clean-param** — только Яндекс; синтаксис `Clean-param: p1&p2 [путь]`; Яндекс сам отбрасывает `utm_*`, `ysclid`, `yrclid`. С 11.12.2025 в Вебмастере есть «Настройка GET-параметров» — при противоречии побеждает правило, запрещающее индексацию. Склеивает параметризованные адреса с основным — не применять к страницам, которые должны индексироваться. (yandex.ru/support/webmaster/ru/robot-workings/clean-param; webmaster.yandex.ru/blog/clean-param)
- **canonical** — у Яндекса рекомендация; игнорируется при чужом домене/поддомене, цепочке, нескольких canonical, сильном различии контента; между http и https не работает (нужен 301/302). У Google сила сигналов: редирект > canonical > sitemap. Самоссылающийся абсолютный canonical на индексируемых страницах. Не совмещать с `noindex`. (yandex.ru/support/webmaster/ru/robot-workings/canonical; developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- **Фильтры и фасеты** — Google: либо закрыть в robots.txt, либо индексировать по правилам (404 для пустых комбинаций); canonical/nofollow «менее эффективны в долгосрочной перспективе». Срез списка без собственного текста — дубль; индексировать только с уникальными заголовком, H1 и абзацем. (developers.google.com/crawling/docs/faceted-navigation)
- **Редиректы** — Яндекс: 301/308 постоянные, 302/303/307 временные, мета-refresh — временный; держать постоянный редирект не меньше 6 месяцев. Google: 301/308 — сильный сигнал, до 10 переходов. (yandex.ru/support/webmaster/ru/robot-workings/managing-redirects)
- **Коды ответа** — 4xx выводит из индекса; 200 со «страница не найдена» — soft 404; 429/5xx замедляют обход.
- **Sitemap** — ≤50 МБ и ≤50 000 URL на файл; `changefreq`/`priority` Google игнорирует; `lastmod` — только честная дата изменения содержимого, иначе не указывать; только канонические адреса с 200. (developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- **IndexNow** — Яндекс и Bing, не Google; для маленького сайта достаточно «Переобхода страниц» в Вебмастере (3–7 дней). (yandex.ru/support/webmaster/ru/indexing-options/index-now)
- **Лимиты** — Googlebot читает первые 2 МБ HTML с заголовками (блог Google, март 2026); Яндекс: ответ ≤3 с, страница ≤10 МБ. (developers.google.com/search/blog/2026/03/crawler-blog-post; yandex.ru/support/webmaster/ru/indexing-options/server-response)
- **Исключённые страницы** в Вебмастере на позиции не влияют; «малоценные» — автоматическая оценка (тонкие страницы, дубли, пагинация). ИКС на ранжирование не влияет (обновление 27.02.2026).

## Метаданные и сниппет

- **title / description** — жёстких лимитов ни у Яндекса, ни у Google нет («по ширине экрана»); 60/160 — конвенция инструментов. Главное слово в начале, бренд в конце через разделитель; description не повторяет title. Ориентир видимости: заголовок ~60–70 знаков, описание в Google ~150–160 (две строки), Яндекс показывает больше. (yandex.ru/support/webmaster/ru/search-results/title; developers.google.com/search/docs/appearance/title-link)
- **Название сайта в Google** берётся из `WebSite` (`name`, `alternateName`, `url`) на главной, `og:site_name` и `<title>`; без этого поддомен подписывается основным доменом. (developers.google.com/search/docs/appearance/site-names)
- **Фавикон для Яндекса** — SVG или PNG 120×120 (также 32/16), ссылка в `<head>` главной, 200 без редиректа; в выдаче примерно через 2 недели. (yandex.ru/support/webmaster/ru/search-results/favicon)
- **Open Graph** — `og:title`, `og:description`, абсолютный `og:image` (1200×630 для горизонтальной обложки) с `width/height/alt`, `og:url`, `og:site_name`, `og:locale`. Мессенджеры кэшируют картинку по адресу.
- `meta keywords` Google не учитывает; у Яндекса «может влиять», эффект не доказан.

## Разметка

- Яндекс: разметка на ранжирование не влияет, сниппеты модерируются, ~2 недели. Поддерживает Schema.org Movie, BreadcrumbList (≤3 элементов, без главной), Open Graph; валидатор в Вебмастере. Отдельной страницы для Person/Review в справке нет.
- Google: Review snippet для Movie поддерживается; запрет self-serving касается LocalBusiness/Organization. `AggregateRating` требует числа голосов — одну оценку размечать как `Review` с `author: Person`, `reviewRating`, `bestRating/worstRating`. Movie carousel — только мобильные, нужна страница-список с `ItemList`. `ProfilePage` + `Person` + `sameAs` — для автора/бренда. FAQ rich result выключен 07.05.2026, HowTo раньше; ряд типов снят в 2025 — проверить актуальный список. (developers.google.com/search/docs/appearance/structured-data/*)
- JSON-LD рендерить сервером, экранировать `<` (как `<`), проверять по view-source.

## Скорость и мобильность

- Core Web Vitals (Google, p75 мобильный): LCP ≤2,5 с, INP ≤200 мс, CLS ≤0,1; TTFB ≤0,8 с — ориентир. Яндекс CWV не публикует: скорость — «показатель качества», смотреть Метрику и Вебмастер. (web.dev/articles/defining-core-web-vitals-thresholds)
- Картинки: WebP/AVIF, `srcset`, размеры заданы, LCP-картинка без `lazy`, осмысленный `alt`. Не закрывать оптимизатор картинок фреймворка в robots.
- Адаптивность: viewport, без горизонтальной прокрутки на 320 px, цели нажатия ≥48 px (Lighthouse).

## Контент и ИИ-тексты

- Google: ИИ-текст не запрещён; нарушение — scaled content abuse (масса страниц без добавленной ценности). Рекомендует раскрывать, как создан контент. (developers.google.com/search/docs/fundamentals/using-gen-ai-content)
- Яндекс: нейросети не негативный фактор, если текст качественный и проверен; «ЭПОС» — экспертность, полезность, оригинальность, содержательность. Каталоги без своих текстов и малоинформативные фильтры — признаки некачественного сайта. (webmaster.yandex.ru/blog/updating-search-algorithms-and-high-quality-content-on-websites; yandex.ru/support/webmaster/ru/epos)

## Мифы и устаревшее

Турбо-страницы (закрыты 01.04.2025); `Host`; Clean-param для Google; `changefreq`/`priority`; «ИКС влияет на позиции»; «исключённые страницы вредят»; «Яндекс использует CWV»; «лимит HTML Googlebot 15 МБ»; «ЧПУ обязательно» (рекомендация, не требование); FAQ-разметка ради сниппета; canonical вместо 301 между http и https.

## Фреймворки

- **Next.js App Router (15–16):** `app/robots.ts`, `app/sitemap.ts` (`MetadataRoute`, поле `other` для `Clean-param`), `generateMetadata`, `metadata.verification` (выводит `yandex-verification` и `google-site-verification`), `alternates.canonical` при `metadataBase`; страничный `openGraph` заменяет корневой целиком. Стриминг метаданных: для ботов из `htmlLimitedBots` (по умолчанию есть `yandex`, Google-боты, соцсети) `<head>` отдаётся целиком. `permanentRedirect` даёт 308 в теле страницы до Suspense, в `generateMetadata` не вызывается. Карта сайта на запрос — `export const dynamic = 'force-dynamic'`. Иконки — `app/icon.svg`, `app/apple-icon.png`, `app/favicon.ico`. Свежая копия без `.next` требует `next typegen` перед `tsc`.
