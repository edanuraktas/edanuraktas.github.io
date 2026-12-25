"""Builds the website (English at the root, Turkish in tr/).

Edit the settings or texts below, then run:  python build.py
No extra packages are needed.
"""
import html
from pathlib import Path

# ---------------------------------------------------------------- settings
EMAIL = ""      # type your address between the quotes, then run: python build.py
LINKEDIN = "https://www.linkedin.com/in/eda-akta%C5%9F"
CV_EN = "assets/cv/Edanur-Aktas-CV-EN.pdf"   # shown only if the file exists
CV_TR = "assets/cv/Edanur-Aktas-CV-TR.pdf"
GITHUB = "https://github.com/edanuraktas"
SITE = "https://edanuraktas.github.io/"
NAME = "Edanur Aktaş"

ROOT = Path(__file__).resolve().parent
NAV = ["about", "projects", "skills", "background", "cv", "contact"]
MSHA_URL = "https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp"
TUIK_URL = "https://www.tuik.gov.tr"

# ---------------------------------------------------------------- texts
T = {
"en": {
 "nav": {"about": "About", "projects": "Projects", "skills": "Skills", "background": "Background", "cv": "CV", "contact": "Contact"},
 "switch": "Türkçe", "skip": "Skip to content", "menu": "Main navigation",
 "home_title": "Actuarial Sciences Student",
 "home_desc": "Portfolio of Edanur Aktaş, Actuarial Sciences student at Kırıkkale University: exposure-based risk analysis, insurance and statistical modelling.",
 "headline": "Actuarial Sciences student, learning to measure risk",
 "intro": "I am an undergraduate at Kırıkkale University. I use this site to share what I am studying, the research project I am developing and what I want to learn next.",
 "facts": [("Expected graduation", "June 2027"), ("Focus", "Actuarial science, risk analysis and statistical modelling"), ("Looking for", "An internship in Istanbul or Ankara, or an entry-level role after graduation")],
 "see": "See projects", "cv_link": "View CV",
 "selected": "Student projects", "interests": "Areas I want to learn more about",
 "interest_list": ["Actuarial science", "Insurance and pricing", "Risk analysis", "Statistical modelling", "Financial data analysis", "Portfolio and investment analysis", "Reinsurance"],
 "about_h": "About",
 "about": [("My studies", ["I study Actuarial Sciences at Kırıkkale University and expect to graduate in June 2027. My relevant coursework includes pension, life and non-life insurance mathematics and financial mathematics."]),
           ("What I am curious about", ["I want to understand why risk differs between groups. In my research project I am learning that a count of injuries means little until it is set against the hours in which they could have occurred."]),
           ("What I am learning now", ["Count regression, model diagnostics and how to report uncertainty honestly. I am also improving my Python and R."]),
           ("My goals", ["I am looking for an internship in Istanbul or Ankara where I can learn from people working in actuarial science, insurance, finance, risk or data analysis, and an entry-level role after I graduate.",
                         "In the longer term I would like to pursue postgraduate study in the United Kingdom and build an international career in actuarial and financial services."])],
 "projects_h": "Projects",
 "projects_intro": "Each entry states what has been done and what has not.",
 "ongoing_h": "Ongoing", "completed_h": "Completed", "planned_h": "Planned",
 "completed_none": "No project is listed as completed yet.",
 "planned": [("Insurance pricing", "Claim frequency, severity and pure premium."), ("Generalized linear models", "Model choice and diagnostics for insurance data."), ("Regression analysis", "Linear and logistic regression studies."), ("Financial data analysis", "Return, volatility and portfolio risk.")],
 "all": "All projects", "read": "Read about this project", "back": "Back to projects",
 "labels": ["Research question", "Data source", "Data structure", "Methodology", "Work completed", "Current status", "Limitations", "Technical tools", "GitHub repository"],
 "tbc": "To be confirmed", "no_repo": "Not yet published.",
 "skills_h": "Skills",
 "skills_intro": "I am a student and still developing all of these. The groups separate what I have practised in my research project from what I am learning.",
 "applied": "Practised in my research project", "studying": "Learning in courses and on my own",
 "skills": [("Programming and data analysis", ["Mine-year panel data preparation", "Structural data checks"], ["Python", "R", "SPSS (basic)"]),
            ("Statistical methods", ["Exposure-adjusted count modelling", "Preliminary Poisson and negative binomial diagnostics"], ["Linear and logistic regression", "Generalized linear models", "Statistical inference"]),
            ("Actuarial and financial knowledge", [], ["Insurance mathematics", "Financial mathematics", "Insurance pricing", "Frequency-severity modelling", "Reinsurance"])],
 "tools_h": "Research and reporting tools", "tools": "Excel, SPSS (basic), Git and GitHub. I use or am learning these; no certification is claimed.",
 "background_h": "Background",
 "edu_h": "Education", "edu": ("BSc Actuarial Sciences", "Kırıkkale University", "Expected graduation: June 2027"),
 "dev_h": "Professional development", "dev_org": "SEGEM (Insurance Training Center, Türkiye)",
 "dev": ["Technical Personnel (Teknik Personel): exam passed, certificate held", "Actuarial Examinations, Level 1, Financial Mathematics: passed"],
 "exp_h": "Internship", "exp_role": "Finance Intern, Doğuş Yayın Grubu", "exp_date": "August 2025 to September 2025",
 "exp": ["Supported daily financial operations in the finance department.", "Helped track cheque, promissory note and debt payment processes, and contributed to preparing and updating payment plans and tables.", "Observed cash counts and daily transaction control processes, gaining insight into how operations run.", "Supported the regular tracking and recording of financial data."],
 "courses_h": "Relevant courses", "courses": "Pension Mathematics, Life Insurance Mathematics, Non-Life Insurance Mathematics, Financial Mathematics",
 "lang_h": "Languages", "langs": ["English: A2"],
 "res_h": "Student research", "res_role": "Research project: mining injury records", "res_date": "Ongoing",
 "journey_h": "Learning journey", "journey": [("Summer 2025", "Finance internship at Doğuş Yayın Grubu."), ("December 2026", "Published my first web page using HTML, CSS, Git and GitHub Pages."), ("Now", "Developing my research project on mining injury records."), ("June 2027", "Expected graduation.")],
 "res": "Data preparation, structural checks and preliminary model diagnostics on MSHA data.",
 "cv_h": "Curriculum vitae", "profile_h": "Profile", "download": "Download PDF CV", "no_pdf": "The PDF version has not been added yet.",
 "contact_h": "Contact", "contact_intro": "I welcome messages about internships and entry-level roles.",
 "email": "Email", "email_tbc": "Address to be added", "linkedin": "LinkedIn", "linkedin_tbc": "Profile to be added", "profile": "Profile",
},
"tr": {
 "nav": {"about": "Hakkımda", "projects": "Projeler", "skills": "Yetkinlikler", "background": "Geçmiş", "cv": "Özgeçmiş", "contact": "İletişim"},
 "switch": "English", "skip": "İçeriğe geç", "menu": "Ana menü",
 "home_title": "Aktüerya Bilimleri Öğrencisi",
 "home_desc": "Kırıkkale Üniversitesi Aktüerya Bilimleri öğrencisi Edanur Aktaş'ın portföyü: maruziyete dayalı risk analizi, sigortacılık ve istatistiksel modelleme.",
 "headline": "Riski ölçmeyi öğrenen bir aktüerya öğrencisiyim",
 "intro": "Kırıkkale Üniversitesi'nde lisans öğrencisiyim. Bu sitede derslerimi, geliştirmekte olduğum araştırma projesini ve sırada neleri öğrenmek istediğimi paylaşıyorum.",
 "facts": [("Beklenen mezuniyet", "Haziran 2027"), ("Odak", "Aktüerya, risk analizi ve istatistiksel modelleme"), ("Aradığım fırsat", "İstanbul veya Ankara'da staj ya da mezuniyet sonrası başlangıç düzeyi pozisyon")],
 "see": "Projeleri incele", "cv_link": "Özgeçmişi görüntüle",
 "selected": "Öğrenci projeleri", "interests": "Daha fazlasını öğrenmek istediğim alanlar",
 "interest_list": ["Aktüerya bilimi", "Sigortacılık ve fiyatlandırma", "Risk analizi", "İstatistiksel modelleme", "Finansal veri analizi", "Portföy ve yatırım analizi", "Reasürans"],
 "about_h": "Hakkımda",
 "about": [("Eğitimim", ["Kırıkkale Üniversitesi Aktüerya Bilimleri bölümünde okuyorum; Haziran 2027'de mezun olmayı bekliyorum. İlgili derslerim arasında emeklilik, hayat ve hayat dışı sigorta matematiği ile finansal matematik bulunuyor."]),
           ("Merak ettiklerim", ["Riskin gruplar arasında neden farklılaştığını anlamak istiyorum. Araştırma projemde, yaralanma sayısının çalışma saatleriyle birlikte ele alınmadıkça çok az şey söylediğini öğreniyorum."]),
           ("Şu an öğrendiklerim", ["Sayım regresyonu, model tanı incelemeleri ve belirsizliğin dürüstçe raporlanması. Python ve R becerilerimi de geliştiriyorum."]),
           ("Hedeflerim", ["İstanbul veya Ankara'da aktüerya, sigortacılık, finans, risk ya da veri analizi alanında çalışanlardan öğrenebileceğim bir staj, mezuniyet sonrasında ise başlangıç düzeyi bir pozisyon arıyorum.",
                           "Uzun vadede Birleşik Krallık'ta lisansüstü eğitim almak ve aktüerya ile finansal hizmetlerde uluslararası bir kariyer kurmak istiyorum."])],
 "projects_h": "Projeler",
 "projects_intro": "Her başlıkta nelerin yapıldığı ve nelerin henüz yapılmadığı açıkça belirtilir.",
 "ongoing_h": "Devam eden", "completed_h": "Tamamlanan", "planned_h": "Planlanan",
 "completed_none": "Henüz tamamlanmış olarak listelenen bir proje yok.",
 "planned": [("Sigorta fiyatlandırması", "Hasar frekansı, şiddeti ve saf prim."), ("Genelleştirilmiş doğrusal modeller", "Sigorta verisinde model seçimi ve tanı testleri."), ("Regresyon analizi", "Doğrusal ve lojistik regresyon çalışmaları."), ("Finansal veri analizi", "Getiri, oynaklık ve portföy riski.")],
 "all": "Tüm projeler", "read": "Projeyi incele", "back": "Projelere dön",
 "labels": ["Araştırma sorusu", "Veri kaynağı", "Veri yapısı", "Yöntem", "Tamamlanan çalışmalar", "Güncel durum", "Sınırlılıklar", "Teknik araçlar", "GitHub deposu"],
 "tbc": "Onay bekliyor", "no_repo": "Henüz yayımlanmadı.",
 "skills_h": "Yetkinlikler",
 "skills_intro": "Öğrenciyim ve bu becerilerin tümünü geliştirmeye devam ediyorum. Araştırma projemde uyguladıklarım ile öğrenmekte olduklarım ayrı gösterilmiştir.",
 "applied": "Araştırma projemde uyguladıklarım", "studying": "Derslerde ve kendi çalışmamda öğrendiklerim",
 "skills": [("Programlama ve veri analizi", ["Maden-yıl panel verisinin hazırlanması", "Veri yapısı kontrolleri"], ["Python", "R", "SPSS (temel düzey)"]),
            ("İstatistiksel yöntemler", ["Maruziyete göre düzeltilmiş sayım modellemesi", "Poisson ve negatif binom için ön tanı incelemeleri"], ["Doğrusal ve lojistik regresyon", "Genelleştirilmiş doğrusal modeller", "İstatistiksel çıkarım"]),
            ("Aktüerya ve finans bilgisi", [], ["Sigorta matematiği", "Finans matematiği", "Sigorta fiyatlandırması", "Frekans-şiddet modellemesi", "Reasürans"])],
 "tools_h": "Araştırma ve raporlama araçları", "tools": "Excel, SPSS (temel düzey), Git ve GitHub. Bu araçları kullanıyor veya öğreniyorum; sertifika iddiası yoktur.",
 "background_h": "Eğitim ve deneyim",
 "edu_h": "Eğitim", "edu": ("Aktüerya Bilimleri Lisans", "Kırıkkale Üniversitesi", "Beklenen mezuniyet: Haziran 2027"),
 "dev_h": "Mesleki gelişim", "dev_org": "SEGEM (Sigortacılık Eğitim Merkezi)",
 "dev": ["Teknik Personel: sınav başarıyla geçildi, belge mevcut", "Aktüerlik Sınavları, 1. Seviye, Finansal Matematik: başarılı"],
 "exp_h": "Staj", "exp_role": "Finansman Stajyeri, Doğuş Yayın Grubu", "exp_date": "Ağustos 2025 – Eylül 2025",
 "exp": ["Finansman departmanında günlük finansal operasyonlara destek sağladım.", "Çek, senet ve borç ödeme süreçlerinin takibinde görev aldım; ödeme planları ve tablolarının hazırlanmasına ve güncellenmesine katkıda bulundum.", "Kasa sayımı ve günlük işlem kontrol süreçlerini gözlemleyerek operasyonel işleyiş hakkında deneyim kazandım.", "Finansal verilerin düzenli takibine ve kayıt altına alınmasına destek verdim."],
 "courses_h": "İlgili dersler", "courses": "Emeklilik Matematiği, Hayat Sigortaları Matematiği, Hayat Dışı Sigorta Matematiği, Finansal Matematik",
 "lang_h": "Diller", "langs": ["İngilizce: A2"],
 "res_h": "Öğrenci araştırması", "res_role": "Araştırma projesi: maden yaralanma kayıtları", "res_date": "Devam ediyor",
 "journey_h": "Öğrenme yolculuğum", "journey": [("Yaz 2025", "Doğuş Yayın Grubu'nda finansman stajı."), ("Aralık 2026", "HTML, CSS, Git ve GitHub Pages ile ilk web sayfamı yayımladım."), ("Şimdi", "Maden yaralanma kayıtları üzerine araştırma projemi geliştiriyorum."), ("Haziran 2027", "Beklenen mezuniyet.")],
 "res": "MSHA verisi üzerinde veri hazırlama, yapı kontrolleri ve ön model tanı incelemeleri.",
 "cv_h": "Özgeçmiş", "profile_h": "Profil", "download": "PDF özgeçmişi indir", "no_pdf": "PDF sürümü henüz eklenmedi.",
 "contact_h": "İletişim", "contact_intro": "Staj ve başlangıç düzeyi pozisyonlar için iletişime geçebilirsiniz.",
 "email": "E-posta", "email_tbc": "Adres eklenecek", "linkedin": "LinkedIn", "linkedin_tbc": "Profil eklenecek", "profile": "Profil",
},
}

PROJECTS = [
 {"slug": "mining-risk", "kind": "primary", "source_url": MSHA_URL,
  "en": {"title": "Mining Risk Heterogeneity and Expected Loss Analysis",
    "role": "Student research project", "status": "Independent work, in progress",
    "summary": "How does the frequency of injury records reported to MSHA differ between mines once hours worked are taken into account?",
    "note": "The dependent variable is the number of injury records reported to MSHA, not the number of physical accidents.",
    "figures": [("33,571", "mines"), ("357,934", "mine-year observations"), ("242,741", "operator records reported to MSHA"), ("12,691,315,742", "recorded work hours")],
    "question": "How heterogeneous is mining risk, measured as the frequency of injury records reported to MSHA relative to hours worked, and how uncertain are relative risk comparisons?",
    "source": "U.S. Mine Safety and Health Administration (MSHA) open data",
    "structure": "Mine-year panel. Main analysis period: 2000 to 2025.",
    "method": ["Exposure-adjusted modelling with hours worked as exposure", "Poisson regression and negative binomial modelling", "Relative risk measurement and its uncertainty", "A frequency-severity research framework"],
    "done": ["Data preparation", "Structural checks", "Preliminary model diagnostics"],
    "status_text": "Ongoing. This is not a completed study: no final coefficients, significance results, conclusions or severity model results are reported.",
    "limits": ["Records depend on reporting to MSHA, so under-reporting is possible.", "The data are observational; differences are not causal effects.", "Repeated observations of the same mine are not independent.", "Annual aggregation hides changes within a year."],
    "tools": "To be confirmed"},
  "tr": {"title": "Madencilikte Risk Heterojenliği ve Beklenen Kayıp Analizi",
    "role": "Öğrenci araştırma projesi", "status": "Bağımsız çalışma, devam ediyor",
    "summary": "Çalışılan saatler hesaba katıldığında, MSHA'ya bildirilen yaralanma kaydı sıklığı madenler arasında nasıl farklılaşıyor?",
    "note": "Bağımlı değişken, fiziksel kaza sayısı değil, MSHA'ya bildirilen yaralanma kaydı sayısıdır.",
    "figures": [("33.571", "maden"), ("357.934", "maden-yıl gözlemi"), ("242.741", "MSHA'ya bildirilen işletmeci kaydı"), ("12.691.315.742", "kayıtlı çalışma saati")],
    "question": "MSHA'ya bildirilen yaralanma kayıtlarının çalışma saatine göre sıklığıyla ölçülen maden riski ne kadar heterojendir ve göreli risk karşılaştırmaları ne ölçüde belirsizdir?",
    "source": "ABD Maden Güvenliği ve Sağlığı İdaresi (MSHA) açık verisi",
    "structure": "Maden-yıl panel verisi. Ana analiz dönemi: 2000–2025.",
    "method": ["Çalışma saatinin maruziyet olarak kullanıldığı modelleme", "Poisson regresyonu ve negatif binom modellemesi", "Göreli risk ölçümü ve belirsizliği", "Frekans-şiddet araştırma çerçevesi"],
    "done": ["Veri hazırlama", "Yapı kontrolleri", "Ön model tanı incelemeleri"],
    "status_text": "Devam ediyor. Tamamlanmış bir çalışma değildir: nihai katsayı, anlamlılık sonucu, yargı veya şiddet modeli sonucu paylaşılmamaktadır.",
    "limits": ["Kayıtlar MSHA'ya yapılan bildirime bağlıdır; eksik bildirim olabilir.", "Veri gözlemseldir; farklar nedensel etki olarak yorumlanamaz.", "Aynı madenin tekrarlı gözlemleri birbirinden bağımsız değildir.", "Yıllık toplulaştırma, yıl içindeki değişimleri gizler."],
    "tools": "Onay bekliyor"}},
 {"slug": "traffic-accidents", "kind": "secondary", "source_url": TUIK_URL,
  "en": {"title": "Provincial Traffic Accident Data Analysis in Türkiye",
    "role": "Secondary student investigation", "status": "Exploratory, no published results",
    "summary": "A descriptive and comparative look at provinces, used to examine how far ideas about risk measurement carry to another setting.",
    "note": "This is a secondary generalizability investigation, separate from the mining analysis.",
    "figures": [("81", "provinces"), ("891", "province-year observations"), ("2015–2025", "period")],
    "question": "How do provinces compare, and how far do the risk measurement ideas used for mining carry over to traffic accident data?",
    "source": "Turkish Statistical Institute (TÜİK)",
    "structure": "Balanced panel of 81 provinces over 11 years: 891 province-year observations.",
    "method": ["Descriptive analysis", "Comparative analysis"],
    "done": ["To be confirmed"],
    "status_text": "Exploratory. No results or conclusions are reported.",
    "limits": ["Province totals cannot describe individual road users.", "Comparing counts requires a suitable exposure measure.", "Differences in recording between places or years can affect comparisons."],
    "tools": "To be confirmed"},
  "tr": {"title": "Türkiye'de İl Bazında Trafik Kazası Veri Analizi",
    "role": "İkincil öğrenci incelemesi", "status": "Keşif aşamasında, yayımlanmış sonuç yok",
    "summary": "Risk ölçümüne ilişkin yaklaşımların başka bir alana ne ölçüde taşınabildiğini görmek için illerin betimsel ve karşılaştırmalı incelemesi.",
    "note": "Maden analizinden ayrı, ikincil bir genellenebilirlik incelemesidir.",
    "figures": [("81", "il"), ("891", "il-yıl gözlemi"), ("2015–2025", "dönem")],
    "question": "İller birbiriyle nasıl karşılaştırılır ve madencilikte kullanılan risk ölçümü yaklaşımları trafik kazası verisine ne ölçüde taşınabilir?",
    "source": "Türkiye İstatistik Kurumu (TÜİK)",
    "structure": "81 il ve 11 yıldan oluşan dengeli panel: 891 il-yıl gözlemi.",
    "method": ["Betimsel analiz", "Karşılaştırmalı analiz"],
    "done": ["Onay bekliyor"],
    "status_text": "Keşif aşamasında. Sonuç veya yargı paylaşılmamaktadır.",
    "limits": ["İl toplamları bireysel yol kullanıcılarını açıklayamaz.", "Sayıların karşılaştırılması uygun bir maruziyet ölçüsü gerektirir.", "Yerler veya yıllar arasındaki kayıt farklılıkları karşılaştırmaları etkileyebilir."],
    "tools": "Onay bekliyor"}},
]

OLD_PAGES = {"claim-frequency": "index", "claim-severity": "index", "pure-premium": "index",
             "customer-risk": "index", "portfolio-risk": "index", "mining-accident-risk": "mining-risk"}


def e(value):
    return html.escape(value, quote=True)


def ul(items, cls=""):
    attr = f' class="{cls}"' if cls else ""
    return f"<ul{attr}>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def path_of(lang, page):
    return ("tr/" if lang == "tr" else "") + page


def url_of(lang, page):
    p = path_of(lang, page)
    return SITE + (p[:-len("index.html")] if p.endswith("index.html") else p)


def rows(pairs):
    return '<dl class="rows">' + "".join(f"<div><dt>{e(a)}</dt><dd>{b}</dd></div>" for a, b in pairs) + "</dl>"


def figures(data):
    return '<dl class="figures">' + "".join(f"<div><dd>{e(v)}</dd><dt>{e(k)}</dt></div>" for v, k in data) + "</dl>"


def layout(lang, page, title, desc, body, active=""):
    t = T[lang]
    own = path_of(lang, page)
    up = "../" * own.count("/")             # path back to the site root
    home = up + ("tr/" if lang == "tr" else "")
    other = "en" if lang == "tr" else "tr"
    current = ' aria-current="page"'
    target = lambda key: "projects/index.html" if key == "projects" else key + ".html"
    links = "".join(f'<a href="{home}{target(k)}"{current if k == active else ""}>{t["nav"][k]}</a>' for k in NAV)
    full = f"{title} | {NAME}"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(full)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{url_of(lang, page)}">
  <link rel="alternate" hreflang="en" href="{url_of("en", page)}">
  <link rel="alternate" hreflang="tr" href="{url_of("tr", page)}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(full)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url_of(lang, page)}">
  <link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{up}style.css">
</head>
<body>
<a class="skip" href="#content">{t["skip"]}</a>
<header><div class="wrap bar">
  <a class="brand" href="{home}index.html">{NAME}</a>
  <nav aria-label="{t["menu"]}">{links}</nav>
  <a class="lang" href="{up}{path_of(other, page)}" lang="{other}" hreflang="{other}">{t["switch"]}</a>
</div></header>
<main id="content" class="wrap">
{body}
</main>
<footer><div class="wrap">© 2026 {NAME}. <a href="{GITHUB}">GitHub</a></div></footer>
</body>
</html>
"""


def write(rel, text):
    f = ROOT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")


def block(title, content):
    return f'<section class="split"><h2>{e(title)}</h2><div>{content}</div></section>'


def project_entry(lang, p, prefix):
    d, t = p[lang], T[lang]
    return f"""<article class="entry {p["kind"]}">
  <p class="meta">{e(d["role"])}. {e(d["status"])}.</p>
  <h3><a href="{prefix}{p["slug"]}.html">{e(d["title"])}</a></h3>
  <p>{e(d["summary"])}</p>
  {figures(d["figures"])}
  <p><a href="{prefix}{p["slug"]}.html">{t["read"]}</a></p>
</article>"""


def contact_rows(lang, placeholders=True):
    t = T[lang]
    mail = f'<a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>' if EMAIL else f'<span class="pending">{t["email_tbc"]}</span>'
    linked = f'<a href="{e(LINKEDIN)}">linkedin.com/in/eda-aktaş</a>' if LINKEDIN else f'<span class="pending">{t["linkedin_tbc"]}</span>'
    first = [(t["email"], mail)] if EMAIL or placeholders else []
    return rows(first + [("GitHub", f'<a href="{GITHUB}">github.com/edanuraktas</a>'), (t["linkedin"], linked)])


def cv_download(lang, up):
    t = T[lang]
    pdf = CV_TR if lang == "tr" else CV_EN
    if (ROOT / pdf).is_file():
        return f'<a class="button" href="{up}{pdf}" download>{t["download"]}</a>'
    return f'<p class="pending">{t["no_pdf"]}</p>'


def experience(lang):
    t = T[lang]
    return f'<h3>{t["exp_role"]}</h3><p class="meta">{t["exp_date"]}</p>{ul(t["exp"])}'


def education(lang):
    a, b, c = T[lang]["edu"]
    x = T[lang]
    return f"<h3>{e(a)}</h3><p>{e(b)}</p><p class='meta'>{e(c)}</p><p>{x['courses_h']}: {e(x['courses'])}.</p>"


def development(lang):
    t = T[lang]
    return f'<h3>{t["dev_org"]}</h3>{ul(t["dev"])}'


def build_language(lang):
    t = T[lang]
    out = lambda page, *args, **kw: write(path_of(lang, page), layout(lang, page, *args, **kw))
    up = "../" if lang == "tr" else ""

    # Home
    body = f"""<div class="hero">
  <h1>{e(t["headline"])}</h1>
  <p class="lead">{e(t["intro"])}</p>
  {rows([(a, e(b)) for a, b in t["facts"]])}
  <p class="actions"><a class="button" href="projects/index.html">{t["see"]}</a><a href="cv.html">{t["cv_link"]}</a><a href="contact.html">{t["nav"]["contact"]}</a></p>
</div>
""" + block(t["selected"], "".join(project_entry(lang, p, "projects/") for p in PROJECTS)) \
    + block(t["courses_h"], f'<p>{e(t["courses"])}.</p>') \
    + block(t["journey_h"], rows([(a, e(b)) for a, b in t["journey"]])) \
    + block(t["interests"], ul(t["interest_list"], "columns"))
    out("index.html", t["home_title"], t["home_desc"], body)

    # About
    body = f'<h1>{t["about_h"]}</h1>' + "".join(block(h, "".join(f"<p>{e(x)}</p>" for x in ps)) for h, ps in t["about"])
    out("about.html", t["about_h"], t["about"][0][1][0], body, active="about")

    # Project list
    planned = rows([(a, e(b)) for a, b in t["planned"]])
    body = f'<h1>{t["projects_h"]}</h1><p class="lead">{t["projects_intro"]}</p>' \
        + block(t["ongoing_h"], "".join(project_entry(lang, p, "") for p in PROJECTS)) \
        + block(t["completed_h"], f'<p>{t["completed_none"]}</p>') + block(t["planned_h"], planned)
    out("projects/index.html", t["projects_h"], t["projects_intro"], body, active="projects")

    # Project pages
    for p in PROJECTS:
        d = p[lang]
        repo = f'<p class="pending">{t["no_repo"]}</p>'
        parts = [f"<p>{e(d['question'])}</p>", f'<p><a href="{p["source_url"]}">{e(d["source"])}</a></p>',
                 f"<p>{e(d['structure'])}</p>" + figures(d["figures"]), ul(d["method"]), ul(d["done"]),
                 f"<p>{e(d['status_text'])}</p>", ul(d["limits"]), f"<p>{e(d['tools'])}</p>", repo]
        body = f"""<div class="page-head"><p class="meta">{e(d["role"])}. {e(d["status"])}.</p>
<h1>{e(d["title"])}</h1><p class="lead">{e(d["summary"])}</p><p class="note">{e(d["note"])}</p></div>
""" + "".join(block(h, c) for h, c in zip(t["labels"], parts)) + f'<p class="end"><a href="index.html">{t["back"]}</a></p>'
        out(f"projects/{p['slug']}.html", d["title"], d["summary"], body, active="projects")

    # Skills
    body = f'<h1>{t["skills_h"]}</h1><p class="lead">{t["skills_intro"]}</p>'
    for name, applied, studying in t["skills"]:
        content = (f'<h3>{t["applied"]}</h3>{ul(applied)}' if applied else "") + f'<h3>{t["studying"]}</h3>{ul(studying)}'
        body += block(name, content)
    body += block(t["tools_h"], f'<p>{t["tools"]}</p>')
    out("skills.html", t["skills_h"], t["skills_intro"], body, active="skills")

    # Background
    research = f'<h3><a href="projects/mining-risk.html">{t["res_role"]}</a></h3><p class="meta">{t["res_date"]}</p><p>{t["res"]}</p>'
    body = f'<h1>{t["background_h"]}</h1>' + block(t["edu_h"], education(lang)) + block(t["dev_h"], development(lang)) \
        + block(t["exp_h"], experience(lang)) + block(t["res_h"], research) + block(t["journey_h"], rows([(a, e(b)) for a, b in t["journey"]]))
    out("background.html", t["background_h"], f'{t["edu"][0]}, {t["edu"][1]}. {t["exp_role"]}.', body, active="background")

    # CV
    interests = ", ".join(t["interest_list"])
    projects = "".join(f'<h3><a href="projects/{p["slug"]}.html">{e(p[lang]["title"])}</a></h3><p class="meta">{e(p[lang]["status"])}</p>' for p in PROJECTS)
    skills = "".join(f"<h3>{e(n)}</h3><p>{e(', '.join(a + s))}</p>" for n, a, s in t["skills"])
    body = f'<div class="page-head"><h1>{t["cv_h"]}</h1><p class="lead">{NAME}</p>{cv_download(lang, up)}</div>' \
        + block(t["contact_h"], contact_rows(lang, False)) + block(t["profile_h"], f'<p>{e(t["intro"])}</p><p>{e(interests)}.</p>') + block(t["edu_h"], education(lang)) \
        + block(t["exp_h"], experience(lang)) + block(t["projects_h"], projects) \
        + block(t["skills_h"], skills + f'<h3>{t["tools_h"]}</h3><p>{t["tools"]}</p>') \
        + block(t["dev_h"], development(lang)) + block(t["lang_h"], ul(t["langs"]))
    out("cv.html", t["cv_h"], f'{NAME}: {t["edu"][0]}, {t["edu"][1]}.', body, active="cv")

    # Contact
    body = f'<h1>{t["contact_h"]}</h1><p class="lead">{t["contact_intro"]}</p>{contact_rows(lang)}'
    out("contact.html", t["contact_h"], t["contact_intro"], body, active="contact")


def build():
    for lang in T:
        build_language(lang)
    # Keep old project addresses working by forwarding them.
    for old, new in OLD_PAGES.items():
        write(f"projects/{old}.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Page moved | {NAME}</title><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={new}.html"></head>
<body><p>This page has moved. <a href="{new}.html">Continue</a></p></body></html>
""")
    pages = ["index.html", "about.html", "projects/index.html", "skills.html", "background.html", "cv.html", "contact.html"]
    pages += [f"projects/{p['slug']}.html" for p in PROJECTS]
    urls = "".join(f"  <url><loc>{url_of(lang, p)}</loc></url>\n" for lang in T for p in pages)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    print("Site built:", len(pages) * len(T), "pages")


if __name__ == "__main__":
    build()
