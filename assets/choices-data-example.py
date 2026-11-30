"""Пример сборщика страницы выбора (скилл seo-audit, шаг 9).

Сборщик кладёт данные в choices-template.html вместо /*__DATA__*/ и пишет choices.html в папку аудита.
Живые заголовки и описания снимите с сайта заранее (title, description, og:image, h1, дата) — в pages-live.json.

Структура пункта:
  id      — уникальный ключ (решения хранятся в localStorage по нему)
  tier    — приоритет: 'now' (решить сейчас), 'posts' (с поисковым потенциалом),
            'later' (можно по умолчанию, есть кнопка «принять рекомендации»), 'done' (уже решено)
  kind    — 'page' / 'post' (макеты выдачи Google и Яндекса + превью Telegram),
            'block' (макет блока в тексте; текст: 'строка1|строка2', ссылки <a>…</a>;
                     mock={position:'top'|'bottom', title, text} — кусок поста вокруг блока),
            'rule' (правило без макета; id 'g-suffix' и 'g-ogtitle' управляют припиской имени и og:title)
  why     — «почему это важно»: что изменится для человека и поисковика, простыми словами
  stats   — цифры: входы из аналитики, реальные запросы, частоты Wordstat (честно, с оговорками)
  options — варианты O(v, текст, q, clear, dist, пояснение); q/clear/dist: 'y' | 'm' | 'n'
            (слова поиска / понятно из выдачи / не путается с тёзками и соседними страницами);
            «влезает в Google» считается сам по ширине (Arial 20 px ≈ 600 px)
  rec     — рекомендованный вариант, recWhy — почему именно он, а не другие
  descOptions / descRec — варианты описания (по желанию)
  url, crumb, cur, desc, img, date — для макетов
DATA.prev — решения владельца из прошлых выгрузок (подставляются при первом открытии).
"""
import json, pathlib

def O(v, t, q, clear, dist, why):
    return dict(v=v, t=t, marks=dict(q=q, clear=clear, dist=dist), why=why)

NAME = 'Имя Фамилия'
items = [
  dict(id='p-home', tier='now', kind='page', url='/', crumb='', label='Главная',
       cur=NAME, desc='Текущее описание', img='https://example.com/og.jpg', date='',
       why='Главная — первая страница входа; сейчас заголовок — только имя, а оно занято тёзками.',
       stats='Запросы из аналитики: «имя фамилия исследователь» (6 визитов) …',
       options=[O('a', f'{NAME} — род занятий', 'y', 'y', 'y', 'Короткий, ловит запросы «имя + род занятий».'),
                O('cur', NAME, 'n', 'n', 'n', 'Только имя — теряется среди тёзок.')],
       rec='a', recWhy='Слова реальных запросов в начале, влезает в выдачу.'),
]
DATA = dict(items=items, name=NAME, shortName='Фамилия', prev={})
tpl = pathlib.Path(__file__).with_name('choices-template.html').read_text()
tpl = tpl.replace('SITE_DOMAIN', 'example.com').replace('SITE_FAVICON', 'https://example.com/favicon.svg').replace('STORAGE_KEY', 'example-seo-choices')
pathlib.Path('choices.html').write_text(tpl.replace('/*__DATA__*/', 'const DATA = ' + json.dumps(DATA, ensure_ascii=False) + ';'))
print('choices.html')
