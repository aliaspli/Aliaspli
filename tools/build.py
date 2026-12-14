#!/usr/bin/env python3
"""Generate aliaspli.com (EN + AR).

Run from the repository root:  python3 tools/build.py .
Edit articles, statements and press items in WORK below; both languages update together.
Page text lives in en_*/ar_* functions, styles in tools/main.css. --preview writes explicit index.html links."""
import json, os, sys, html

OUT = sys.argv[1]
PREVIEW = '--preview' in sys.argv
SITE = 'https://aliaspli.com/'
UPDATED = '2026-12-14'
HERE = os.path.dirname(os.path.abspath(__file__))
e = html.escape

PATHS = {'en': {'home': '', 'about': 'about/', 'work': 'work/', 'contact': 'contact/', 'privacy': 'privacy/'},
         'ar': {'home': 'ar/', 'about': 'ar/about/', 'work': 'ar/work/', 'contact': 'ar/contact/', 'privacy': 'ar/privacy/'}}

def rel(cur, target):
    t = target + ('index.html' if PREVIEW else '')
    return ('../' * cur.count('/') + t) or './'

def asset(cur, name):
    return '../' * cur.count('/') + name

ICJ = 'https://www.icj.org/resource/the-cost-of-eu-libya-migration-cooperation-egregious-human-rights-violations-against-migrants-refugees-and-asylum-seekers/'
CF_MITIGA = 'https://www.ceasefire.org/from-mitiga-to-the-hague-what-does-the-el-hishri-case-mean-for-libyas-victims/'
CF_AUTHOR = 'https://www.ceasefire.org/author/ali/'
MINBAR = 'https://en.minbarlibya.org/2026/02/22/why-power-fears-civil-society-in-libya/'
UNPRESS = 'https://press.un.org/en/2024/sc15938.doc.htm'
JINFO = 'https://www.justiceinfo.net/en/155092-gaddafis-death-last-nail-icc-coffin.html'
CICC_HISHRI = 'https://coalitionfortheicc.org/node/3825'

# ---------------------------------------------------------------- icons
import re as _re
_ICD = os.path.join(HERE, 'icons')
_ICC = {}
def ic(name, brand=False, cls=''):
    key = (name, brand, cls)
    if key in _ICC: return _ICC[key]
    if brand:
        src = open(f'{_ICD}/simple/{name}.svg').read()
        path = _re.search(r'<path d="([^"]+)"', src).group(1)
        out = f'<svg class="ic ic-b {cls}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="{path}"/></svg>'
    else:
        src = open(f'{_ICD}/lucide/{name}.svg').read()
        body = src.split('>', 2)[2] if src.startswith('<!--') else src.split('>', 1)[1]
        body = body.rsplit('</svg>', 1)[0]
        body = ' '.join(body.split())
        out = (f'<svg class="ic {cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
               f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{body}</svg>')
    _ICC[key] = out
    return out
ARROW = lambda: ic('arrow-right', cls='flip')
OUTARR = lambda: ic('arrow-up-right', cls='flip')

# ---------------------------------------------------------------- links
AJ_MAY = 'https://www.aljazeera.net/blogs/2026/5/19/%d8%a7%d9%84%d9%87%d9%8a%d8%b4%d8%b1%d9%8a-%d9%81%d9%8a-%d9%84%d8%a7%d9%87%d8%a7%d9%8a-%d8%a8%d8%af%d8%a7%d9%8a%d8%a9-%d8%b3%d9%82%d9%88%d8%b7-%d8%a7%d9%84%d8%a5%d9%81%d9%84%d8%a7%d8%aa-%d9%85%d9%86'
AJ_FEB = 'https://www.aljazeera.net/blogs/2026/2/10/%d9%82%d8%aa%d9%84-%d8%a7%d9%84%d9%85%d8%b7%d9%84%d9%88%d8%a8%d9%8a%d9%86-%d9%88%d8%a7%d8%ba%d8%aa%d9%8a%d8%a7%d9%84-%d8%a7%d9%84%d8%b9%d8%af%d8%a7%d9%84%d8%a9-%d9%81%d9%8a'
AJ_AUTHOR = 'https://www.aljazeera.net/author/%D8%B9%D9%84%D9%8A-%D8%A7%D9%84%D8%B9%D8%B3%D8%A8%D9%84%D9%8A'
ARABY = 'https://www.alaraby.co.uk/author/60455'
ARABI21 = 'https://arabi21.com/s/1cRWr'
OMCT = 'https://omct.org/en/resources/blog/libya-call-for-justice-for-enforced-disappearance-victims'
CICC = 'https://coalitionfortheicc.org/node/3813'
ARABNEWS = 'https://www.arabnews.com/node/2583338/middle-east'
LCW_ANNUAL_EN = 'https://lcw.ngo/en/p/126pn'
LCW_ANNUAL_AR = 'https://lcw.ngo/wp-content/uploads/2026/04/%D8%A7%D9%84%D8%AA%D9%82%D8%B1%D9%8A%D8%B1-%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A-2025-%E2%80%93-%D9%84%D9%8A%D8%A8%D9%8A%D8%A7-%E2%80%93-%D8%A7%D9%84%D8%A7%D9%86%D9%82%D8%B3%D8%A7%D9%85-%D9%8A%D9%83%D8%B1%D9%91%D8%B3-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D9%87%D8%A7%D9%83%D8%A7%D8%AA-%D9%88%D9%8A%D9%82%D9%88%D9%91%D8%B6-%D8%A7%D9%84%D9%85%D8%AD%D8%A7%D8%B3%D8%A8%D8%A9-%E2%80%93-%D8%B1%D8%B5%D8%AF-%D8%A7%D9%84%D8%AC%D8%B1%D8%A7%D8%A6%D9%85-%D9%81%D9%8A-%D9%84%D9%8A%D8%A8%D9%8A%D8%A7.pdf'

SAME_AS = ["https://aliaspli.com/", "https://aliaspli.com/ar/", "https://aliaspli.me/",
           "https://www.wikidata.org/wiki/Q136680124", "https://orcid.org/0009-0000-8653-0384",
           "https://scholar.google.com/citations?user=PsMvNR0AAAAJ", "https://zenodo.org/records/17635401",
           "https://x.com/aliaspli", "https://www.linkedin.com/in/aliaspli", "https://www.instagram.com/aliaspli",
           "https://www.facebook.com/aliaspli", "https://bsky.app/profile/aliaspli.com", "https://linktr.ee/aliaspli",
           "https://medium.com/@aliaspli", AJ_AUTHOR, ARABY, "https://www.ceasefire.org/author/ali/"]
ALT = ["Ali Omar", "Ali Omar Alaspli", "Ali Al-Asbali", "Ali Al Asbali", "Ali Alasbali", "Ali Al Aspli",
       "Ali Al-Aspli", "Ali Alasabli", "Ali Alasabali", "Ali Al-Sabli", "Ali Alsabali", "علي العسبلي", "علي عمر"]

PROFILES = [('LinkedIn', 'LinkedIn', 'https://www.linkedin.com/in/aliaspli', 'linkedin.com/in/aliaspli'),
            ('X', 'X', 'https://x.com/aliaspli', 'x.com/aliaspli'),
            ('Bluesky', 'Bluesky', 'https://bsky.app/profile/aliaspli.com', 'bsky.app/profile/aliaspli.com'),
            ('Facebook', 'فيسبوك', 'https://www.facebook.com/aliaspli', 'facebook.com/aliaspli'),
            ('Instagram', 'إنستغرام', 'https://www.instagram.com/aliaspli', 'instagram.com/aliaspli'),
            ('Medium', 'Medium', 'https://medium.com/@aliaspli', 'medium.com/@aliaspli'),
            ('Linktree', 'Linktree', 'https://linktr.ee/aliaspli', 'linktr.ee/aliaspli')]

T = {
 'en': dict(dir='ltr', locale='en_GB', name='Ali Alaspli', skip='Skip to content', other='العربية',
            menu=[('home', 'Home'), ('about', 'About'), ('work', 'Work'), ('contact', 'Contact')],
            foot=[('about', 'About'), ('work', 'Work'), ('contact', 'Contact'), ('privacy', 'Privacy')],
            lcw='https://lcw.ngo/en/', lcwname='Libya Crimes Watch'),
 'ar': dict(dir='rtl', locale='ar_LY', name='علي العسبلي', skip='انتقل إلى المحتوى', other='English',
            menu=[('home', 'الرئيسية'), ('about', 'التعريف'), ('work', 'أعمال'), ('contact', 'التواصل')],
            foot=[('about', 'التعريف'), ('work', 'أعمال'), ('contact', 'التواصل'), ('privacy', 'الخصوصية')],
            lcw='https://lcw.ngo/', lcwname='رصد الجرائم في ليبيا'),
}
META = {
 ('en','work'): ('Work | Ali Alaspli (Ali Omar)',
   'Articles, statements to the UN and the ICC, institutional reports and press coverage by and about Ali Alaspli (Ali Omar), with dates, publishers and links.'),
 ('ar','work'): ('أعمال | علي العسبلي (علي عمر)',
   'مقالات علي العسبلي (علي عمر) وبياناته أمام الأمم المتحدة والمحكمة الجنائية الدولية، وتقارير مؤسسية وتغطيات صحفية، مع التواريخ والناشرين والروابط.'),
 ('en','home'): ('Ali Alaspli (Ali Omar) | Libyan human rights defender',
   'Ali Alaspli (Ali Omar), Libyan human rights defender, writer and former prisoner of conscience. Founder and director of Libya Crimes Watch, based in the UK.'),
 ('en','about'): ('About Ali Alaspli (Ali Omar)',
   'Biography of Ali Alaspli (Ali Omar): human rights work in Libya since 2011, Libya Crimes Watch, the UN Security Council, the ICC and his writing.'),
 ('en','contact'): ('Contact | Ali Alaspli', 'How to reach Ali Alaspli (Ali Omar): email, WhatsApp and his profiles on LinkedIn, X, Bluesky and other platforms.'),
 ('en','privacy'): ('Privacy and legal notice | Ali Alaspli', 'Privacy policy and legal notice for aliaspli.com, the personal website of Ali Alaspli.'),
 ('ar','home'): ('علي العسبلي (علي عمر) | مدافع ليبي عن حقوق الإنسان',
   'علي العسبلي (علي عمر)، مدافع ليبي عن حقوق الإنسان وكاتب وسجين رأي سابق، مؤسس منظمة رصد الجرائم في ليبيا ومديرها، ويقيم في المملكة المتحدة.'),
 ('ar','about'): ('التعريف بعلي العسبلي (علي عمر)',
   'سيرة علي العسبلي (علي عمر): العمل الحقوقي في ليبيا منذ 2011، ومنظمة رصد الجرائم في ليبيا، ومجلس الأمن والمحكمة الجنائية الدولية، والكتابة.'),
 ('ar','contact'): ('التواصل | علي العسبلي', 'طرق التواصل مع علي العسبلي (علي عمر): البريد الإلكتروني وواتساب وحساباته على LinkedIn وX وBluesky وغيرها.'),
 ('ar','privacy'): ('الخصوصية والإشعار القانوني | علي العسبلي', 'سياسة الخصوصية والإشعار القانوني لموقع aliaspli.com، الموقع الشخصي لعلي العسبلي.'),
}

# ---------------------------------------------------------------- building blocks
def g(id_, label, inner, cls=''):
    return f'<section class="g rv{(" " + cls) if cls else ""}" id="{id_}" aria-labelledby="{id_}-h"><h2 id="{id_}-h">{label}</h2><div class="c">{inner}</div></section>'

def items(rows, icons=None):
    out = []
    for i, (d, t, s, url) in enumerate(rows):
        title = f'<a class="t" href="{url}" target="_blank" rel="noopener">{t}</a>' if url else f'<span class="t">{t}</span>'
        badge = f'<span class="ib">{ic(icons[i])}</span>' if icons else ''
        out.append(f'<li{" class=\"has-i\"" if icons else ""}>{badge}<div><span class="d">{d}</span>{title}<span class="s">{s}</span></div></li>')
    return '<ul class="list">' + ''.join(out) + '</ul>'

def pairs(rows):
    return '<ul class="pair">' + ''.join(f'<li><span class="k">{k}</span><span class="v">{v}</span></li>' for k, v in rows) + '</ul>'

def ext(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener me">{text}</a>'

MEDIA_EN = "<div class=\"biobox\"><p class=\"label\">Short, about 50 words</p><p>Ali Alaspli (also known as Ali Omar) is a Libyan human rights defender and writer, and the founder and director of Libya Crimes Watch. A former prisoner of conscience, he has documented abuses in Libya since 2011 and briefed the UN Security Council in 2024. He lives in the United Kingdom.</p></div><div class=\"biobox\"><p class=\"label\">Medium, about 150 words</p><p>Ali Alaspli, also known as Ali Omar, is a Libyan human rights defender, researcher and writer. He is the founder and director of Libya Crimes Watch (LCW), which he set up in 2019, and he lives in the United Kingdom.</p><p>He began documenting abuses in eastern Libya in 2011. In 2016 he was abducted and held for 120 days in Qarnada military prison because he had criticised armed groups in public.</p><p>He briefed the UN Security Council on Libya in December 2024 and has delivered civil society statements at the ICC Assembly of States Parties and at Libya's Universal Periodic Review. He writes in Arabic and English for Al Jazeera, Al-Araby Al-Jadeed, Arabi21 and the Ceasefire Centre for Civilian Rights. He sits on the General Assembly of the World Organisation Against Torture (OMCT) and is a Fellow of the Royal Society of Arts.</p></div>"
MEDIA_AR = "<div class=\"biobox\"><p class=\"label\">مختصرة</p><p>علي العسبلي (علي عمر) مدافع ليبي عن حقوق الإنسان وكاتب، ومؤسس منظمة رصد الجرائم في ليبيا ومديرها. سجين رأي سابق، يوثّق الانتهاكات في ليبيا منذ عام 2011، وقدّم إحاطة أمام مجلس الأمن الدولي عام 2024. يقيم في المملكة المتحدة.</p></div><div class=\"biobox\"><p class=\"label\">متوسطة</p><p>علي العسبلي، المعروف أيضاً باسم علي عمر، مدافع ليبي عن حقوق الإنسان وباحث وكاتب. وهو مؤسس منظمة رصد الجرائم في ليبيا («رصد») ومديرها منذ تأسيسها عام 2019، ويقيم في المملكة المتحدة.</p><p>بدأ توثيق الانتهاكات في شرق ليبيا عام 2011. وفي عام 2016 اختُطف واحتُجز مئة وعشرين يوماً في سجن قرنادة العسكري بسبب انتقاده العلني للجماعات المسلحة.</p><p>قدّم إحاطة أمام مجلس الأمن الدولي حول ليبيا في ديسمبر 2024، وألقى بيانات باسم منظمات المجتمع المدني أمام جمعية الدول الأطراف في نظام روما الأساسي وفي الاستعراض الدوري الشامل لليبيا. يكتب بالعربية والإنجليزية في الجزيرة والعربي الجديد وعربي21 ومدونة مركز Ceasefire للحقوق المدنية. وهو عضو في الجمعية العامة للمنظمة العالمية لمناهضة التعذيب (OMCT)، وزميل في الجمعية الملكية للفنون.</p></div>"

# ---------------------------------------------------------------- work data (one source for both languages)
UNSC_EN = 'https://lcw.ngo/en/wp-content/uploads/sites/2/2024/12/Libya-Crimes-Watch-Briefing-in-the-UNSC-1.pdf'
UNSC_AR = 'https://lcw.ngo/wp-content/uploads/2024/12/%D8%A5%D8%AD%D8%A7%D8%B7%D8%A9-%D9%85%D9%86%D8%B8%D9%85%D8%A9-%D8%B1%D8%B5%D8%AF-%D9%81%D9%8A-%D9%85%D8%AC%D9%84%D8%B3-%D8%A7%D9%84%D8%A3%D9%85%D9%86-%D8%A8%D8%A7%D9%84%D8%A3%D9%85%D9%85-%D8%A7%D9%84%D9%85%D8%AA%D8%AD%D8%AF%D8%A9-3.pdf'
CF_ASSASS = 'https://www.ceasefire.org/?p=8451'
ARABI21_ELECT_UNUSED = 'https://arabi21.com/story/1721169/%D9%84%D9%8A%D8%A8%D9%8A%D8%A7-%D8%A7%D9%84%D8%A7%D9%86%D8%AA%D8%AE%D8%A7%D8%A8%D8%A7%D8%AA-%D9%84%D9%8A%D8%B3%D8%AA-%D8%AD%D9%84%D8%A7'
ATLANTIC_UNUSED = 'https://www.atlanticcouncil.org/programs/middle-east-programs/perspectives-on-north-africa/justice-in-libya-a-civil-society-perspective/'
ASP22 = 'https://asp.icc-cpi.int/sites/default/files/asp_docs/ASP22.GD_.LCW_.07.12.ENG_.pdf'
UPR = 'https://upr-info.org/sites/default/files/country-document/2025-08/Libya_LCW_statement.pdf'
UPR_AR = 'https://lcw.ngo/wp-content/uploads/2025/08/%D8%A8%D9%8A%D8%A7%D9%86-%D8%A7%D9%84%D8%AC%D9%84%D8%B3%D8%A9-%D8%A7%D9%84%D8%AA%D9%85%D9%87%D9%8A%D8%AF%D9%8A%D8%A9-%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D8%B1%D8%A7%D8%B6-%D8%A7%D9%84%D8%AF%D9%88%D8%B1%D9%8A-%D8%A7%D9%84%D8%B4%D8%A7%D9%85%D9%84-%D8%B1%D8%B5%D8%AF-%D8%A7%D9%84%D8%AC%D8%B1%D8%A7%D8%A6%D9%85-%D9%81%D9%8A-%D9%84%D9%8A%D8%A8%D9%8A%D8%A7.pdf'
UNREC = 'https://digitallibrary.un.org/record/4069972/files/S_PV.9815-EN.pdf'

PUB = {  # publisher names in both languages
 'cf': ('Ceasefire Centre for Civilian Rights', 'مركز Ceasefire للحقوق المدنية'),
 'aj': ('Al Jazeera', 'الجزيرة'), 'a21': ('Arabi21', 'عربي21'), 'minbar': ('Minbar Libya', 'منبر ليبيا'),
 'omct': ('World Organisation Against Torture (OMCT)', 'المنظمة العالمية لمناهضة التعذيب (OMCT)'),
 'unsc': ('UN Security Council, New York', 'مجلس الأمن الدولي، نيويورك'),
 'asp': ('ICC Assembly of States Parties, 22nd session, New York', 'جمعية الدول الأطراف في نظام روما الأساسي، الدورة 22، نيويورك'),
 'upr': ('UPR pre-session on Libya, Geneva', 'الجلسة التمهيدية للاستعراض الدوري الشامل لليبيا، جنيف'),
 'icj': ('International Commission of Jurists and Libya Crimes Watch', 'اللجنة الدولية للحقوقيين ومنظمة رصد الجرائم في ليبيا'),
 'lcw': ('Libya Crimes Watch', 'منظمة رصد الجرائم في ليبيا'),
 'cicc': ('Coalition for the International Criminal Court', 'التحالف من أجل المحكمة الجنائية الدولية'),
 'ji': ('JusticeInfo', 'JusticeInfo'), 'un': ('United Nations, meetings coverage', 'الأمم المتحدة، التغطية الصحفية للاجتماعات'),
 'an': ('Arab News', 'عرب نيوز'), 'rsa': ('Royal Society of Arts, London', 'الجمعية الملكية للفنون، لندن'),
}
# kind: article = his own writing; statement = delivered by him; report = institutional (LCW); press = coverage of his work
WORK = [
 dict(id='rsa', date='2026-12', kind='honour', lang='en', t_en='Fellow of the Royal Society of Arts', t_ar='زمالة الجمعية الملكية للفنون', pub='rsa', url=None),
 dict(id='icj', date='2026-06', kind='report', lang='en', t_en='The Cost of EU-Libya Migration Cooperation', t_ar='كلفة تعاون الاتحاد الأوروبي مع ليبيا في ملف الهجرة', pub='icj', url=ICJ, note_en='Available in English and Arabic', note_ar='متاح بالعربية والإنجليزية'),
 dict(id='mitiga', date='2026-05-26', kind='article', lang='en', t_en="From Mitiga to The Hague: What does the El Hishri case mean for Libya's victims?", pub='cf', url=CF_MITIGA),
 dict(id='aj-may', date='2026-05-19', kind='article', lang='ar', t_ar='الهيشري في لاهاي.. بداية سقوط الإفلات من العقاب في ليبيا', pub='aj', url=AJ_MAY),
 dict(id='cicc-may', date='2026-05', kind='press', lang='en', t_en='Khaled Mohamed Ali El Hishri confirmation of charges hearing to open before the ICC: a long-awaited step in the fight against impunity in Libya', pub='cicc', url=CICC_HISHRI, note_en='Quoted', note_ar='تصريح له'),
 dict(id='annual', date='2026-04-08', kind='report', lang='en', t_en='Libya: Division Entrenches Violations and Undermines Accountability', t_ar='ليبيا: الانقسام يكرّس الانتهاكات ويقوّض المحاسبة', pub='lcw', url=LCW_ANNUAL_EN, url_ar=LCW_ANNUAL_AR, note_en='Annual report for 2025', note_ar='التقرير السنوي لعام 2025'),
 dict(id='minbar', date='2026-02-22', kind='article', lang='en', t_en='Why Power Fears Civil Society in Libya', pub='minbar', url=MINBAR),
 dict(id='cf-feb', date='2026-02-14', kind='article', lang='en', t_en='Assassinating justice in Libya', pub='cf', url=CF_ASSASS),
 dict(id='aj-feb', date='2026-02-10', kind='article', lang='ar', t_ar='قتل المطلوبين واغتيال العدالة في ليبيا', pub='aj', url=AJ_FEB),
 dict(id='ji', date='2026-02', kind='press', lang='en', t_en="Gaddafi's death, the last nail in an ICC coffin", pub='ji', url=JINFO, note_en='Quoted', note_ar='تصريح له'),
 dict(id='cicc-jan', date='2026-01-06', kind='press', lang='en', t_en='The ICC, Non-Cooperation and the Cost of Impunity in Libya: Lessons from 2025', pub='cicc', url=CICC, note_en='Quoted', note_ar='تصريح له'),
 dict(id='upr', date='2025-08-26', kind='statement', lang='en', t_en="Oral statement on Libya's human rights record", t_ar='بيان شفهي حول سجل ليبيا في حقوق الإنسان', pub='upr', url=UPR, url_ar=UPR_AR, note_en='Delivered on behalf of LCW', note_ar='ألقاه باسم «رصد»'),
 dict(id='unsc', date='2024-12-16', kind='statement', lang='en', t_en='Briefing on the situation in Libya', t_ar='إحاطة حول الوضع في ليبيا', pub='unsc', url=UNSC_EN, url_ar=UNSC_AR, note_en='Delivered on behalf of LCW', note_ar='ألقاها باسم «رصد»'),
 dict(id='un-press', date='2024-12-16', kind='press', lang='en', t_en='Security Council meeting on Libya (SC/15938)', pub='un', url=UNPRESS),
 dict(id='an', date='2024-12', kind='press', lang='en', t_en='UN must put justice for torture victims in Libya ahead of election plans, Security Council told', pub='an', url=ARABNEWS),
 dict(id='asp22', date='2023-12-07', kind='statement', lang='en', t_en='General debate statement of LCW, Lawyers for Justice in Libya and partner organisations', t_ar='بيان «رصد» ومحامون من أجل العدالة في ليبيا ومنظمات شريكة في المناقشة العامة', pub='asp', url=ASP22, note_en='Delivered on behalf of the organisations', note_ar='ألقاه باسم المنظمات'),
 dict(id='omct', date='2023', kind='article', lang='en', t_en='Libya: call for justice for enforced disappearance victims', pub='omct', url=OMCT),
]
WORK_BY_ID = {w['id']: w for w in WORK}
MONTHS = {'en': ['January','February','March','April','May','June','July','August','September','October','November','December'],
          'ar': ['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر']}
KIND = {'article': ('Article', 'مقال', 'pen-line'), 'statement': ('Statement', 'بيان', 'landmark'),
        'report': ('Institutional report', 'تقرير مؤسسي', 'file-text'), 'press': ('Coverage', 'تغطية', 'newspaper'),
        'honour': ('Membership', 'عضوية', 'award')}
LANGNAME = {'en': ('English', 'بالإنجليزية'), 'ar': ('Arabic', 'بالعربية')}

def fdate(d, lang):
    p = d.split('-')
    if len(p) == 1: return p[0]
    m = MONTHS[lang][int(p[1]) - 1]
    return f'{int(p[2])} {m} {p[0]}' if len(p) == 3 else f'{m} {p[0]}'

def work_items(ids, lang, show_lang=False):
    ar = lang == 'ar'
    out = []
    for wid in ids:
        w = WORK_BY_ID[wid]
        url = (w.get('url_ar') if ar else None) or w['url']
        doc_lang = 'ar' if (ar and w.get('url_ar')) else w['lang']
        title = w.get('t_ar' if ar else 't_en')
        if not title:
            title = f'<span lang="{w["lang"]}" dir="auto">{w["t_" + w["lang"]]}</span>'
        meta = [PUB[w['pub']][1 if ar else 0]]
        note = w.get('note_ar' if ar else 'note_en')
        if note: meta.append(note)
        if (show_lang or doc_lang != lang) and not (note and ('English' in note or 'بالعربية' in note)):
            meta.append(LANGNAME[doc_lang][1 if ar else 0])
        kind = KIND[w['kind']]
        d = f'{fdate(w["date"], lang)}<span class="k"> · {kind[1] if ar else kind[0]}</span>'
        t = f'<a class="t" href="{url}" target="_blank" rel="noopener">{title}</a>' if url else f'<span class="t">{title}</span>'
        out.append(f'<li class="has-i"><span class="ib">{ic(kind[2])}</span><div><span class="d">{d}</span>{t}<span class="s">{" · ".join(meta)}</span></div></li>')
    return '<ul class="list">' + ''.join(out) + '</ul>'

def by_kind(kind):
    return [w['id'] for w in WORK if w['kind'] == kind]

def person(lang):
    ar = lang == 'ar'
    return {"@type": "Person", "@id": SITE + "#person",
      "name": "علي العسبلي" if ar else "Ali Alaspli",
      "alternateName": (["Ali Alaspli", "علي عمر"] + ALT[:-2]) if ar else ALT,
      "givenName": "علي" if ar else "Ali", "familyName": "العسبلي" if ar else "Alaspli",
      "gender": "https://schema.org/Male",
      "nationality": {"@type": "Country", "name": "Libya", "sameAs": "https://www.wikidata.org/wiki/Q1016"},
      "homeLocation": {"@type": "Place", "name": "United Kingdom", "sameAs": "https://www.wikidata.org/wiki/Q145"},
      "url": SITE, "mainEntityOfPage": SITE + "about/",
      "image": {"@type": "ImageObject", "@id": SITE + "#portrait", "url": SITE + "ali-alaspli-portrait.jpg", "contentUrl": SITE + "ali-alaspli-portrait.jpg",
                "width": 854, "height": 1382, "caption": "Ali Alaspli at the United Nations Office at Geneva, 2026"},
      "hasOccupation": [{"@type": "Occupation", "name": "Human rights defender"}, {"@type": "Occupation", "name": "Writer"}],
      "description": "Ali Alaspli, also known as Ali Omar, is a Libyan human rights defender, researcher and writer, and a former prisoner of conscience. He is the founder and director of Libya Crimes Watch (LCW), which he set up in 2019. He lives in the United Kingdom.",
      "jobTitle": "المؤسس والمدير" if ar else "Founder and Director",
      "worksFor": {"@type": ["Organization", "NGO"], "@id": "https://lcw.ngo/#organization",
                   "name": "منظمة رصد الجرائم في ليبيا" if ar else "Libya Crimes Watch",
                   "alternateName": ["Libya Crimes Watch", "LCW"] if ar else ["LCW", "رصد الجرائم في ليبيا"],
                   "url": "https://lcw.ngo", "foundingDate": "2019-03-24", "founder": {"@id": SITE + "#person"},
                   "sameAs": ["https://www.wikidata.org/wiki/Q109103291", "https://ror.org/050cvyh67"]},
      "memberOf": [{"@type": "OrganizationRole", "roleName": "Member of the General Assembly", "startDate": "2025",
                    "memberOf": {"@type": "Organization", "name": "World Organisation Against Torture", "alternateName": "OMCT", "url": "https://www.omct.org"}},
                   {"@type": "OrganizationRole", "roleName": "Fellow", "startDate": "2026",
                    "memberOf": {"@type": "Organization", "name": "Royal Society for Arts, Manufactures and Commerce", "alternateName": "RSA", "url": "https://www.thersa.org"}}],
      "award": ["Writing award, International Center for Transitional Justice (ICTJ), 2024"],
      "knowsAbout": ["Human rights", "Libya", "Documentation of human rights violations", "International Criminal Court",
                     "UN human rights mechanisms", "Arbitrary detention", "Enforced disappearance", "Freedom of expression", "Transitional justice"],
      "knowsLanguage": ["ar", "en"],
      "identifier": [{"@type": "PropertyValue", "propertyID": "ORCID", "value": "0009-0000-8653-0384"},
                     {"@type": "PropertyValue", "propertyID": "Wikidata", "value": "Q136680124"}],
      "sameAs": SAME_AS}

def jsonld(lang, key, title, desc):
    url = SITE + PATHS[lang][key]
    kind = {'home': 'ProfilePage', 'about': 'AboutPage', 'work': 'CollectionPage', 'contact': 'ContactPage', 'privacy': 'WebPage'}[key]
    crumbs = [{"@type": "ListItem", "position": 1, "name": T[lang]['menu'][0][1], "item": SITE + PATHS[lang]['home']}]
    if key != 'home':
        crumbs.append({"@type": "ListItem", "position": 2, "name": dict(T[lang]['menu'] + T[lang]['foot'])[key], "item": url})
    page = {"@type": kind, "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": lang,
            "dateModified": UPDATED, "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": SITE + "#person"},
            "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": crumbs}}
    graph = [{"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "Ali Alaspli", "alternateName": "علي العسبلي",
              "inLanguage": ["en", "ar"], "publisher": {"@id": SITE + "#person"}, "author": {"@id": SITE + "#person"}}, page]
    if key in ('home', 'about'):
        page["mainEntity"] = {"@id": SITE + "#person"}
        page["primaryImageOfPage"] = {"@id": SITE + "#portrait"}
        graph.append(person('en'))
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

CUR = ' aria-current="page"'
SOC_ICON = {'LinkedIn': ic('briefcase'), 'X': ic('x', True), 'Bluesky': ic('bluesky', True), 'Facebook': ic('facebook', True),
            'Instagram': ic('instagram', True), 'Medium': ic('book-open'), 'Linktree': ic('linktree', True)}
REVEAL = '''<script>
(function(){var h=document.documentElement;h.classList.remove('nojs');if(!('IntersectionObserver' in window))return;h.classList.add('js');
var o=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');o.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv').forEach(function(el){o.observe(el)})})();
</script>'''
JS = '''<script>
(function(){var d=function(s){return atob(s)},v={work:d('YWxpQGxjdy5uZ28='),personal:d('aW5mb0BhbGlhc3BsaS5tZQ=='),wa:d('NDQ3NDk2NjUxNDE1')};
document.querySelectorAll('[data-c]').forEach(function(a){var k=a.getAttribute('data-c');
if(k==='wa'){a.href='https://wa.me/'+v.wa;a.textContent='+44 7496 651415'}else{a.href='mailto:'+v[k];a.textContent=v[k]}})})();
</script>'''

def page(lang, key, main, script=False):
    t = T[lang]; cur = PATHS[lang][key]; other = 'ar' if lang == 'en' else 'en'
    title, desc = META[(lang, key)]; url = SITE + cur
    nav = ''.join(f'<li><a href="{rel(cur, PATHS[lang][k])}"{CUR if k == key else ""}>{l}</a></li>' for k, l in t['menu'])
    nav += f'<li><a class="lang" href="{rel(cur, PATHS[other][key])}" hreflang="{other}" lang="{other}">{ic("languages")}{t["other"]}</a></li>'
    foot = ''.join(f'<li><a href="{rel(cur, PATHS[lang][k])}">{l}</a></li>' for k, l in t['foot'])
    foot += f'<li><a href="{t["lcw"]}" target="_blank" rel="noopener">{t["lcwname"]}</a></li>'
    search = ('<meta name="claude:search" content="Preview of a bilingual personal website for a human rights defender, '
              'with home, biography, contact and privacy pages in English and Arabic, laid out on a golden ratio grid.">\n') if PREVIEW else ''
    soc = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener me" aria-label="{le}">{SOC_ICON[le]}</a></li>' for le, la, u, sh in PROFILES if le in SOC_ICON)
    lbl = ("تابعني" if lang == "ar" else "Follow") if key == 'contact' else ("للتواصل" if lang == "ar" else "Get in touch")
    call = (f'<div class="call"><span>{lbl}</span><div>'
            + ('' if key == 'contact' else f'<a class="big" href="{rel(cur, PATHS[lang]["contact"])}">{"راسلني" if lang == "ar" else "Write to me"}{ARROW()}</a>')
            + f'<ul class="soc">{soc}</ul></div></div>')
    font = 'ibm-plex-sans-arabic-arabic-400-normal.woff2' if lang == 'ar' else 'ibm-plex-sans-latin-400-normal.woff2'
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t['dir']}" class="nojs">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
{search}<meta name="description" content="{e(desc)}">
<meta name="author" content="{e(t['name'])}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE + PATHS['en'][key]}">
<link rel="alternate" hreflang="ar" href="{SITE + PATHS['ar'][key]}">
<link rel="alternate" hreflang="x-default" href="{SITE + PATHS['en'][key]}">
<link rel="icon" href="{asset(cur, 'favicon.ico')}" sizes="32x32">
<link rel="icon" type="image/svg+xml" href="{asset(cur, 'favicon.svg')}">
<link rel="apple-touch-icon" href="{asset(cur, 'apple-touch-icon.png')}">
<link rel="manifest" href="{asset(cur, 'site.webmanifest')}">
<meta name="format-detection" content="telephone=no">
<link rel="preload" href="{asset(cur, 'fonts/' + font)}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset(cur, 'style.css')}">
<meta property="og:type" content="{'profile' if key == 'home' else 'website'}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{e(t['name'])}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:locale:alternate" content="{T[other]['locale']}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}og-image.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t['name'])}, {'مكتب الأمم المتحدة في جنيف' if lang == 'ar' else 'United Nations Office at Geneva'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@aliaspli">
<meta name="twitter:creator" content="@aliaspli">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}og-image.jpg">
<script type="application/ld+json">
{jsonld(lang, key, title, desc)}
</script>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap">
<a class="me" href="{rel(cur, PATHS[lang]['home'])}">{t['name']}</a>
<nav aria-label="{'القائمة' if lang == 'ar' else 'Menu'}"><ul class="nav">{nav}</ul></nav>
</div></header>
<main id="main" class="wrap">
{main}
</main>
<footer class="site-foot"><div class="wrap">{call}<div class="foot"><span>© 2026 {t['name']}</span><ul>{foot}</ul></div></div></footer>
{JS if script else ''}
{REVEAL}
</body>
</html>
'''

# ---------------------------------------------------------------- English
def en_home():
    cur = ''
    recent = work_items(['rsa', 'icj', 'mitiga', 'annual', 'minbar'], 'en')
    lcw = '''<div class="prose"><p>I founded Libya Crimes Watch in 2019 and still lead it. It is an independent, survivor-led organisation registered in the United Kingdom, and its field researchers document grave violations across Libya.</p>
<p>The organisation's reports and figures, and its channels for reporting a case, are on its own website.</p>
</div>
<p class="more"><a href="https://lcw.ngo/en/" target="_blank" rel="noopener">lcw.ngo''' + OUTARR() + '''</a></p>'''
    writing = items([
      ('Arabic', 'Al Jazeera', 'Blog posts on justice and impunity in Libya', AJ_AUTHOR),
      ('Arabic', 'Al-Araby Al-Jadeed', 'Opinion', ARABY),
      ('Arabic', 'Arabi21', 'Opinion', ARABI21),
      ('English', 'Ceasefire Centre for Civilian Rights', 'Analysis of the ICC and accountability in Libya', CF_AUTHOR),
      ('English', 'OMCT', 'Libya: call for justice for enforced disappearance victims, 2023', OMCT),
    ], ['newspaper', 'newspaper', 'newspaper', 'globe', 'globe']) + '<p class="more"><a href="' + rel(cur, 'work/') + '">All work' + ARROW() + '</a></p>'
    main = f'''
<section class="hero" aria-labelledby="name">
<div class="name"><h1 id="name">Ali Alaspli</h1><p class="aka">Also known as Ali Omar</p><ul class="roles"><li>{ic('building-2')}<span>Founder and Director, Libya Crimes Watch</span></li><li>{ic('shield')}<span>Member of the General Assembly, OMCT</span></li><li>{ic('award')}<span>Fellow of the Royal Society of Arts</span></li></ul></div>
<div class="text intro">
<p>I am a Libyan human rights defender and writer. I founded Libya Crimes Watch in 2019 and run it from the United Kingdom.</p>
<p>I have documented abuses in Libya since 2011. In 2016 I spent 120 days in Qarnada prison for criticising armed groups in public.</p>
<p class="more"><a href="{rel(cur, 'about/')}">Full biography{ARROW()}</a></p>
</div>
<figure class="pic"><picture><source media="(max-width:40rem)" type="image/webp" srcset="ali-alaspli-wide-600.webp 600w, ali-alaspli-wide-1200.webp 1200w" sizes="100vw" width="1200" height="742"><source media="(max-width:40rem)" srcset="ali-alaspli-wide-600.jpg 600w, ali-alaspli-wide.jpg 1200w" sizes="100vw" width="1200" height="742"><source type="image/webp" srcset="ali-alaspli-portrait-427.webp 427w, ali-alaspli-portrait-854.webp 854w" sizes="(max-width:64rem) 38vw, 382px" width="854" height="1382"><img srcset="ali-alaspli-portrait-427.jpg 427w, ali-alaspli-portrait.jpg 854w" sizes="(max-width:64rem) 38vw, 382px" src="ali-alaspli-portrait.jpg" alt="Ali Alaspli on the Place des Nations, outside the United Nations Office at Geneva" width="854" height="1382" fetchpriority="high"></picture><figcaption>{ic('map-pin')}<span>United Nations Office at Geneva, 2026</span></figcaption></figure>
</section>
<figure class="quote rv"><blockquote cite="https://lcw.ngo/en/wp-content/uploads/sites/2/2024/12/Libya-Crimes-Watch-Briefing-in-the-UNSC-1.pdf"><p>Accountability must be a top priority before any political or electoral process.</p></blockquote><figcaption>From my briefing to the UN Security Council, 16 December 2024. <a href="https://lcw.ngo/en/wp-content/uploads/sites/2/2024/12/Libya-Crimes-Watch-Briefing-in-the-UNSC-1.pdf" target="_blank" rel="noopener">Full text</a></figcaption></figure>
{g('recent', 'Recent', recent)}
{g('lcw', 'Libya Crimes Watch', lcw, 'band')}
{g('writing', 'Writing', writing)}
'''
    return page('en', 'home', main)

def en_about():
    bio = '''<div class="prose">
<p>Ali Alaspli, also known as Ali Omar, is a Libyan human rights defender, researcher and writer, and a former prisoner of conscience. He is the founder and director of Libya Crimes Watch (LCW), which he set up in 2019. He lives in the United Kingdom.</p>
<p>He was born in Libya in 1992. In February 2011, when the uprising began, he started documenting abuses in the east of the country. In the years that followed he worked independently and advised Libyan and international organisations on documentation and advocacy.</p>
<p>In March 2016 he was abducted and held for 120 days in Qarnada military prison because he had criticised armed groups in public. He was released in July 2016 and left for Tunisia after further threats against his life. He settled in the United Kingdom in 2019.</p>
<p>He founded LCW on 24 March 2019. Survivors of serious abuses lead the organisation, and its field researchers in Libya document unlawful killings, arbitrary detention, enforced disappearance, torture and abuses against migrants. In 2025 LCW documented 859 grave violations and referred 11 witnesses to the International Criminal Court (ICC).</p>
<p>He takes this evidence to international bodies. In December 2023 he delivered a joint statement on behalf of LCW and Libyan civil society organisations at the 22nd session of the ICC Assembly of States Parties in New York. On 16 December 2024 he briefed the UN Security Council and called for accountability to come before any political or electoral process. He has also spoken at the UN Human Rights Council, and in August 2025 he delivered LCW's statement at the pre-session of Libya's Universal Periodic Review in Geneva.</p>
<p>He writes in Arabic and English on justice, impunity and the ICC's work in Libya. His articles appear in Al Jazeera, Al-Araby Al-Jadeed, Arabi21 and on the Ceasefire Centre for Civilian Rights blog. In 2026 LCW and the International Commission of Jurists published a joint report on migration cooperation between the European Union and Libya.</p>
<p>He was elected to the General Assembly of the World Organisation Against Torture (OMCT) in 2025 and became a Fellow of the Royal Society of Arts (FRSA) in 2026.</p>
</div>'''
    tl = [('1992', ['Born in Libya.']),
          ('2011', ['Starts documenting abuses in eastern Libya.']),
          ('2016', ['Held for 120 days in Qarnada military prison, then leaves for Tunisia.']),
          ('2019', ['Settles in the United Kingdom and founds Libya Crimes Watch on 24 March.']),
          ('2023', ['Delivers a joint civil society statement at the 22nd session of the ICC Assembly of States Parties, New York.']),
          ('2024', ['Briefs the UN Security Council on human rights in Libya, 16 December.', 'Receives a writing award from the International Center for Transitional Justice (ICTJ).']),
          ('2025', ['Delivers LCW\'s statement at the pre-session of Libya\'s Universal Periodic Review, Geneva.', 'Elected to the General Assembly of the World Organisation Against Torture.']),
          ('2026', ['LCW and the International Commission of Jurists publish a joint report on migration cooperation between the EU and Libya.', 'Becomes a Fellow of the Royal Society of Arts.'])]
    tl_html = '<ol class="tl">' + ''.join(f'<li><span class="y">{y}</span><div>' + ''.join(f'<p>{p}</p>' for p in ps) + '</div></li>' for y, ps in tl) + '</ol>'
    areas = '<ul class="inline">' + ''.join(f'<li>{a}</li>' for a in [
        'Documenting grave violations', 'the International Criminal Court', 'UN human rights mechanisms',
        'arbitrary detention and enforced disappearance', 'freedom of expression', 'running civil society organisations']) + '</ul>'
    members = items([('2026', 'Fellow', 'Royal Society for Arts, Manufactures and Commerce, London', None),
                     ('2025', 'Member of the General Assembly', 'World Organisation Against Torture (OMCT), Geneva', None),
                     ('2024', 'Writing award', 'International Center for Transitional Justice (ICTJ)', None)], ['award', 'shield', 'pen-line'])
    ids = pairs([(ic('orcid', True) + 'ORCID', ext('https://orcid.org/0009-0000-8653-0384', '0009-0000-8653-0384')),
                 (ic('googlescholar', True) + 'Google Scholar', ext('https://scholar.google.com/citations?user=PsMvNR0AAAAJ', 'PsMvNR0AAAAJ')),
                 (ic('wikidata', True) + 'Wikidata', ext('https://www.wikidata.org/wiki/Q136680124', 'Q136680124'))])
    main = f'''
<div class="ph"><h1>About</h1><p>I wrote the biographies on this page in the third person so that journalists and event organisers can use them as they are.</p></div>
{g('media', 'For the press', MEDIA_EN)}
{g('bio', 'Full biography', bio)}
{g('timeline', 'Timeline', tl_html)}
{g('areas', 'Areas of work', areas)}
{g('members', 'Memberships', members)}
{g('press', 'Press', '<p class="more"><a href="' + rel('about/', 'work/') + '#coverage">Coverage and statements' + ARROW() + '</a></p>')}
{g('ids', 'Research profiles', ids)}
'''
    return page('en', 'about', main)

def contact_rows(lang):
    ar = lang == 'ar'
    direct = pairs([
      (ic('mail') + ('بريد العمل' if ar else 'Work email'), f'<a href="#" data-c="work" rel="nofollow">…</a><small>{"منظمة رصد الجرائم في ليبيا والإعلام" if ar else "Libya Crimes Watch and media"}</small>'),
      (ic('at-sign') + ('البريد الشخصي' if ar else 'Personal email'), f'<a href="#" data-c="personal" rel="nofollow">…</a><small>{"كل ما لا يتعلق بالمنظمة" if ar else "Everything else"}</small>'),
      (ic('whatsapp', True) + ('واتساب' if ar else 'WhatsApp'), f'<a href="#" data-c="wa" rel="nofollow">…</a><small>{"رسائل فقط" if ar else "Messages only"}</small>'),
    ])
    prof = pairs([(SOC_ICON[le] + (la if ar else le), ext(u, s)) for le, la, u, s in PROFILES])
    return direct, prof

def en_contact():
    direct, prof = contact_rows('en')
    note = '<p class="note">Please do not send case details, names of victims or witness information here. To report a violation in Libya, contact Libya Crimes Watch through <a href="https://lcw.ngo/en/" target="_blank" rel="noopener">lcw.ngo</a>, so that it reaches the documentation team.</p>'
    main = f'''
<div class="ph"><h1>Contact</h1><p>For interviews, speaking invitations, research and collaboration. I read every message, though a reply can take a few days.</p></div>
{g('direct', 'Email and phone', direct)}
{g('profiles', 'Elsewhere', prof)}
{g('cases', 'Reporting a case', note)}
'''
    return page('en', 'contact', main, script=True)

PRIV_EN = [
 ('Who is responsible', 'aliaspli.com is the personal website of Ali Alaspli (also known as Ali Omar), who lives in the United Kingdom. He is the controller of any personal data described here under the UK General Data Protection Regulation and the Data Protection Act 2018. You can send questions about this notice to <a href="#" data-c="personal" rel="nofollow">…</a>.'),
 ('What the site collects', 'Nothing, directly. There are no cookies, analytics, tracking pixels, advertising or forms. The site loads its fonts and images from its own server, so a visit sends no requests to other companies.'),
 ('Hosting', 'GitHub Pages, a service of GitHub, Inc., hosts the site. To deliver pages and protect its service, GitHub may log technical data such as your IP address, under its own <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">privacy statement</a>. I have no access to that data.'),
 ('If you contact me', 'If you write by email or WhatsApp, I receive your name, contact details and whatever you send. I use it only to read and answer your message and to keep a record of our correspondence, on the basis of my legitimate interest in replying (Article 6(1)(f) UK GDPR). I do not sell, rent or publish it, and I share it only with your agreement or where the law requires. I keep correspondence for as long as that purpose needs and then delete it. The terms of WhatsApp (Meta) also apply to messages sent through it.'),
 ('Sensitive information', 'Please do not send details of human rights violations, the identities of victims or witnesses, or other sensitive personal data through these channels. Ordinary email is not secure enough for that. To report a case in Libya, contact Libya Crimes Watch through <a href="https://lcw.ngo/en/" target="_blank" rel="noopener">lcw.ngo</a>. If you send sensitive information anyway, you do so at your own risk, although I will handle it with care.'),
 ('Your rights', 'You can ask to see the personal data I hold about you, and ask me to correct it, delete it or limit its use. You can also object to how I use it. I will answer within one month. If you are not satisfied, you can complain to the Information Commissioner\'s Office at <a href="https://ico.org.uk" target="_blank" rel="noopener">ico.org.uk</a>.'),
 ('Content and liability', 'The views on this site and in my writing are my own and do not necessarily represent Libya Crimes Watch or any other organisation unless stated. The content is general information. It may change without notice and is not legal advice. As far as the law allows, I accept no liability for loss arising from use of this site or of sites it links to, and I am not responsible for the content or privacy practices of external websites.'),
 ('Copyright', 'Text and photographs on this site are © Ali Alaspli unless stated otherwise. You may quote short extracts with clear attribution and a link to the page. Any other reproduction, including of the photographs, needs my written permission. The name and reports of Libya Crimes Watch belong to that organisation. Search engines and AI services may index and summarise the site if they attribute it correctly.'),
 ('Changes and governing law', 'I may update this notice. The date below shows the latest version. The law of England and Wales governs it. If the English and Arabic versions differ, the English version applies.'),
]
PRIV_AR = [
 ('الجهة المسؤولة', 'aliaspli.com هو الموقع الشخصي لعلي العسبلي (المعروف أيضاً باسم علي عمر)، المقيم في المملكة المتحدة، وهو المتحكم في أي بيانات شخصية يرد ذكرها هنا وفق اللائحة العامة لحماية البيانات في المملكة المتحدة وقانون حماية البيانات لعام 2018. يمكن إرسال الأسئلة حول هذا الإشعار إلى <a href="#" data-c="personal" rel="nofollow">…</a>.'),
 ('ما يجمعه الموقع', 'لا شيء بشكل مباشر. لا توجد ملفات تعريف ارتباط (cookies) ولا أدوات تحليل أو تتبع أو إعلانات أو نماذج. يحمّل الموقع خطوطه وصوره من خادمه، فلا ترسل زيارتك أي طلب إلى شركات أخرى.'),
 ('الاستضافة', 'الموقع مستضاف على GitHub Pages التابعة لشركة GitHub, Inc. وقد تسجّل GitHub بيانات تقنية مثل عنوان IP لتقديم الصفحات وحماية خدمتها، وفق <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">بيان الخصوصية الخاص بها</a>. لا أطّلع على هذه البيانات.'),
 ('عند مراسلتي', 'إذا راسلتني بالبريد الإلكتروني أو واتساب، يصلني اسمك وبيانات التواصل معك وما ترسله. أستخدم ذلك فقط لقراءة رسالتك والرد عليها والاحتفاظ بسجل المراسلات، استناداً إلى مصلحتي المشروعة في الرد (المادة 6(1)(و) من اللائحة). لا أبيع هذه البيانات ولا أؤجرها ولا أنشرها، ولا أشاركها إلا بموافقتك أو إذا ألزمني القانون. أحتفظ بالمراسلات ما دامت لازمة لهذا الغرض ثم أحذفها. وتخضع رسائل واتساب أيضاً لشروط واتساب (Meta).'),
 ('المعلومات الحساسة', 'الرجاء عدم إرسال تفاصيل انتهاكات حقوق الإنسان أو هويات الضحايا والشهود أو أي بيانات شخصية حساسة عبر هذه القنوات، فالبريد الإلكتروني العادي ليس آمناً بما يكفي لذلك. للإبلاغ عن حالة في ليبيا، تواصل مع منظمة رصد الجرائم في ليبيا عبر <a href="https://lcw.ngo/" target="_blank" rel="noopener">lcw.ngo</a>. وإذا أرسلت معلومات حساسة رغم ذلك فأنت تتحمل مخاطر إرسالها، مع أني سأتعامل معها بعناية.'),
 ('حقوقك', 'يحق لك طلب الاطلاع على بياناتك الشخصية التي أحتفظ بها، وطلب تصحيحها أو حذفها أو تقييد استخدامها، والاعتراض على طريقة استخدامها. سأرد خلال شهر واحد. وإذا لم تكن راضياً، يمكنك تقديم شكوى إلى مكتب مفوض المعلومات البريطاني عبر <a href="https://ico.org.uk" target="_blank" rel="noopener">ico.org.uk</a>.'),
 ('المحتوى وحدود المسؤولية', 'الآراء المنشورة في هذا الموقع وفي كتاباتي آرائي الشخصية، ولا تمثّل بالضرورة منظمة رصد الجرائم في ليبيا أو أي جهة أخرى ما لم يُذكر ذلك. المحتوى للمعلومات العامة، وقد يتغيّر دون إشعار، وليس استشارة قانونية. وفي الحدود التي يسمح بها القانون، لا أتحمل مسؤولية أي خسارة تنتج عن استخدام هذا الموقع أو المواقع المرتبطة به، ولست مسؤولاً عن محتوى المواقع الخارجية أو ممارساتها في الخصوصية.'),
 ('حقوق النشر', 'النصوص والصور في هذا الموقع محفوظة الحقوق لعلي العسبلي ما لم يُذكر غير ذلك. يجوز اقتباس مقاطع قصيرة مع نسبتها بوضوح ووضع رابط إلى الصفحة، وأي استخدام آخر، بما فيه الصور، يحتاج إذناً كتابياً. اسم منظمة رصد الجرائم في ليبيا وتقاريرها ملك للمنظمة. ويجوز لمحركات البحث وخدمات الذكاء الاصطناعي فهرسة الموقع وتلخيصه بشرط نسبته بشكل صحيح.'),
 ('التعديلات والقانون الواجب التطبيق', 'قد أحدّث هذا الإشعار، ويبيّن التاريخ أدناه آخر نسخة منه. يخضع الإشعار لقانون إنجلترا وويلز. وإذا اختلفت النسختان العربية والإنجليزية تُعتمد النسخة الإنجليزية.'),
]

def legal(rows, date):
    return '<div class="legal">' + ''.join(f'<h3>{h}</h3><p>{p}</p>' for h, p in rows) + f'<p class="stamp">{date}</p></div>'

def en_privacy():
    main = f'''
<div class="ph"><h1>Privacy and legal notice</h1><p>How this website handles personal data, and the terms for using what I publish on it.</p></div>
{g('notice', 'Notice', legal(PRIV_EN, 'Last updated 13 December 2026'))}
'''
    return page('en', 'privacy', main, script=True)

# ---------------------------------------------------------------- Arabic
def ar_home():
    cur = 'ar/'
    recent = work_items(['rsa', 'icj', 'aj-may', 'annual', 'aj-feb'], 'ar')
    lcw = '''<div class="prose"><p>أسّست منظمة رصد الجرائم في ليبيا عام 2019 وما زلت أديرها. وهي منظمة حقوقية مستقلة يقودها ناجون ومسجّلة في المملكة المتحدة، ويوثّق باحثوها الميدانيون الانتهاكات الجسيمة في أنحاء ليبيا.</p>
<p>تقارير المنظمة وإحصاءاتها، وقنوات الإبلاغ عن الحالات، موجودة في موقعها الخاص.</p>
</div>
<p class="more"><a href="https://lcw.ngo/" target="_blank" rel="noopener">lcw.ngo''' + OUTARR() + '''</a></p>'''
    writing = items([
      ('بالعربية', 'الجزيرة', 'تدوينات عن العدالة والإفلات من العقاب في ليبيا', AJ_AUTHOR),
      ('بالعربية', 'العربي الجديد', 'مقالات رأي', ARABY),
      ('بالعربية', 'عربي21', 'مقالات رأي', ARABI21),
      ('بالإنجليزية', 'مركز Ceasefire للحقوق المدنية', 'تحليلات حول المحكمة الجنائية الدولية والمحاسبة في ليبيا', CF_AUTHOR),
      ('بالإنجليزية', 'OMCT', 'نداء من أجل العدالة لضحايا الإخفاء القسري في ليبيا، 2023', OMCT),
    ], ['newspaper', 'newspaper', 'newspaper', 'globe', 'globe']) + '<p class="more"><a href="' + rel(cur, 'ar/work/') + '">كل الأعمال' + ARROW() + '</a></p>'
    main = f'''
<section class="hero" aria-labelledby="name">
<div class="name"><h1 id="name">علي العسبلي</h1><p class="aka">يُعرف أيضاً باسم علي عمر</p><ul class="roles"><li>{ic('building-2')}<span>مؤسس منظمة رصد الجرائم في ليبيا ومديرها</span></li><li>{ic('shield')}<span>عضو الجمعية العامة للمنظمة العالمية لمناهضة التعذيب</span></li><li>{ic('award')}<span>زميل الجمعية الملكية للفنون</span></li></ul></div>
<div class="text intro">
<p>أنا مدافع ليبي عن حقوق الإنسان وكاتب. أسّست منظمة رصد الجرائم في ليبيا عام 2019، وأديرها من المملكة المتحدة.</p>
<p>أوثّق الانتهاكات في ليبيا منذ عام 2011، وقضيت عام 2016 مئة وعشرين يوماً في سجن قرنادة بسبب انتقادي العلني للجماعات المسلحة.</p>
<p class="more"><a href="{rel(cur, 'ar/about/')}">السيرة الكاملة{ARROW()}</a></p>
</div>
<figure class="pic"><picture><source media="(max-width:40rem)" type="image/webp" srcset="../ali-alaspli-wide-600.webp 600w, ../ali-alaspli-wide-1200.webp 1200w" sizes="100vw" width="1200" height="742"><source media="(max-width:40rem)" srcset="../ali-alaspli-wide-600.jpg 600w, ../ali-alaspli-wide.jpg 1200w" sizes="100vw" width="1200" height="742"><source type="image/webp" srcset="../ali-alaspli-portrait-427.webp 427w, ../ali-alaspli-portrait-854.webp 854w" sizes="(max-width:64rem) 38vw, 382px" width="854" height="1382"><img srcset="../ali-alaspli-portrait-427.jpg 427w, ../ali-alaspli-portrait.jpg 854w" sizes="(max-width:64rem) 38vw, 382px" src="../ali-alaspli-portrait.jpg" alt="علي العسبلي في ساحة الأمم أمام مكتب الأمم المتحدة في جنيف" width="854" height="1382" fetchpriority="high"></picture><figcaption>{ic('map-pin')}<span>مكتب الأمم المتحدة في جنيف، 2026</span></figcaption></figure>
</section>
<figure class="quote rv"><blockquote cite="https://lcw.ngo/wp-content/uploads/2024/12/%D8%A5%D8%AD%D8%A7%D8%B7%D8%A9-%D9%85%D9%86%D8%B8%D9%85%D8%A9-%D8%B1%D8%B5%D8%AF-%D9%81%D9%8A-%D9%85%D8%AC%D9%84%D8%B3-%D8%A7%D9%84%D8%A3%D9%85%D9%86-%D8%A8%D8%A7%D9%84%D8%A3%D9%85%D9%85-%D8%A7%D9%84%D9%85%D8%AA%D8%AD%D8%AF%D8%A9-3.pdf"><p>يجب أن تكون المساءلة أولوية قصوى قبل أي عملية سياسية أو انتخابات.</p></blockquote><figcaption>من إحاطتي أمام مجلس الأمن الدولي، 16 ديسمبر 2024. <a href="https://lcw.ngo/wp-content/uploads/2024/12/%D8%A5%D8%AD%D8%A7%D8%B7%D8%A9-%D9%85%D9%86%D8%B8%D9%85%D8%A9-%D8%B1%D8%B5%D8%AF-%D9%81%D9%8A-%D9%85%D8%AC%D9%84%D8%B3-%D8%A7%D9%84%D8%A3%D9%85%D9%86-%D8%A8%D8%A7%D9%84%D8%A3%D9%85%D9%85-%D8%A7%D9%84%D9%85%D8%AA%D8%AD%D8%AF%D8%A9-3.pdf" target="_blank" rel="noopener">النص الكامل</a></figcaption></figure>
{g('recent', 'جديد', recent)}
{g('lcw', 'رصد الجرائم في ليبيا', lcw, 'band')}
{g('writing', 'كتابات', writing)}
'''
    return page('ar', 'home', main)

def ar_about():
    bio = '''<div class="prose">
<p>علي العسبلي، المعروف أيضاً باسم علي عمر، مدافع ليبي عن حقوق الإنسان وباحث وكاتب، وسجين رأي سابق. وهو مؤسس منظمة رصد الجرائم في ليبيا («رصد») ومديرها منذ تأسيسها عام 2019، ويقيم في المملكة المتحدة.</p>
<p>وُلد في ليبيا عام 1992. ومع اندلاع الثورة في فبراير 2011 بدأ توثيق الانتهاكات في شرق البلاد، وعمل في السنوات التالية مستقلاً يقدّم المشورة لمنظمات ليبية ودولية في التوثيق والمناصرة.</p>
<p>في مارس 2016 اختُطف واحتُجز 120 يوماً في سجن قرنادة العسكري بسبب انتقاده العلني للجماعات المسلحة. أُفرج عنه في يوليو 2016، فغادر إلى تونس بعد تهديدات جديدة لحياته، ثم استقر في المملكة المتحدة عام 2019.</p>
<p>أسّس «رصد» في 24 مارس 2019. يقود المنظمة ناجون من انتهاكات جسيمة، ويوثّق باحثوها الميدانيون داخل ليبيا القتل خارج القانون والاعتقال التعسفي والإخفاء القسري والتعذيب والانتهاكات بحق المهاجرين. وفي عام 2025 وثّقت المنظمة 859 انتهاكاً جسيماً وأحالت 11 شاهداً إلى المحكمة الجنائية الدولية.</p>
<p>ينقل هذه الأدلة إلى الهيئات الدولية. ففي ديسمبر 2023 ألقى بياناً مشتركاً باسم «رصد» ومنظمات من المجتمع المدني الليبي في الدورة الثانية والعشرين لجمعية الدول الأطراف في نظام روما الأساسي بنيويورك. وفي 16 ديسمبر 2024 قدّم إحاطة أمام مجلس الأمن الدولي دعا فيها إلى أن تسبق المساءلةُ أيَّ عملية سياسية أو انتخابات. وتحدّث كذلك أمام مجلس حقوق الإنسان، وألقى في أغسطس 2025 بيان «رصد» في الجلسة التمهيدية للاستعراض الدوري الشامل لليبيا في جنيف.</p>
<p>يكتب بالعربية والإنجليزية عن العدالة والإفلات من العقاب وعمل المحكمة الجنائية الدولية في ليبيا، وينشر مقالاته في الجزيرة والعربي الجديد وعربي21 ومدونة مركز Ceasefire للحقوق المدنية. وفي عام 2026 أصدرت «رصد» واللجنة الدولية للحقوقيين تقريراً مشتركاً عن تعاون الاتحاد الأوروبي مع ليبيا في ملف الهجرة.</p>
<p>انتُخب عام 2025 عضواً في الجمعية العامة للمنظمة العالمية لمناهضة التعذيب، وحصل عام 2026 على زمالة الجمعية الملكية للفنون.</p>
</div>'''
    tl = [('1992', ['الولادة في ليبيا.']),
          ('2011', ['بدء توثيق الانتهاكات في شرق ليبيا.']),
          ('2016', ['الاحتجاز 120 يوماً في سجن قرنادة العسكري، ثم المغادرة إلى تونس.']),
          ('2019', ['الاستقرار في المملكة المتحدة وتأسيس منظمة رصد الجرائم في ليبيا في 24 مارس.']),
          ('2023', ['بيان مشترك للمجتمع المدني في الدورة الثانية والعشرين لجمعية الدول الأطراف في نظام روما الأساسي، نيويورك.']),
          ('2024', ['إحاطة أمام مجلس الأمن الدولي حول حقوق الإنسان في ليبيا، 16 ديسمبر.', 'جائزة كتابة من المركز الدولي للعدالة الانتقالية (ICTJ).']),
          ('2025', ['بيان «رصد» في الجلسة التمهيدية للاستعراض الدوري الشامل لليبيا، جنيف.', 'الانتخاب عضواً في الجمعية العامة للمنظمة العالمية لمناهضة التعذيب.']),
          ('2026', ['تقرير مشترك لـ«رصد» واللجنة الدولية للحقوقيين عن تعاون الاتحاد الأوروبي مع ليبيا في ملف الهجرة.', 'الحصول على زمالة الجمعية الملكية للفنون.'])]
    tl_html = '<ol class="tl">' + ''.join(f'<li><span class="y">{y}</span><div>' + ''.join(f'<p>{p}</p>' for p in ps) + '</div></li>' for y, ps in tl) + '</ol>'
    areas = '<ul class="inline">' + ''.join(f'<li>{a}</li>' for a in [
        'توثيق الانتهاكات الجسيمة', 'المحكمة الجنائية الدولية', 'آليات حقوق الإنسان الأممية',
        'الاعتقال التعسفي والإخفاء القسري', 'حرية التعبير', 'إدارة منظمات المجتمع المدني']) + '</ul>'
    members = items([('2026', 'زميل', 'الجمعية الملكية للفنون والصناعات والتجارة، لندن', None),
                     ('2025', 'عضو الجمعية العامة', 'المنظمة العالمية لمناهضة التعذيب (OMCT)، جنيف', None),
                     ('2024', 'جائزة كتابة', 'المركز الدولي للعدالة الانتقالية (ICTJ)', None)], ['award', 'shield', 'pen-line'])
    ids = pairs([(ic('orcid', True) + 'ORCID', ext('https://orcid.org/0009-0000-8653-0384', '0009-0000-8653-0384')),
                 (ic('googlescholar', True) + 'Google Scholar', ext('https://scholar.google.com/citations?user=PsMvNR0AAAAJ', 'PsMvNR0AAAAJ')),
                 (ic('wikidata', True) + 'Wikidata', ext('https://www.wikidata.org/wiki/Q136680124', 'Q136680124'))])
    main = f'''
<div class="ph"><h1>التعريف</h1><p>كتبتُ السِّيَر في هذه الصفحة بصيغة الغائب ليستخدمها الصحفيون ومنظّمو الفعاليات كما هي.</p></div>
{g('media', 'للإعلام', MEDIA_AR)}
{g('bio', 'السيرة الكاملة', bio)}
{g('timeline', 'محطات', tl_html)}
{g('areas', 'مجالات العمل', areas)}
{g('members', 'عضويات', members)}
{g('press', 'في الإعلام', '<p class="more"><a href="' + rel('ar/about/', 'ar/work/') + '#coverage">التغطيات والبيانات' + ARROW() + '</a></p>')}
{g('ids', 'الملفات البحثية', ids)}
'''
    return page('ar', 'about', main)

def ar_contact():
    direct, prof = contact_rows('ar')
    note = '<p class="note">الرجاء عدم إرسال تفاصيل الحالات أو أسماء الضحايا أو بيانات الشهود هنا. للإبلاغ عن انتهاك في ليبيا، تواصل مع منظمة رصد الجرائم في ليبيا عبر <a href="https://lcw.ngo/" target="_blank" rel="noopener">lcw.ngo</a> لتصل المعلومات إلى فريق التوثيق.</p>'
    main = f'''
<div class="ph"><h1>التواصل</h1><p>للمقابلات ودعوات المشاركة والأبحاث والتعاون. أقرأ كل رسالة، وقد يستغرق الرد بضعة أيام.</p></div>
{g('direct', 'البريد والهاتف', direct)}
{g('profiles', 'الحسابات', prof)}
{g('cases', 'الإبلاغ عن حالة', note)}
'''
    return page('ar', 'contact', main, script=True)

def ar_privacy():
    main = f'''
<div class="ph"><h1>الخصوصية والإشعار القانوني</h1><p>كيف يتعامل هذا الموقع مع البيانات الشخصية، وشروط استخدام ما أنشره فيه.</p></div>
{g('notice', 'الإشعار', legal(PRIV_AR, 'آخر تحديث: 13 ديسمبر 2026'))}
'''
    return page('ar', 'privacy', main, script=True)

def notfound():
    css = 'style.css' if PREVIEW else '/style.css'
    h_en = 'index.html' if PREVIEW else '/'
    h_ar = 'ar/index.html' if PREVIEW else '/ar/'
    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | Ali Alaspli</title>
<meta name="robots" content="noindex, follow">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="{css}">
</head>
<body>
<main class="wrap nf">
<h1>Page not found</h1>
<p>This page does not exist or has moved. <a href="{h_en}">Go to the home page</a>.</p>
<p lang="ar" dir="rtl" style="font-family:'IBM Plex Sans Arabic',sans-serif">هذه الصفحة غير موجودة أو نُقلت. <a href="{h_ar}">الصفحة الرئيسية</a>.</p>
</main>
</body>
</html>
'''

def work_page(lang):
    ar = lang == 'ar'
    outlets = items([
      ('بالعربية' if ar else 'Arabic', 'الجزيرة' if ar else 'Al Jazeera', 'صفحة الكاتب' if ar else 'Author page', AJ_AUTHOR),
      ('بالعربية' if ar else 'Arabic', 'العربي الجديد' if ar else 'Al-Araby Al-Jadeed', 'صفحة الكاتب' if ar else 'Author page', ARABY),
      ('بالعربية' if ar else 'Arabic', 'عربي21' if ar else 'Arabi21', 'صفحة الكاتب' if ar else 'Author page', ARABI21),
      ('بالإنجليزية' if ar else 'English', 'مركز Ceasefire للحقوق المدنية' if ar else 'Ceasefire Centre for Civilian Rights', 'صفحة الكاتب' if ar else 'Author page', CF_AUTHOR),
    ], ['newspaper', 'newspaper', 'newspaper', 'globe'])
    if ar:
        intro = 'مقالات كتبتها، وبيانات ألقيتها، وتقارير أصدرتها منظمة رصد الجرائم في ليبيا التي أديرها، وتغطيات لعملي. نوع كل عنصر مكتوب بجانب تاريخه.'
        secs = [('articles', 'مقالات', work_items(by_kind('article'), lang, True)),
                ('statements', 'بيانات', work_items(by_kind('statement'), lang, True)),
                ('reports', 'تقارير مؤسسية', '<p class="note">تقارير تصدرها منظمة رصد الجرائم في ليبيا بصفتها المؤسسية، وتعمل عليها فرق المنظمة.</p>' + work_items(by_kind('report'), lang, True)),
                ('coverage', 'في الإعلام', work_items(by_kind('press'), lang, True)),
                ('outlets', 'أين أكتب', outlets)]
        h1 = 'أعمال'
    else:
        intro = 'Articles I wrote, statements I delivered, reports published by Libya Crimes Watch, which I lead, and coverage of my work. Each entry is labelled with its type next to the date.'
        secs = [('articles', 'Articles', work_items(by_kind('article'), lang, True)),
                ('statements', 'Statements', work_items(by_kind('statement'), lang, True)),
                ('reports', 'Institutional reports', '<p class="note">Reports that Libya Crimes Watch publishes as an organisation. Its teams research and write them.</p>' + work_items(by_kind('report'), lang, True)),
                ('coverage', 'Coverage', work_items(by_kind('press'), lang, True)),
                ('outlets', 'Where I write', outlets)]
        h1 = 'Work'
    main = f'<div class="ph"><h1>{h1}</h1><p>{intro}</p></div>\n' + '\n'.join(g(i, l, c) for i, l, c in secs) + '\n'
    return page(lang, 'work', main)

def en_work(): return work_page('en')
def ar_work(): return work_page('ar')

BUILD = {('en', 'home'): en_home, ('en', 'about'): en_about, ('en', 'work'): en_work, ('en', 'contact'): en_contact, ('en', 'privacy'): en_privacy,
         ('ar', 'home'): ar_home, ('ar', 'about'): ar_about, ('ar', 'work'): ar_work, ('ar', 'contact'): ar_contact, ('ar', 'privacy'): ar_privacy}
for (lang, key), fn in BUILD.items():
    p = os.path.join(OUT, PATHS[lang][key], 'index.html')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(fn())
open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(notfound())
css = open(os.path.join(HERE, 'main.css')).read()
fonts = open(os.path.join(HERE, 'fontfaces.css')).read()
CSS_OUT = (css.replace('*,*::before', '/* fonts: IBM Plex, self-hosted, SIL Open Font License */\n' + fonts + '\n*,*::before', 1))
import re as _r2
_m = _r2.sub(r'/\*.*?\*/', '', CSS_OUT, flags=_r2.S)
_parts = _r2.split(r'("[^"]*"|\'[^\']*\')', _m)
for _i in range(0, len(_parts), 2):
    _p = _r2.sub(r'\s+', ' ', _parts[_i])
    _parts[_i] = _r2.sub(r'\s*([{};,>])\s*', r'\1', _p).replace(';}', '}')
_m = ''.join(_parts)
open(os.path.join(OUT, 'style.css'), 'w').write('/* aliaspli.com stylesheet, built from build/main.css. Fonts: IBM Plex, Newsreader, Noto Naskh Arabic (SIL OFL). Icons: Lucide (ISC), Simple Icons (CC0). */\n' + _m.strip() + '\n')
urls = []
for key in ('home', 'about', 'work', 'contact', 'privacy'):
    for lang in ('en', 'ar'):
        alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE + PATHS[l][key]}"/>' for l in ('en', 'ar'))
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE + PATHS["en"][key]}"/>'
        urls.append(f'  <url>\n    <loc>{SITE + PATHS[lang][key]}</loc>{alts}\n    <lastmod>{UPDATED}</lastmod>\n  </url>')
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n')
print('built', OUT)
