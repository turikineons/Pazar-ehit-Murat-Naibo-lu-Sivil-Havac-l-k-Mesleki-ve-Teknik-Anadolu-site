# -*- coding: utf-8 -*-
"""Site sayfalarını üretir: her İHA ve üretici için ayrı HTML sayfası."""
import json
import os

import glossary_data as GD
import space_data as SD

OUT = os.path.dirname(os.path.abspath(__file__)) + "/public"

SCHOOL = "Pazar Şehit Murat Naiboğlu Sivil Havacılık Mesleki ve Teknik Anadolu Lisesi"

MAKERS = {
    "baykar": {"name": "Baykar", "slug": "baykar.html"},
    "tusas": {"name": "TUSAŞ", "slug": "tusas.html"},
}

P = [
    {
        "slug": "bayraktar-tb2",
        "name": "Bayraktar TB2",
        "maker": "baykar",
        "type": "Taktik SİHA · Orta İrtifa",
        "desc": "Orta irtifada, uzun havada kalış süresiyle keşif, gözetleme ve taarruz görevleri yapan taktik sınıf SİHA.",
        "long": [
            "Bayraktar TB2, orta irtifada uzun süre görev yapabilen taktik sınıf bir silahlı insansız hava aracıdır (SİHA). Gövde yapısı, yer kontrol istasyonu ve haberleşme altyapısı birlikte bir sistem olarak tasarlanmıştır.",
            "Keşif ve gözetleme görevlerinin yanında, kanat altı istasyonlarına taşıdığı görev yükleriyle taarruz görevleri de yapabilir. Tam otomatik iniş-kalkış, yedekli uçuş kontrol sistemi ve yer istasyonundan görev planlama kabiliyeti öne çıkan özellikleridir.",
            "Türk havacılık sanayisinin ihracat başarısının simgesi hâline gelen platform, bugün birçok ülkenin envanterinde yer alıyor. Havacılık eğitimi açısından da insansız sistemlerin tasarım, bakım ve görev planlama zincirini anlatan iyi bir örnektir.",
        ],
        "specs": [
            ("Sınıf", "Taktik SİHA"),
            ("Görev", "Keşif, gözetleme, taarruz"),
            ("Havada kalış", "Uzun süreli görev profili"),
            ("Kalkış / iniş", "Pistten, otomatik"),
            ("Üretici", "Baykar"),
        ],
        "images": ["img/tb2.jpg"],
        "credit": "Foto: Wikimedia Commons · CC BY-SA 4.0",
    },
    {
        "slug": "bayraktar-tb3",
        "name": "Bayraktar TB3",
        "maker": "baykar",
        "type": "Deniz Platformu SİHA",
        "desc": "Kısa pistli gemilerden kalkış ve iniş yapabilen, katlanabilir kanat yapısına sahip SİHA.",
        "long": [
            "Bayraktar TB3, kısa pistli gemilerden görev yapabilmesi için geliştirilen bir deniz platformu SİHA'sıdır. Kanatlarının katlanabilmesi, dar güvertelerde park ve hareket kolaylığı sağlar.",
            "TCG Anadolu ile birlikte Türkiye, denizden insansız hava gücü kullanabilen ülkeler arasına girdi. Gemiden kalkış-iniş denemeleri, insansız havacılıkta yeni bir görev alanı açtı.",
            "TB2 ile aynı görev anlayışını deniz ortamına taşıyan platform; keşif, gözetleme ve taarruz görevlerini deniz harekâtıyla bütünleştirir.",
        ],
        "specs": [
            ("Sınıf", "Deniz platformu SİHA"),
            ("Kalkış / iniş", "Kısa pistli gemiler"),
            ("Kanat", "Katlanabilir"),
            ("Görev", "Keşif, gözetleme, taarruz"),
            ("Üretici", "Baykar"),
        ],
        "images": ["img/tb3-alt.jpg", "img/tb3.jpg"],
        "credit": "Foto: Wikimedia Commons · CC0",
    },
    {
        "slug": "bayraktar-akinci",
        "name": "Bayraktar Akıncı",
        "maker": "baykar",
        "type": "Taarruzî İHA (TİHA)",
        "desc": "Yüksek faydalı yük kapasitesi ve yapay zekâ destekli görev sistemleriyle öne çıkan TİHA.",
        "long": [
            "Akıncı, taarruzî insansız hava aracı (TİHA) sınıfında geliştirilen, yüksek faydalı yük kapasitesine sahip bir platformdur. Çift turboprop motor yapısı ve geniş gövdesi, farklı görev yüklerinin aynı uçuşta taşınmasına imkân verir.",
            "Yapay zekâ destekli görev sistemleri, çoklu platform koordinasyonu ve gelişmiş haberleşme altyapısıyla ağ merkezli harekât anlayışına uygun tasarlanmıştır. Hava-yer görevlerinin yanında hava-hava görevleri için de geliştirme çalışmaları sürüyor.",
            "Akıncı, insansız sistemlerin yalnızca gözetleme aracı olmadığını; haberleşme düğümü, taarruz platformu ve görev yönetim merkezi olarak da kullanılabildiğini gösteren bir örnektir.",
        ],
        "specs": [
            ("Sınıf", "TİHA (taarruzî İHA)"),
            ("Faydalı yük", "Yüksek kapasiteli"),
            ("Motor", "Çift turboprop"),
            ("Görev", "Taarruz, keşif, hava-hava"),
            ("Üretici", "Baykar"),
        ],
        "images": ["img/akinci-alt.jpg", "img/akinci.jpg"],
        "credit": "Görseller: Wikimedia Commons · CC BY 4.0",
    },
    {
        "slug": "bayraktar-kizilelma",
        "name": "Bayraktar Kızılelma",
        "maker": "baykar",
        "type": "Jet Motorlu İnsansız Savaş Uçağı",
        "desc": "Jet motorlu, düşük görünürlüklü gövdeye sahip insansız savaş uçağı platformu.",
        "long": [
            "Kızılelma, jet motorlu insansız savaş uçağı (MİUS) sınıfında geliştirilen bir platformdur. Düşük görünürlüğü önceleyen gövde tasarımı ve jet itkisi, onu pervaneli İHA'lardan ayırır.",
            "Hava-hava muharebe, hava-yer taarruz ve gemiden konuşlu görevler için tasarlanıyor. İnsansız sistemlerin hız ve manevra açısından yeni bir sınıfa geçişini temsil eder.",
            "Kızılelma, insansız hava araçlarının gelecekte insanlı uçaklarla birlikte görev yapacağı “dost kanat” yaklaşımının Türkiye'deki öncü örneklerinden biri olarak gösteriliyor.",
        ],
        "specs": [
            ("Sınıf", "İnsansız savaş uçağı"),
            ("İtki", "Jet motoru"),
            ("Görev", "Hava-hava, hava-yer"),
            ("Tasarım", "Düşük görünürlük odaklı"),
            ("Üretici", "Baykar"),
        ],
        "images": ["img/kizilelma.jpg"],
        "credit": "Foto: Wikimedia Commons · CC BY 4.0",
    },
    {
        "slug": "bayraktar-kalkan",
        "name": "Bayraktar Kalkan",
        "maker": "baykar",
        "type": "Dikey İniş-Kalkışlı İHA (DİHA)",
        "desc": "Piste ihtiyaç duymadan dikey iniş-kalkış yapabilen, hızlı konuşlandırılabilen DİHA.",
        "long": [
            "Kalkan, dikey iniş-kalkış (VTOL) yapabilen bir insansız hava aracıdır. Pist gerektirmemesi, onu dar alanlarda, gemilerde ve ileri birliklerde kullanılabilir kılar.",
            "Hızlı konuşlandırma ve kısa hazırlık süresi, bu sınıf platformların en önemli avantajıdır. Gözetleme ve keşif görevlerinde birliklere yakın destek sağlar.",
            "DİHA sınıfı, sabit kanatlı İHA'ların uzun menziliyle çok rotorlu araçların pratikliğini birleştiren bir yaklaşımı temsil eder.",
        ],
        "specs": [
            ("Sınıf", "DİHA (dikey iniş-kalkış)"),
            ("Kalkış / iniş", "Pist gerektirmez"),
            ("Kullanım", "Dar alan, gemi, ileri birlik"),
            ("Görev", "Gözetleme, keşif"),
            ("Üretici", "Baykar"),
        ],
        "images": ["img/kalkan-gen.jpg"],
        "credit": "Foto: TUSAŞ",
    },
    {
        "slug": "anka",
        "name": "ANKA Ailesi",
        "maker": "tusas",
        "type": "ANKA-A · ANKA-B · ANKA-S",
        "desc": "Keşif, gözetleme ve taarruz görevlerini yerine getiren orta irtifa İHA ailesi.",
        "long": [
            "ANKA, TUSAŞ tarafından geliştirilen orta irtifa, uzun havada kalışlı insansız hava aracı ailesidir. ANKA-A, ANKA-B ve ANKA-S olarak gelişen süreçte her sürüm görev kabiliyetlerini artırdı.",
            "ANKA-S ile uydu haberleşmesi (SATCOM) kabiliyeti kazanıldı; bu sayede yer istasyonunun menzil sınırı çok daha ötelere taşındı. Keşif, gözetleme ve taarruz görevleri tek platformda toplandı.",
            "Geniş kanat açıklığı ve yüksek irtifa performansı, uzun süreli gözetleme görevlerinde avantaj sağlar. Türkiye'nin ilk millî MALE sınıfı İHA'sı olarak havacılık eğitiminde de sıkça örnek gösterilir.",
        ],
        "specs": [
            ("Sınıf", "MALE İHA (orta irtifa)"),
            ("Sürümler", "ANKA-A, ANKA-B, ANKA-S"),
            ("Haberleşme", "ANKA-S ile uydu bağlantısı"),
            ("Görev", "Keşif, gözetleme, taarruz"),
            ("Üretici", "TUSAŞ"),
        ],
        "images": ["img/anka-ucus.jpg", "img/anka-s.jpg"],
        "credit": "Foto: Wikimedia Commons · CC BY-SA 4.0",
    },
    {
        "slug": "aksungur",
        "name": "Aksungur",
        "maker": "tusas",
        "type": "Çok Rollü İHA",
        "desc": "Yüksek faydalı yük kapasitesi ve uzun havada kalış süresiyle öne çıkan çok rollü İHA.",
        "long": [
            "Aksungur, yüksek faydalı yük kapasitesi ve uzun havada kalış süresi hedeflenerek geliştirilen çok rollü bir insansız hava aracıdır. Çift motor yapısı, ağır görev yüklerinin taşınmasına imkân verir.",
            "Deniz gözetleme, keşif, taarruz ve haberleşme aktarma gibi farklı görev yükleriyle görev yapabilmesi, onu tek bir role bağlı kalmayan bir platform yapar.",
            "Aksungur, insansız sistemlerde “tek gövde, çok görev” yaklaşımının iyi bir örneğidir; maliyet ve lojistik açısından da avantaj sağlar.",
        ],
        "specs": [
            ("Sınıf", "Çok rollü İHA"),
            ("Motor", "Çift motor"),
            ("Faydalı yük", "Yüksek kapasiteli"),
            ("Görev", "Deniz gözetleme, keşif, taarruz"),
            ("Üretici", "TUSAŞ"),
        ],
        "images": ["img/aksungur.jpg"],
        "credit": "Foto: Wikimedia Commons · CC BY-SA 4.0",
    },
    {
        "slug": "anka-3",
        "name": "ANKA-III",
        "maker": "tusas",
        "type": "Jet Motorlu İnsansız Savaş Uçağı",
        "desc": "Uçan kanat gövde yapısı ve düşük radar görünürlüğüyle tasarlanan jet motorlu insansız savaş uçağı.",
        "long": [
            "ANKA-III, uçan kanat (flying wing) gövde yapısına sahip, jet motorlu bir insansız savaş uçağıdır. Kuyruk yüzeyleri bulunmayan bu tasarım, radar görünürlüğünü azaltmayı hedefler.",
            "Keşif, taarruz ve hava-hava görevlerinde kullanılması planlanıyor. Jet itkisi sayesinde pervaneli İHA'lara göre daha yüksek hız ve irtifada görev yapabilir.",
            "ANKA-III, Türkiye'nin insansız hava sistemlerinde uçan kanat ve düşük görünürlük teknolojilerine geçişini temsil eden platformlardan biridir.",
        ],
        "specs": [
            ("Sınıf", "İnsansız savaş uçağı"),
            ("Gövde", "Uçan kanat"),
            ("İtki", "Jet motoru"),
            ("Tasarım", "Düşük radar görünürlüğü"),
            ("Üretici", "TUSAŞ"),
        ],
        "images": ["img/anka3.jpg"],
        "credit": "Görsel: temsilî çizim (tanıtım amaçlı)",
        "note": "Temsili görsel",
    },
]

NAV = [
    ("index.html", "Ana Sayfa", "home"),
    ("iha.html", "Araçlar", "iha"),
    ("baykar.html", "Baykar", "baykar"),
    ("tusas.html", "TUSAŞ", "tusas"),
    ("sozluk.html", "Sözlük", "sozluk"),
    ("okulumuz.html", "Hakkımızda", "okul"),
]


def head(title, desc, active):
    nav = "".join(
        '<a href="%s"%s>%s</a>' % (href, ' class="is-active" aria-current="page"' if key == active else "", label)
        for href, label, key in NAV
    )
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" href="assets/logo.jpg" type="image/jpeg">
<link rel="stylesheet" href="assets/style.css?v=3">
<link rel="stylesheet" href="assets/pages.css?v=3">
</head>
<body>

<header class="site-header">
  <div class="wrap site-header__inner">
    <a class="brand" href="index.html" aria-label="Ana sayfa">
      <span class="brand__logos">
        <img class="brand__logo" src="assets/logo-okul.jpg" alt="Pazar Şehit Murat Naiboğlu Sivil Havacılık MTAL logosu">
        <img class="brand__logo brand__logo--hk" src="assets/logo.jpg" alt="HK logosu">
      </span>
      <span class="brand__text">
        <strong>Pazar Şehit Murat Naiboğlu</strong>
        <span>Sivil Havacılık Mesleki ve Teknik Anadolu Lisesi</span>
      </span>
    </a>

    <button class="search-btn" id="searchOpen" type="button" aria-label="Sitede ara (Ctrl + K)">
      <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="7"></circle><line x1="16.5" y1="16.5" x2="21" y2="21"></line></svg>
      <span>Ara</span>
      <kbd>Ctrl K</kbd>
    </button>

    <button class="nav-toggle" id="navToggle" aria-expanded="false" aria-controls="primaryNav" aria-label="Menüyü aç/kapat">
      <span></span><span></span><span></span>
    </button>

    <nav class="nav" id="primaryNav" aria-label="Ana menü">
      {nav}
    </nav>
  </div>
</header>

<div class="search" id="searchPanel" hidden>
  <div class="search__panel" role="dialog" aria-modal="true" aria-label="Sitede ara">
    <div class="search__bar">
      <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="7"></circle><line x1="16.5" y1="16.5" x2="21" y2="21"></line></svg>
      <input id="searchInput" type="search" autocomplete="off" spellcheck="false"
             placeholder="Araç, uydu ya da terim ara…" aria-label="Sitede ara" aria-describedby="searchHint">
      <button class="search__close" id="searchClose" type="button" aria-label="Aramayı kapat">Esc</button>
    </div>
    <p class="search__hint" id="searchHint">Yazmaya başlayın — örnek: “TB2”, “kübik uydu”, “taşıma kuvveti”.</p>
    <ul class="search__list" id="searchResults"></ul>
    <p class="search__empty" id="searchEmpty" hidden>Sonuç bulunamadı. Başka bir kelime deneyin.</p>
  </div>
</div>

<main>
"""


def foot():
    nav = "".join('<a href="%s">%s</a>' % (h, l) for h, l, _ in NAV)
    return f"""
</main>

<footer class="site-footer">
  <div class="wrap footer">
    <div class="footer__brand">
      <img src="assets/logo-okul.jpg" alt="Okul logosu" width="56" height="56">
      <img src="assets/logo.jpg" alt="HK logosu" width="56" height="56">
      <div>
        <strong>Pazar Şehit Murat Naiboğlu</strong>
        <span>Sivil Havacılık Mesleki ve Teknik Anadolu Lisesi</span>
      </div>
    </div>

    <nav class="footer__nav" aria-label="Alt menü">
      {nav}
    </nav>

    <details class="credits">
      <summary>Görsel kaynakları ve lisanslar</summary>
      <p>
        Fotoğraf ve görseller TÜBİTAK UZAY, TUSAŞ, TÜRKSAT A.Ş., ASELSAN, Delta V, AMSAT-UK,
        NanoSats.eu, BELSPO ve Wikimedia Commons arşivlerinden alınmıştır; eğitim amacıyla,
        kaynağı belirtilerek kullanılmaktadır. TÜRKSAT 1A, 1B, 1C ve 2A ile Bayraktar Kalkan
        (GEN) için doğrulanabilir gerçek fotoğraf bulunamadığından temsilî görsel kullanılmıştır.
      </p>
    </details>

    <p class="footer__note">Eğitim amaçlı öğrenci projesi · Ticari değildir.</p>
  </div>
</footer>

<script src="assets/app.js" defer></script>
</body>
</html>
"""


def card(p):
    note = '<span class="uav__note">%s</span>' % p["note"] if p.get("note") else ""
    chips = "".join("<li>%s</li>" % c for c in p["tags"]) if p.get("tags") else ""
    return f"""      <a class="uav" href="{p['slug']}.html" data-maker="{p['maker']}">
        <div class="uav__media">
          <img class="uav__img" src="{p['images'][0]}" alt="{p['name']}" loading="lazy">
          <span class="uav__tag">{MAKERS[p['maker']]['name']}</span>
          {note}
        </div>
        <div class="uav__body">
          <h3>{p['name']}</h3>
          <p class="uav__type">{p['type']}</p>
          <p class="uav__desc">{p['desc']}</p>
          {('<ul class="chips">' + chips + '</ul>') if chips else ''}
          <span class="uav__more">İncele →</span>
        </div>
      </a>
"""


TAGS = {
    "bayraktar-tb2": ["Orta irtifa", "Uzun havada kalış", "Keşif + taarruz"],
    "bayraktar-tb3": ["Kısa pist", "Gemi konuşlu", "Katlanır kanat"],
    "bayraktar-akinci": ["Yüksek faydalı yük", "Yapay zekâ", "Ağ merkezli"],
    "bayraktar-kizilelma": ["Jet motoru", "İnsansız savaş uçağı", "Yeni nesil"],
    "bayraktar-kalkan": ["Dikey iniş-kalkış", "Hızlı konuşlandırma", "Gözetleme"],
    "anka": ["Orta irtifa", "Uydu haberleşmesi", "Keşif + taarruz"],
    "aksungur": ["Çok rollü", "Yüksek faydalı yük", "Çift motor"],
    "anka-3": ["Uçan kanat", "Düşük radar izi", "Jet motoru"],
}
for _p in P:
    _p["tags"] = TAGS[_p["slug"]]


def maker_platforms(key):
    return [p for p in P if p["maker"] == key]


def detail_page(p, idx):
    prev_p = P[idx - 1] if idx > 0 else None
    next_p = P[idx + 1] if idx < len(P) - 1 else None

    specs = "".join(
        '<div class="spec"><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in p["specs"]
    )
    long_html = "".join("<p>%s</p>" % t for t in p["long"])
    note = '<span class="uav__note">%s</span>' % p["note"] if p.get("note") else ""

    gallery = ""
    if len(p["images"]) > 1:
        gallery = (
            '<div class="detail__gallery">'
            + "".join(
                '<figure><img src="%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>'
                % (src, p["name"], p["credit"])
                for src in p["images"][1:]
            )
            + "</div>"
        )

    pager = '<nav class="pager" aria-label="Diğer İHA\'lar"><div class="pager__inner">'
    if prev_p:
        pager += '<a class="pager__item" href="%s.html"><span>← Önceki</span><strong>%s</strong></a>' % (prev_p["slug"], prev_p["name"])
    else:
        pager += '<a class="pager__item" href="iha.html"><span>←</span><strong>Tüm İHA\'lar</strong></a>'
    if next_p:
        pager += '<a class="pager__item pager__item--next" href="%s.html"><span>Sonraki →</span><strong>%s</strong></a>' % (next_p["slug"], next_p["name"])
    else:
        pager += '<a class="pager__item pager__item--next" href="iha.html"><span>→</span><strong>Tüm İHA\'lar</strong></a>'
    pager += "</div></nav>"

    return head(
        "%s | %s" % (p["name"], SCHOOL),
        p["desc"],
        p["maker"],
    ) + f"""
<section class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Sayfa yolu">
      <a href="index.html">Ana Sayfa</a><span>/</span>
      <a href="iha.html">İHA'lar</a><span>/</span>
      <a href="{MAKERS[p['maker']]['slug']}">{MAKERS[p['maker']]['name']}</a><span>/</span>
      <em>{p['name']}</em>
    </nav>
    <span class="pill pill--maker">{MAKERS[p['maker']]['name']}</span>
    <h1 class="page-title">{p['name']}</h1>
    <p class="page-sub">{p['type']}</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap detail">
    <div class="detail__media">
      <img src="{p['images'][0]}" alt="{p['name']}">
      <div class="detail__badges">
        {note}
      </div>
      <p class="detail__credit">{p['credit']}</p>
    </div>

    <aside class="detail__aside">
      <h2 class="detail__h">Teknik künye</h2>
      <dl class="specs">{specs}</dl>
      <a class="btn btn--primary" href="iha.html">Tüm İHA'ları Gör</a>
    </aside>
  </div>

  <div class="wrap detail__text">
    <h2 class="detail__h">Görev ve özellikler</h2>
    {long_html}
  </div>

  {gallery}
  <div class="wrap">{pager}</div>
</section>
""" + foot()


def insansiz_page():
    cards = "".join(card(p) for p in P)
    return head(
        "İnsansız Hava Araçları | " + SCHOOL,
        "Türkiye'nin insansız hava araçları: Baykar ve TUSAŞ platformlarının tam listesi.",
        "iha",
    ) + f"""
<section class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Sayfa yolu">
      <a href="index.html">Ana Sayfa</a><span>/</span>
      <a href="iha.html">Havacılık ve Uzay</a><span>/</span><em>İnsansız Hava Araçları</em>
    </nav>
    <h1 class="page-title">İnsansız Hava Araçları</h1>
    <p class="page-sub">Platforma tıklayarak kendi sayfasında inceleyin.</p>
    <div class="filters" role="group" aria-label="Üreticiye göre filtrele">
      <button class="filter is-active" data-filter="all" aria-pressed="true">Tümü</button>
      <button class="filter" data-filter="baykar" aria-pressed="false">Baykar</button>
      <button class="filter" data-filter="tusas" aria-pressed="false">TUSAŞ</button>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="grid" id="uavGrid">
{cards}    </div>
  </div>
</section>
""" + foot()


def maker_page(key, intro):
    m = MAKERS[key]
    cards = "".join(card(p) for p in maker_platforms(key))
    return head(
        "%s | %s" % (m["name"], SCHOOL),
        "%s tarafından geliştirilen insansız hava araçları." % m["name"],
        key,
    ) + f"""
<section class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Sayfa yolu">
      <a href="index.html">Ana Sayfa</a><span>/</span>
      <a href="iha.html">Araçlar</a><span>/</span><em>{m['name']}</em>
    </nav>
    <h1 class="page-title">{m['name']}</h1>
    <p class="page-sub">{len(maker_platforms(key))} platform</p>
    <p class="page-lead">{intro}</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="grid">
{cards}    </div>
  </div>
</section>
""" + foot()


def okul_page():
    photos = "".join(
        '<img src="%s" alt="" loading="lazy">' % s
        for s in ["img/okul-6.jpg", "img/okul-1.jpg", "img/okul-3.jpg",
                  "img/okul-2.jpg", "img/okul-8.jpg", "img/okul-5.jpg"]
    )
    strip = "".join(
        '<figure class="shot"><img src="%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>'
        % (src, cap, cap)
        for src, cap in [
            ("img/okul-1.jpg", "Doğa ve kültür gezisi"),
            ("img/okul-2.jpg", "18 Mart programı"),
            ("img/okul-3.jpg", "Verimli ders çalışma semineri"),
            ("img/okul-6.jpg", "Takım çalışması etkinliği"),
            ("img/okul-8.jpg", "Sağlık ve güvenlik semineri"),
            ("img/okul-5.jpg", "Öğretmenler kurulu"),
        ]
    )
    return head(
        "Hakkımızda | " + SCHOOL,
        "Pazar Şehit Murat Naiboğlu Sivil Havacılık MTAL hakkında: eğitim alanları, atölyeler, etkinlikler.",
        "okul",
    ) + f"""
<section class="about-hero">
  <div class="about-hero__photos" aria-hidden="true">
    {photos}
  </div>
  <div class="wrap about-hero__inner">
    <nav class="crumbs" aria-label="Sayfa yolu">
      <a href="index.html">Ana Sayfa</a><span>/</span><em>Hakkımızda</em>
    </nav>
    <p class="eyebrow">Hakkımızda</p>
    <h1 class="page-title">Havacılığa ilk adım</h1>
    <p class="page-lead">
      Pazar Şehit Murat Naiboğlu Sivil Havacılık Mesleki ve Teknik Anadolu Lisesi;
      sivil havacılık alanında mesleki ve teknik eğitim veren bir Anadolu lisesidir.
    </p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap about">
    <div class="about__media">
      <img src="assets/logo-okul.jpg" alt="Okul logosu" class="about__logo">
      <img src="assets/logo.jpg" alt="HK logosu" class="about__logo">
    </div>
    <div class="about__text">
      <h2 class="section__title">Okulumuzu tanıyın</h2>
      <p>
        Okulumuz, öğrencilerini hava aracı bakımı, uçuş teorisi ve havacılık teknolojileri
        alanlarında geleceğe hazırlar. Eğitim; sınıf derslerinin yanında atölye ve uygulama
        çalışmalarıyla desteklenir.
      </p>
      <p>
        Okulumuz, Sivil Havacılık Genel Müdürlüğü'nün <strong>SHY-66 modül kredilendirmesi</strong>
        yapılan okullar listesinde yer alır; bu, verilen havacılık eğitiminin ulusal ölçütlerle
        uyumlu olduğunu gösterir.
      </p>
      <ul class="about__list">
        <li>Uçak Bakım Alanı · Uçak Gövde-Motor</li>
        <li>Havacılık teknolojileri ve bakım dersleri</li>
        <li>Millî teknoloji ve İHA farkındalığı</li>
      </ul>
      <p class="about__cta">
        <a class="btn btn--primary" href="iha.html">Havacılık ve Uzayı Keşfet</a>
      </p>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Eğitim Alanları</p>
        <h2 class="section__title">Ne öğreniyoruz?</h2>
      </div>
    </div>
    <div class="info-cards">
      <article class="info-card">
        <span class="info-card__num">01</span>
        <h3>Uçak Bakım Alanı</h3>
        <p>Uçak gövde-motor sistemleri, bakım esasları ve teknik dokümantasyon üzerine uygulamalı eğitim.</p>
      </article>
      <article class="info-card">
        <span class="info-card__num">02</span>
        <h3>Havacılık Teknolojileri</h3>
        <p>Uçuş teorisi, hava aracı sistemleri ve havacılıkta kullanılan temel teknolojiler.</p>
      </article>
      <article class="info-card">
        <span class="info-card__num">03</span>
        <h3>Atölye ve Uygulama</h3>
        <p>Derslerde öğrenilen bilgilerin atölye çalışmaları ve projelerle pekiştirilmesi.</p>
      </article>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Etkinlikler ve Projeler</p>
        <h2 class="section__title">Okulumuzdan kareler</h2>
      </div>
    </div>
    <div class="shots">
      {strip}
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Misyon &amp; Vizyon</p>
        <h2 class="section__title">Neden bu okul?</h2>
      </div>
    </div>
    <div class="info-cards info-cards--two">
      <article class="info-card">
        <h3>Misyonumuz</h3>
        <p>Havacılık sektörünün ihtiyaç duyduğu, teknik bilgiyle donanmış, disiplinli ve millî teknolojiye ilgi duyan bireyler yetiştirmek.</p>
      </article>
      <article class="info-card">
        <h3>Vizyonumuz</h3>
        <p>Bölgesinde sivil havacılık eğitiminde öne çıkan; atölyesi, öğretmeni ve projeleriyle örnek gösterilen bir okul olmak.</p>
      </article>
    </div>
    <p class="about-note">Resmî bilgi ve duyurular için okul sitemiz: <a href="https://pshmtal.meb.k12.tr/" target="_blank" rel="noopener">pshmtal.meb.k12.tr</a></p>
  </div>
</section>
""" + foot()


def cat_card(c):
    return f"""      <a class="catcard catcard--{c['mod']}" href="{c['href']}">
        <div class="catcard__media">
          <img src="{c['img']}" alt="{c['title']}" loading="lazy">
        </div>
        <div class="catcard__body">
          <h3>{c['title']}</h3>
          <span class="catcard__more">Daha fazla bilgi için tıkla →</span>
        </div>
      </a>
"""


def home_page():
    featured = [P[0], P[2], P[7]]
    cards = "".join(card(p) for p in featured)
    features = "".join(cat_card(c) for c in CATS)
    term_map = {t[0]: t for t in GD.TERMS}
    picks = ["Taşıma kuvveti (lift)", "Telemetri", "Kübik uydu (CubeSat)",
             "SAR (yapay açıklıklı radar)"]
    term_cards = "".join(
        '<a class="termmini" href="sozluk.html">\n'
        '        <span class="termmini__cat">%s</span>\n'
        '        <strong>%s</strong>\n'
        '        <span class="termmini__def">%s</span>\n'
        '      </a>\n' % (term_map[t][1], t, term_map[t][2])
        for t in picks
    )
    return head(
        SCHOOL + " | Türkiye'nin Hava ve Uzay Araçları",
        "Türkiye'nin insansız hava araçları, insanlı uçakları ve uzay araçları: fotoğraflar ve açıklamalarla.",
        "home",
    ) + f"""
<section class="hero">
  <div class="hero__bg" aria-hidden="true">
    <div class="hero__collage">
      <img src="img/okul-1.jpg" alt="">
      <img src="img/okul-3.jpg" alt="">
      <img src="img/okul-5.jpg" alt="">
      <img src="img/okul-2.jpg" alt="">
      <img src="img/okul-4.jpg" alt="">
      <img src="img/okul-6.jpg" alt="">
    </div>
    <img class="hero__mark" src="assets/logo.jpg" alt="">
  </div>
  <div class="wrap hero__inner">
    <p class="hero__kicker"><span class="dot"></span> Sivil Havacılık · Hava ve Uzay Araçları</p>
    <h1 class="hero__title">Türkiye'nin Hava ve<br><em>Uzay Araçları</em></h1>
    <p class="hero__school">{SCHOOL}</p>
    <p class="hero__lead">
      İnsansız hava araçlarından insanlı uçaklara, gözlem ve haberleşme uydularına: millî
      mühendislikle geliştirilen {len(P) + len(MANNED) + len(SD.SPACE_ITEMS)} aracı fotoğrafları ve
      açıklamalarıyla keşfedin.
    </p>
    <div class="hero__actions">
      <a class="btn btn--primary" href="#araclar">Araçları Keşfet</a>
      <a class="btn btn--ghost" href="okulumuz.html">Okulumuz</a>
    </div>
    <ul class="hero__meta">
      <li><strong>{len(P) + len(MANNED) + len(SD.SPACE_ITEMS)}</strong> platform</li>
      <li><strong>3</strong> kategori</li>
      <li><strong>100%</strong> millî mühendislik</li>
    </ul>
  </div>
  <div class="hero__fade"></div>
</section>

<section class="section" id="araclar">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Türkiye'nin Araçları</p>
        <h2 class="section__title">İnsansız, insanlı ve uzay</h2>
      </div>
      <a class="link-more" href="iha.html">Tüm kategoriler →</a>
    </div>
    <div class="catcards">
{features}    </div>
  </div>
</section>

<section class="section">
  <div class="wrap intro">
    <div>
      <p class="eyebrow">Havacılık ve Uzay Teknolojileri</p>
      <h2 class="section__title">Küçük bir atölyeden dünya pazarına</h2>
    </div>
    <div class="intro__text">
      <p>
        Türkiye, son yirmi yılda hava ve uzay alanında kendi tasarım, üretim ve yazılım ekosistemini
        kurdu. İnsansız hava araçları, insanlı uçak ve helikopterler, haberleşme ve görüntüleme
        uyduları; mekanik, elektronik, yazılım ve haberleşme mühendisliğinin ortak ürünüdür.
      </p>
      <p>
        Bu sayfa, havacılık eğitimi alan öğrenciler için hazırlandı: üç ana başlık altında her aracın
        görevini, sınıfını ve öne çıkan özelliklerini fotoğraflarıyla birlikte bir araya getirir.
      </p>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Öne çıkanlar</p>
        <h2 class="section__title">Galeriden üç araç</h2>
      </div>
      <a class="link-more" href="iha.html">Tüm araçlar →</a>
    </div>
    <div class="grid">
{cards}    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Havacılık Sözlüğü</p>
        <h2 class="section__title">Terimleri öğrenin</h2>
      </div>
      <a class="link-more" href="sozluk.html">Tüm terimler →</a>
    </div>
    <div class="termgrid">
{term_cards}    </div>
    <p class="search-tip">
      İpucu: klavyeden <kbd>Ctrl</kbd> + <kbd>K</kbd> (Mac'te <kbd>⌘</kbd> + <kbd>K</kbd>) ile
      tüm araç, uydu ve terimlerde arama yapabilirsiniz.
    </p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Üretici Kurumlar</p>
        <h2 class="section__title">İki isim, tek hedef</h2>
      </div>
    </div>
    <div class="makers">
      <a class="maker" href="baykar.html">
        <span class="maker__badge">B</span>
        <h3>Baykar</h3>
        <p>Bayraktar TB2, TB3, Akıncı, Kızılelma ve Kalkan gibi platformları geliştiren Türk savunma firması.</p>
        <span class="maker__link">Platformları gör →</span>
      </a>
      <a class="maker" href="tusas.html">
        <span class="maker__badge">T</span>
        <h3>TUSAŞ</h3>
        <p>ANKA ailesi, Aksungur ve ANKA-III platformlarıyla insansız hava sistemleri alanında üretim yapan kurum.</p>
        <span class="maker__link">Platformları gör →</span>
      </a>
    </div>
  </div>
</section>
""" + foot()


BAYKAR_INTRO = (
    "Baykar, Türkiye'nin insansız hava aracı ekosisteminin en tanınan üreticilerinden biri. "
    "Taktik SİHA'lardan jet motorlu insansız savaş uçaklarına uzanan geniş bir ürün ailesi geliştiriyor."
)
TUSAS_INTRO = (
    "TUSAŞ (Türk Havacılık ve Uzay Sanayii), ANKA ailesinden ANKA-III'e uzanan insansız hava "
    "sistemleriyle Türkiye'nin havacılık sanayisinin temel kurumlarından biri."
)


MANNED = [
    {
        "name": "HÜRJET",
        "type": "Jet Eğitim ve Hafif Taarruz Uçağı",
        "desc": (
            "TUSAŞ'ın geliştirdiği tek motorlu jet eğitim uçağı. F-16 gibi jet uçaklara geçecek "
            "pilotların ileri eğitiminde kullanılmak üzere tasarlandı; hafif taarruz görevlerini de "
            "yapabiliyor. İlk uçuşunu 2023'te yaptı ve Türkiye'nin ilk millî jet eğitim uçağı oldu."
        ),
        "img": "img/insanli-hurjet.jpg",
        "maker": "TUSAŞ",
        "credit": "Foto: Wikimedia Commons",
    },
    {
        "name": "HÜRKUŞ",
        "type": "Turboprop Eğitim Uçağı",
        "desc": (
            "İki kişilik, tek turboprop motorlu temel eğitim uçağı. Düşük işletme maliyetiyle temel ve "
            "ileri uçuş eğitimi veriyor; HÜRKUŞ-C sürümü hafif taarruz için silahlandırılabiliyor. "
            "İlk uçuşunu 2013'te yaptı ve yurt dışına da satılan millî eğitim uçaklarından biri."
        ),
        "img": "img/insanli-hurkus.jpg",
        "maker": "TUSAŞ",
        "credit": "Foto: Wikimedia Commons",
    },
    {
        "name": "KAAN",
        "type": "5. Nesil Millî Muharip Uçak",
        "desc": (
            "TUSAŞ'ın geliştirdiği çift motorlu, 5. nesil millî muharip uçak. Düşük radar görünürlüğü, "
            "yerli AESA radarı ve sensör füzyonuyla hava-hava ve hava-yer görevlerini hedefliyor. "
            "İlk uçuşunu 21 Şubat 2024'te yaptı; Türkiye'nin en büyük havacılık projelerinden biri."
        ),
        "img": "img/insanli-kaan.jpg",
        "maker": "TUSAŞ",
        "credit": "Foto: Wikimedia Commons · maket",
        "note": "Maket",
    },
    {
        "name": "GÖKBEY",
        "type": "Genel Maksat Helikopteri",
        "desc": (
            "TUSAŞ'ın 6 ton sınıfındaki genel maksat helikopteri. Yerli TS1400 motoruyla uçan ilk millî "
            "helikopter olma özelliği taşıyor; arama-kurtarma, nakliye ve eğitim görevlerinde kullanılmak "
            "üzere geliştirildi. İlk uçuşunu 2018'de yaptı."
        ),
        "img": "img/insanli-gokbey.jpg",
        "maker": "TUSAŞ",
        "credit": "Foto: Wikimedia Commons",
    },
]

SPACE = [
    {
        "name": "TÜRKSAT 6A",
        "type": "Haberleşme Uydusu",
        "desc": (
            "Türkiye'nin ilk yerli ve millî haberleşme uydusu. TUSAŞ, TÜBİTAK UZAY ve ASELSAN "
            "işbirliğiyle üretildi ve Temmuz 2024'te yörüngeye fırlatıldı. Televizyon yayıncılığı ve "
            "veri haberleşmesi yapıyor; Avrupa, Orta Doğu, Asya ve Afrika'yı kapsayan geniş bir hizmet "
            "alanına sahip."
        ),
        "img": "img/uzay-turksat6a.jpg",
        "maker": "TÜBİTAK UZAY",
        "credit": "Foto: Wikimedia Commons · maket",
        "note": "Maket",
    },
    {
        "name": "İMECE",
        "type": "Yüksek Çözünürlüklü Yer Gözlem Uydusu",
        "desc": (
            "TÜBİTAK UZAY tarafından geliştirilen yüksek çözünürlüklü yer gözlem uydusu; Nisan 2023'te "
            "fırlatıldı. Yaklaşık 1 metre çözünürlükle görüntü alabiliyor ve Türkiye'nin ilk yerli ve millî "
            "görüntüleme uydusu kabul ediliyor. Afet yönetimi, tarım, haritacılık ve çevre izleme gibi "
            "alanlara veri sağlıyor."
        ),
        "img": "img/uzay-imece-temsili.jpg",
        "maker": "TÜBİTAK UZAY",
        "credit": "Görsel: temsilî çizim",
        "note": "Temsili görsel",
    },
    {
        "name": "GÖKTÜRK-2",
        "type": "Yer Gözlem Uydusu",
        "desc": (
            "TÜBİTAK UZAY ve TUSAŞ işbirliğiyle üretilen yüksek çözünürlüklü yer gözlem uydusu; 2012'de "
            "fırlatıldı. Yaklaşık 2,5 metre çözünürlükte görüntü alarak keşif, haritacılık ve afet izleme "
            "görevlerinde kullanıldı. Türkiye'nin kendi imkânlarıyla geliştirdiği ilk yüksek çözünürlüklü "
            "uydulardan biri."
        ),
        "img": "img/uzay-gokturk.jpg",
        "maker": "TÜBİTAK UZAY",
        "credit": "Foto: Wikimedia Commons · maket",
        "note": "Maket",
    },
]

CATS = [
    {
        "href": "insansiz.html",
        "kicker": "01 · Hava",
        "num": "01",
        "title": "Türkiye'nin İnsansız Hava Araçları",
        "desc": "Baykar ve TUSAŞ'ın SİHA, TİHA ve insansız savaş uçakları.",
        "long": (
            "Türkiye'nin insansız hava aracı ailesi, gözetleme yapan küçük dronlardan jet motorlu insansız "
            "savaş uçaklarına kadar geniş bir yelpazeye yayılıyor. Baykar'ın Bayraktar TB2, Akıncı ve "
            "Kızılelma'sı ile TUSAŞ'ın ANKA ve Aksungur'u; keşif, gözetleme, haberleşme ve taarruz "
            "görevlerini insan riski olmadan yerine getiriyor. Bu araçlar tek başına bir uçak değil; yer "
            "istasyonu, uçuş kontrol yazılımı ve mühimmatlarıyla birlikte bir sistem olarak geliştiriliyor. "
            "Havacılık eğitiminde İHA'lar; aerodinamik, haberleşme, sensör ve yazılım bilgisinin bir arada "
            "kullanıldığı en somut örnektir."
        ),
        "examples": ["Bayraktar TB2", "Akıncı", "Kızılelma", "ANKA-III"],
        "img": "img/akinci.jpg",
        "count": len(P),
        "mod": "cyan",
    },
    {
        "href": "insanli.html",
        "kicker": "02 · Hava",
        "num": "02",
        "title": "Türkiye'nin İnsanlı Hava Araçları",
        "desc": "HÜRJET, HÜRKUŞ, KAAN ve GÖKBEY gibi millî uçak ve helikopterler.",
        "long": (
            "Türkiye, uzun yıllar yabancı uçaklarla yürüttüğü eğitim ve görevleri artık kendi tasarladığı "
            "araçlarla yapmaya hazırlanıyor. TUSAŞ'ın HÜRKUŞ'u temel uçuş eğitiminde, HÜRJET'i jet "
            "eğitiminde ve hafif taarruzda, KAAN'ı ise 5. nesil muharip uçak sınıfında bu geçişin "
            "taşıyıcıları. GÖKBEY helikopteri de aynı ailenin dikey uçuş ayağını oluşturuyor. Bu "
            "projelerde gövde, motor, aviyonik ve yazılım alanlarında çalışacak teknik personele ihtiyaç "
            "duyuluyor; okulumuzun uçak bakım eğitimi tam bu noktaya denk geliyor."
        ),
        "examples": ["HÜRJET", "HÜRKUŞ", "KAAN", "GÖKBEY"],
        "img": "img/insanli-hurjet.jpg",
        "count": len(MANNED),
        "mod": "gold",
    },
    {
        "href": "uzay.html",
        "kicker": "03 · Uzay",
        "num": "03",
        "title": "Türkiye'nin Uzay Araçları",
        "desc": "Gözlem ve haberleşme uyduları, küp uydular ve yolda olan uzay projeleri.",
        "long": (
            "Türkiye'nin uzay programı haberleşme ve yer gözlem uydularıyla başladı ve bugün kendi "
            "uydusunu tasarlayıp üretebilen bir noktaya geldi. TÜRKSAT 6A haberleşme, İMECE ve "
            "GÖKTÜRK-2 ise görüntüleme görevlerinde kullanılıyor; afet yönetimi, tarım, haritacılık ve "
            "güvenlik gibi alanlara veri sağlıyor. Bir uydu; yörünge mekaniği, optik, güç sistemleri ve "
            "yer istasyonu haberleşmesinin birlikte çalıştığı karmaşık bir sistemdir. Millî Uzay Programı "
            "ile bu alanda çalışacak mühendis ve teknisyen ihtiyacı da artıyor."
        ),
        "examples": ["TÜRKSAT 6A", "İMECE", "GÖKTÜRK-2", "RASAT"],
        "img": "img/uzay-turksat6a.jpg",
        "count": len(SD.SPACE_ITEMS),
        "mod": "violet",
    },
]


def gal_card(item):
    note = '<span class="uav__note">%s</span>' % item["note"] if item.get("note") else ""
    return f"""      <article class="uav">
        <div class="uav__media">
          <img class="uav__img" src="{item['img']}" alt="{item['name']}" loading="lazy">
          <span class="uav__tag">{item['maker']}</span>
          {note}
        </div>
        <div class="uav__body">
          <h3>{item['name']}</h3>
          <p class="uav__type">{item['type']}</p>
          <p class="uav__desc">{item['desc']}</p>
          <p class="uav__credit">{item['credit']}</p>
        </div>
      </article>
"""


def hub_page():
    cards = "".join(
        f"""      <a class="cat cat--{c['mod']}" href="{c['href']}">
        <div class="cat__media">
          <img src="{c['img']}" alt="{c['title']}" loading="lazy">
          <span class="cat__num">{c['count']:02d}</span>
        </div>
        <div class="cat__body">
          <span class="cat__kicker">{c['kicker']}</span>
          <h2>{c['title']}</h2>
          <span class="cat__count">{c['count']} platform</span>
          <p>{c['desc']}</p>
          <span class="cat__more">Keşfet →</span>
        </div>
      </a>
"""
        for c in CATS
    )
    return head(
        "Havacılık ve Uzay | " + SCHOOL,
        "Türkiye'nin insansız ve insanlı hava araçları ile uzay araçları; üç kategoride keşfedin.",
        "iha",
    ) + f"""
<section class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Sayfa yolu">
      <a href="index.html">Ana Sayfa</a><span>/</span><em>Havacılık ve Uzay</em>
    </nav>
    <h1 class="page-title">Türkiye'nin Araçları</h1>
    <p class="page-sub">İnsansız · İnsanlı · Uzay</p>
    <p class="page-lead">Bir kategori seçin; millî mühendislikle geliştirilen araçları fotoğraflarıyla inceleyin.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="cats">
{cards}    </div>
  </div>
</section>
""" + foot()


def gallery_page(items, title, sub, lead, desc):
    cards = "".join(gal_card(m) for m in items)
    return head(
        "%s | %s" % (title, SCHOOL),
        desc,
        "iha",
    ) + f"""
<section class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Sayfa yolu">
      <a href="index.html">Ana Sayfa</a><span>/</span>
      <a href="iha.html">Havacılık ve Uzay</a><span>/</span><em>{title}</em>
    </nav>
    <h1 class="page-title">{title}</h1>
    <p class="page-sub">{sub}</p>
    <p class="page-lead">{lead}</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="grid">
{cards}    </div>
  </div>
</section>
""" + foot()


SPACE_GROUP_MAP = {g["key"]: g for g in SD.SPACE_GROUPS}


def space_items(group):
    return [i for i in SD.SPACE_ITEMS if i["group"] == group]


def space_card(item):
    grp = SPACE_GROUP_MAP[item["group"]]
    note = '<span class="uav__note">%s</span>' % item["note"] if item.get("note") else ""
    return f"""      <a class="uav" href="{item['slug']}.html">
        <div class="uav__media">
          <img class="uav__img" src="{item['img']}" alt="{item['name']}" loading="lazy">
          <span class="uav__tag">{grp['title']}</span>
          <span class="uav__year">{item['year']}</span>
          {note}
        </div>
        <div class="uav__body">
          <h3>{item['name']}</h3>
          <p class="uav__type">{item['type']}</p>
          <p class="uav__desc">{item['desc']}</p>
          <span class="uav__more">Detaylı incele →</span>
        </div>
      </a>
"""


def space_gallery():
    first = SD.SPACE_GALLERY[0]
    thumbs = "".join(
        '<button class="gal__thumb%s" type="button" data-src="%s" data-title="%s" data-cap="%s">'
        '<img src="%s" alt="%s" loading="lazy"><span>%s</span></button>'
        % (" is-active" if i == 0 else "", src, title, cap, src, title, title)
        for i, (src, title, cap) in enumerate(SD.SPACE_GALLERY)
    )
    return f"""      <figure class="gal">
        <div class="gal__stage" role="button" tabindex="0" aria-label="Fotoğrafı büyüt">
          <img class="gal__img" src="{first[0]}" alt="{first[1]}">
          <span class="gal__zoom">Büyüt ⤢</span>
        </div>
        <figcaption class="gal__cap"><strong>{first[1]}</strong><span>{first[2]}</span></figcaption>
        <div class="gal__strip">{thumbs}</div>
      </figure>"""


def space_cat_cards():
    return "".join(
        f"""      <a class="catcard" href="uzay-{g['key']}.html">
        <div class="catcard__media">
          <img src="{g['img']}" alt="{g['title']}" loading="lazy">
        </div>
        <div class="catcard__body">
          <h3>{g['title']}</h3>
          <span class="catcard__more">Daha fazla bilgi için tıkla →</span>
        </div>
      </a>
"""
        for g in SD.SPACE_GROUPS
        if g["key"] != "yolda"
    )


def space_group_page(g):
    items = space_items(g["key"])
    cards = "".join(space_card(i) for i in items)
    return head(
        "%s | %s" % (g["title"], SCHOOL),
        "%s: %s" % (g["title"], g["lead"]),
        "iha",
    ) + f"""
<section class="page-head">
  <div class="wrap">
    <a class="back" href="uzay.html">← Geri</a>
    <h1 class="page-title">{g['title']}</h1>
    <p class="page-sub">{g['sub']} · {len(items)} araç</p>
    <p class="page-lead">{g['lead']}</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="grid">
{cards}    </div>
    <p class="space-note">
      <a href="uzay.html">← Uzay araçları sayfasına dön</a>
    </p>
  </div>
</section>
""" + foot()


def space_page():
    jump = space_cat_cards()
    gallery = space_gallery()

    return head(
        "Türkiye'nin Uzay Araçları | " + SCHOOL,
        "Türkiye'nin gözlem, haberleşme ve küçük uyduları ile yolda olan uzay projeleri; her uydu için detaylı sayfa.",
        "iha",
    ) + f"""
<section class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Sayfa yolu">
      <a href="index.html">Ana Sayfa</a><span>/</span>
      <a href="iha.html">Havacılık ve Uzay</a><span>/</span><em>Uzay Araçları</em>
    </nav>
    <h1 class="page-title">Türkiye'nin Uzay Araçları</h1>
    <p class="page-sub">Gözlem · Haberleşme · Küçük uydular · Yolda olanlar</p>
    <p class="page-lead">
      {len(SD.SPACE_ITEMS)} uydu ve uzay projesi dört başlık altında toplandı. Her araca
      tıklayarak kendi detay sayfasında künyesini, görevini ve fotoğraflarını inceleyebilirsiniz.
    </p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="catcards">
{jump}    </div>
    <p class="space-note">
      Ayrıca <a href="uzay-yolda.html">Yolda Olan Projeler</a> sayfasına da göz atabilirsiniz.
    </p>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Not</p>
        <h2 class="section__title">Uzay teleskobu var mı?</h2>
      </div>
    </div>
    <p class="page-lead">
      Türkiye'nin henüz yörüngede görev yapan bir uzay teleskobu uydusu bulunmuyor. Ülkenin en
      büyük teleskobu, Erzurum'da kurulan ve yer tabanlı çalışan Doğu Anadolu Gözlemevi'ndeki
      (DAG) 4 metrelik teleskoptur. Bu yüzden bu sayfada “teleskop uydusu” başlığı açılmadı;
      böyle bir uydu, program kapsamında geliştirilirse ayrı başlık olarak eklenecek.
    </p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Galeri</p>
        <h2 class="section__title">Uzay programından kareler</h2>
      </div>
    </div>
    {gallery}
  </div>
</section>
""" + foot()


def space_detail_page(item):
    grp = SPACE_GROUP_MAP[item["group"]]
    siblings = space_items(item["group"])
    idx = siblings.index(item)
    prev_p = siblings[idx - 1] if idx > 0 else None
    next_p = siblings[idx + 1] if idx < len(siblings) - 1 else None

    specs = "".join(
        '<div class="spec"><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in item["specs"]
    )
    long_html = "".join("<p>%s</p>" % t for t in item["long"])
    note = '<span class="uav__note">%s</span>' % item["note"] if item.get("note") else ""

    gallery = ""
    if len(item["images"]) > 1:
        gallery = (
            '<div class="wrap detail__gallery">'
            + "".join(
                '<figure><img src="%s" alt="%s" loading="lazy"><figcaption>%s · %s</figcaption></figure>'
                % (src, item["name"], item["name"], item["credit"])
                for src in item["images"][1:]
            )
            + "</div>"
        )

    pager = '<nav class="pager" aria-label="Diğer uzay araçları"><div class="pager__inner">'
    if prev_p:
        pager += '<a class="pager__item" href="%s.html"><span>← Önceki</span><strong>%s</strong></a>' % (prev_p["slug"], prev_p["name"])
    else:
        pager += '<a class="pager__item" href="uzay-%s.html"><span>←</span><strong>%s</strong></a>' % (grp["key"], grp["title"])
    if next_p:
        pager += '<a class="pager__item pager__item--next" href="%s.html"><span>Sonraki →</span><strong>%s</strong></a>' % (next_p["slug"], next_p["name"])
    else:
        pager += '<a class="pager__item pager__item--next" href="uzay-%s.html"><span>→</span><strong>%s</strong></a>' % (grp["key"], grp["title"])
    pager += "</div></nav>"

    related = "".join(
        '<a class="space-rel" href="%s.html"><span>%s</span><strong>%s</strong></a>'
        % (x["slug"], x["year"], x["name"])
        for x in siblings if x["slug"] != item["slug"]
    )

    return head(
        "%s | %s" % (item["name"], SCHOOL),
        item["desc"],
        "iha",
    ) + f"""
<section class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Sayfa yolu">
      <a href="index.html">Ana Sayfa</a><span>/</span>
      <a href="iha.html">Araçlar</a><span>/</span>
      <a href="uzay.html">Uzay Araçları</a><span>/</span>
      <a href="uzay-{grp['key']}.html">{grp['title']}</a><span>/</span>
      <em>{item['name']}</em>
    </nav>
    <span class="pill pill--maker">{grp['title']}</span>
    <h1 class="page-title">{item['name']}</h1>
    <p class="page-sub">{item['type']} · {item['year']}</p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap detail">
    <div class="detail__media">
      <img src="{item['images'][0]}" alt="{item['name']}">
      <div class="detail__badges">
        {note}
      </div>
      <p class="detail__credit">{item['credit']}</p>
    </div>

    <aside class="detail__aside">
      <h2 class="detail__h">Teknik künye</h2>
      <dl class="specs">{specs}</dl>
      <a class="btn btn--primary" href="uzay-{grp['key']}.html">Tüm {grp['title']}</a>
    </aside>
  </div>

  <div class="wrap detail__text">
    <h2 class="detail__h">Tarihçe ve görev</h2>
    {long_html}
  </div>

  {gallery}

  <div class="wrap space-rel-wrap">
    <h2 class="detail__h">{grp['title']} içindeki diğer araçlar</h2>
    <div class="space-rel-list">{related}</div>
  </div>

  <div class="wrap">{pager}</div>
</section>
""" + foot()


def sozluk_page():
    letters = sorted({t[0][0].upper() for t in GD.TERMS})
    letter_btns = (
        '<button class="letter is-active" type="button" data-letter="all" aria-pressed="true">Tümü</button>'
        + "".join(
            '<button class="letter" type="button" data-letter="%s" aria-pressed="false">%s</button>'
            % (l, l) for l in letters
        )
    )
    cards = "".join(
        '    <article class="term" id="terim-%d" data-letter="%s">\n'
        '      <p class="term__cat">%s</p>\n'
        '      <h3>%s</h3>\n'
        '      <p class="term__def">%s</p>\n'
        '    </article>\n' % (i, term[0].upper(), cat, term, definition)
        for i, (term, cat, definition) in enumerate(GD.TERMS)
    )
    return head(
        "Havacılık Sözlüğü | " + SCHOOL,
        "Havacılık, insansız hava araçları, uzay ve haberleşme terimlerinin sade tanımları.",
        "sozluk",
    ) + f"""
<section class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Sayfa yolu">
      <a href="index.html">Ana Sayfa</a><span>/</span>
      <em>Havacılık Sözlüğü</em>
    </nav>
    <h1 class="page-title">Havacılık Sözlüğü</h1>
    <p class="page-sub">{len(GD.TERMS)} terim · {len(GD.CATS)} kategori</p>
    <p class="page-lead">
      Aerodinamikten uydu haberleşmesine, derslerde ve atölyelerde karşılaşacağınız temel kavramlar.
      Terimleri arayabilir veya ilk harfe göre filtreleyebilirsiniz.
    </p>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="gloss__bar">
      <input class="gloss__input" id="glossSearch" type="search" autocomplete="off"
             placeholder="Terim veya tanım ara…" aria-label="Sözlükte ara">
      <div class="letterbar" role="group" aria-label="Harfe göre filtrele">
        {letter_btns}
      </div>
    </div>
    <p class="gloss__count" id="glossCount">{len(GD.TERMS)} terim gösteriliyor</p>
    <div class="terms" id="termList">
{cards}    </div>
    <p class="gloss__empty" id="glossEmpty" hidden>Bu filtreye uyan terim bulunamadı.</p>
  </div>
</section>
""" + foot()


def search_index():
    items = []

    def add(title, cat, url, text):
        items.append({"title": title, "cat": cat, "url": url, "text": text})

    add("Ana Sayfa", "Sayfa", "index.html",
        "Türkiye'nin hava ve uzay araçları, kategoriler, okul tanıtımı")
    add("Araçlar", "Sayfa", "iha.html",
        "İnsansız hava araçları, insanlı hava araçları ve uzay araçları kategorileri")
    add("İnsansız Hava Araçları", "Sayfa", "insansiz.html",
        "Baykar ve TUSAŞ platformlarının tam listesi, üreticiye göre filtreleme")
    add("İnsanlı Hava Araçları", "Sayfa", "insanli.html",
        "HÜRJET HÜRKUŞ KAAN GÖKBEY eğitim uçağı muharip uçak helikopter")
    add("Uzay Araçları", "Sayfa", "uzay.html",
        "Gözlem uyduları, haberleşme uyduları, küçük ve kübik uydular, yolda olan projeler, galeri")
    add("Baykar", "Üretici", "baykar.html",
        "Bayraktar TB2 TB3 Akıncı Kızılelma Kalkan insansız hava araçları")
    add("TUSAŞ", "Üretici", "tusas.html",
        "ANKA Aksungur ANKA-3 HÜRJET HÜRKUŞ KAAN GÖKBEY")
    add("Hakkımızda", "Sayfa", "okulumuz.html",
        "Pazar Şehit Murat Naiboğlu Sivil Havacılık Mesleki ve Teknik Anadolu Lisesi okul "
        "tanıtımı, atölyeler, fotoğraflar")
    add("Havacılık Sözlüğü", "Sayfa", "sozluk.html",
        "Havacılık, İHA, uzay ve haberleşme terimlerinin tanımları")

    for p in P:
        text = " ".join([p["type"], p["desc"], MAKERS[p["maker"]]["name"]]
                        + TAGS.get(p["slug"], []))
        add(p["name"], "İnsansız Hava Aracı", p["slug"] + ".html", text)

    for m in MANNED:
        add(m["name"], "İnsanlı Hava Aracı", "insanli.html",
            " ".join([m["type"], m["desc"], m.get("maker", "")]))

    for g in SD.SPACE_GROUPS:
        add(g["title"], "Uzay Kategorisi", "uzay-%s.html" % g["key"],
            g["sub"] + ". " + g["lead"])

    for s in SD.SPACE_ITEMS:
        add(s["name"], "Uzay Aracı", s["slug"] + ".html",
            " ".join([s.get("type", ""), s.get("maker", ""), s.get("year", ""), s.get("desc", "")]))

    for term, cat, definition in GD.TERMS:
        add(term, "Sözlük", "sozluk.html", cat + ". " + definition)

    return items


def main():
    os.makedirs(OUT, exist_ok=True)
    files = {
        "index.html": home_page(),
        "iha.html": hub_page(),
        "insansiz.html": insansiz_page(),
        "insanli.html": gallery_page(
            MANNED,
            "İnsanlı Hava Araçları",
            "Eğitim · Muharip · Helikopter",
            "TUSAŞ tarafından geliştirilen insanlı uçak ve helikopterler.",
            "Türkiye'nin insanlı hava araçları: HÜRJET, HÜRKUŞ, KAAN ve GÖKBEY.",
        ),
        "uzay.html": space_page(),
        "baykar.html": maker_page("baykar", BAYKAR_INTRO),
        "tusas.html": maker_page("tusas", TUSAS_INTRO),
        "sozluk.html": sozluk_page(),
        "okulumuz.html": okul_page(),
    }
    for i, p in enumerate(P):
        files[p["slug"] + ".html"] = detail_page(p, i)

    for item in SD.SPACE_ITEMS:
        files[item["slug"] + ".html"] = space_detail_page(item)

    for g in SD.SPACE_GROUPS:
        files["uzay-%s.html" % g["key"]] = space_group_page(g)

    for name, html in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(html)
        print("yazıldı:", name)

    index_path = os.path.join(OUT, "assets", "arama.json")
    os.makedirs(os.path.dirname(index_path), exist_ok=True)
    with open(index_path, "w", encoding="utf-8") as f:
        json.dump(search_index(), f, ensure_ascii=False, separators=(",", ":"))
    print("yazıldı: assets/arama.json")


if __name__ == "__main__":
    main()
