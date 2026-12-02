# -*- coding: utf-8 -*-
"""Uzay araçları verisi: gruplanmış uydular ve detaylı künyeleri."""

TEMS = "Temsili görsel"
TEMS_CREDIT = "Görsel: temsilî çizim (tanıtım amaçlı)"

SPACE_GROUPS = [
    {
        "key": "gozlem",
        "title": "Gözlem Uyduları",
        "sub": "Yer gözlem · Görüntüleme",
        "lead": (
            "Türkiye'nin yer gözlem uyduları; tarım, ormancılık, haritacılık, şehir planlama ve "
            "afet yönetimi için görüntü üretir. Bu gruptaki uydular Dünya'nın yüzeyini farklı "
            "çözünürlüklerde fotoğraflar."
        ),
        "img": "img/uzay-gozlem-temsili.jpg",
    },
    {
        "key": "haberlesme",
        "title": "Haberleşme Uyduları",
        "sub": "TÜRKSAT kuşağı",
        "lead": (
            "TÜRKSAT uyduları, televizyon yayıncılığından kurumsal veri iletişimine kadar geniş bir "
            "hizmet yelpazesi sunar. 1994'te başlayan kuşak, 2024'te fırlatılan TÜRKSAT 6A ile "
            "kendi uydusunu üretebilen bir programa dönüştü."
        ),
        "img": "img/uzay-haberlesme-temsili.jpg",
    },
    {
        "key": "kucuk",
        "title": "Küçük ve Kübik Uydular",
        "sub": "CubeSat · Öğrenci projeleri",
        "lead": (
            "Üniversite ve lise takımlarının geliştirdiği küçük uydular, uzay teknolojilerine giriş "
            "kapısıdır. Birkaç kilogram ağırlığındaki bu uydular, gerçek yörünge koşullarında "
            "haberleşme ve sensör denemesi yapma imkânı verir."
        ),
        "img": "img/uzay-kup-temsili.jpg",
    },
    {
        "key": "yolda",
        "title": "Yolda Olan Projeler",
        "sub": "Geliştirme ve fırlatma hazırlığı",
        "lead": (
            "Bu başlıktaki araçlar henüz yörüngede değil; tasarım, üretim veya fırlatma hazırlığı "
            "aşamasında. Tarihler kurum duyurularına göre değişebilir."
        ),
        "img": "img/uzay-sar-temsili.jpg",
    },
]

SPACE_ITEMS = [
    # ------------------------------------------------------------------ GÖZLEM
    {
        "slug": "uydu-bilsat",
        "group": "gozlem",
        "name": "BİLSAT",
        "type": "Yer Gözlem Uydusu",
        "year": "2003",
        "maker": "BİLTEN · TÜBİTAK UZAY",
        "img": "img/uzay-gozlem-temsili.jpg",
        "images": ["img/uzay-gozlem-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Türkiye'nin ilk yer gözlem uydusu. 2003'te yörüngeye gönderildi ve ülkeye ilk kez "
            "kendi görüntüleme verisini kazandırdı."
        ),
        "long": [
            "BİLSAT, Türkiye'nin ilk yer gözlem uydusudur. 27 Eylül 2003'te fırlatılan uydu, "
            "BİLTEN ve TÜBİTAK UZAY'ın yürüttüğü program kapsamında İngiliz Surrey Uydu Teknolojileri "
            "(SSTL) firmasıyla ortak üretildi. Türk mühendisler tasarım ve entegrasyon sürecinde "
            "birlikte çalıştı.",
            "Uydu, yaklaşık 12 metre çözünürlüklü pankromatik ve 24 metre çözünürlüklü çok bantlı "
            "görüntü alabiliyordu. Bu görüntüler haritacılık, arazi kullanımı ve afet izleme gibi "
            "alanlarda kullanıldı.",
            "BİLSAT'ın asıl önemi, Türkiye'de bir uydu programının nasıl kurulacağını göstermesiydi: "
            "yer istasyonu, görüntü işleme zinciri ve mühendis yetiştirme süreci bu projeyle başladı. "
            "Uydu yaklaşık üç yıl görev yaptı.",
        ],
        "specs": [
            ("Fırlatma", "27 Eylül 2003"),
            ("Çözünürlük", "~12 m pankromatik / ~24 m çok bantlı"),
            ("Görev", "Yer gözlem, görüntüleme"),
            ("Üretim", "BİLTEN · TÜBİTAK UZAY · SSTL ortaklığı"),
            ("Önemi", "Türkiye'nin ilk yer gözlem uydusu"),
        ],
    },
    {
        "slug": "uydu-rasat",
        "group": "gozlem",
        "name": "RASAT",
        "type": "Yer Gözlem Uydusu",
        "year": "2011",
        "maker": "TÜBİTAK UZAY",
        "img": "img/uzay-gozlem-temsili.jpg",
        "images": ["img/uzay-gozlem-temsili.jpg", "img/uzay-gokturk.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "TÜBİTAK UZAY tarafından tasarlanıp üretilen ilk yerli yer gözlem uydusu; 2011'den "
            "2022'ye kadar görüntü sağladı."
        ),
        "long": [
            "RASAT, 17 Ağustos 2011'de fırlatıldı. BİLSAT'tan farklı olarak tasarımı ve üretimi "
            "TÜBİTAK UZAY tarafından yapıldı; bu yönüyle Türkiye'nin ilk millî yer gözlem uydusu "
            "kabul edilir.",
            "Uydu, 7,5 metre çözünürlüklü siyah-beyaz ve 15 metre çözünürlüklü renkli görüntü "
            "alabiliyordu. Görüntüler afet yönetimi, tarım, orman ve şehir planlama çalışmalarında "
            "kullanıldı.",
            "RASAT, beklenen görev ömrünü aşarak yaklaşık 11 yıl boyunca veri sağladı ve 2022'de "
            "görevi sonlandırıldı. Uydunun yer istasyonu ve görüntü işleme altyapısı, sonraki "
            "projelerin temelini oluşturdu.",
        ],
        "specs": [
            ("Fırlatma", "17 Ağustos 2011"),
            ("Çözünürlük", "7,5 m siyah-beyaz / 15 m renkli"),
            ("Görev süresi", "2011 – 2022 (yaklaşık 11 yıl)"),
            ("Görev", "Yer gözlem, afet izleme, haritacılık"),
            ("Üretim", "TÜBİTAK UZAY (millî tasarım)"),
        ],
    },
    {
        "slug": "uydu-gokturk-2",
        "group": "gozlem",
        "name": "GÖKTÜRK-2",
        "type": "Yüksek Çözünürlüklü Yer Gözlem Uydusu",
        "year": "2012",
        "maker": "TUSAŞ · TÜBİTAK UZAY",
        "img": "img/uzay-gokturk.jpg",
        "images": ["img/uzay-gokturk.jpg", "img/uzay-gozlem-temsili.jpg"],
        "credit": "Foto: Wikimedia Commons · CC BY-SA 4.0 · maket",
        "note": "Maket",
        "desc": (
            "TUSAŞ ve TÜBİTAK UZAY işbirliğiyle üretilen, 2,5 metre çözünürlüklü yer gözlem "
            "uydusu; 2012'de fırlatıldı."
        ),
        "long": [
            "GÖKTÜRK-2, 18 Aralık 2012'de Çin'den fırlatıldı. Uydunun tasarım ve üretiminde TUSAŞ "
            "ana yüklenici, TÜBİTAK UZAY ise görüntüleme yükü ve yer segmenti ortağı olarak görev "
            "aldı.",
            "Yaklaşık 2,5 metre çözünürlüklü pankromatik görüntü alabilen uydu, Türkiye'nin kendi "
            "imkânlarıyla geliştirdiği ilk yüksek çözünürlüklü gözlem uydusudur. Askerî keşif, "
            "haritacılık ve afet izleme görevlerinde kullanıldı.",
            "GÖKTÜRK-2 ile Türkiye, uydu gövdesi, güç sistemi ve haberleşme zincirini birlikte "
            "yönetme deneyimi kazandı. Bu deneyim, sonraki GÖKTÜRK ve İMECE projelerine aktarıldı.",
        ],
        "specs": [
            ("Fırlatma", "18 Aralık 2012"),
            ("Çözünürlük", "~2,5 m pankromatik"),
            ("Yörünge", "Alçak Dünya yörüngesi (~680 km)"),
            ("Görev", "Keşif, haritacılık, afet izleme"),
            ("Üretim", "TUSAŞ · TÜBİTAK UZAY"),
        ],
    },
    {
        "slug": "uydu-gokturk-1",
        "group": "gozlem",
        "name": "GÖKTÜRK-1",
        "type": "Yüksek Çözünürlüklü Yer Gözlem Uydusu",
        "year": "2016",
        "maker": "TUSAŞ · TÜBİTAK UZAY · ASELSAN",
        "img": "img/uzay-gozlem-temsili.jpg",
        "images": ["img/uzay-gozlem-temsili.jpg", "img/uzay-gokturk.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Yaklaşık 80 santimetre çözünürlüğe inen, Türkiye'nin en yüksek çözünürlüklü gözlem "
            "uydularından biri; 2016'da fırlatıldı."
        ),
        "long": [
            "GÖKTÜRK-1, 5 Aralık 2016'da Fransız Guyanası'ndan fırlatıldı. Projede TUSAŞ uydu "
            "platformunu, TÜBİTAK UZAY görüntüleme yükünü, ASELSAN ise haberleşme ve elektronik "
            "sistemleri geliştirdi.",
            "Uydu, yaklaşık 0,8 metre çözünürlüklü pankromatik görüntü üretiyor. Bu çözünürlük, "
            "bina ve araç ölçeğinde ayrıntı görmeyi mümkün kılar; haritacılık, şehir planlama ve "
            "tarım izlemede kullanılır.",
            "GÖKTÜRK-1, millî uydu teknolojilerinde önemli bir eşik oldu: uydu gövdesi, optik yük ve "
            "yer istasyonu yazılımı aynı projede birlikte geliştirildi. Uydu hâlen görüntü "
            "sağlamaya devam ediyor.",
        ],
        "specs": [
            ("Fırlatma", "5 Aralık 2016"),
            ("Çözünürlük", "~0,8 m pankromatik"),
            ("Yörünge", "Güneş eşzamanlı alçak yörünge"),
            ("Görev", "Yüksek çözünürlüklü görüntüleme"),
            ("Üretim", "TUSAŞ · TÜBİTAK UZAY · ASELSAN"),
        ],
    },
    {
        "slug": "uydu-imece",
        "group": "gozlem",
        "name": "İMECE",
        "type": "Yüksek Çözünürlüklü Yer Gözlem Uydusu",
        "year": "2023",
        "maker": "TÜBİTAK UZAY",
        "img": "img/uzay-imece-temsili.jpg",
        "images": ["img/uzay-imece-temsili.jpg", "img/uzay-gozlem-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Yaklaşık 1 metre altı çözünürlükle görüntü alan, Türkiye'nin ilk yerli ve millî "
            "yüksek çözünürlüklü görüntüleme uydusu."
        ),
        "long": [
            "İMECE, 15 Nisan 2023'te fırlatıldı. Uydu TÜBİTAK UZAY tarafından geliştirildi; "
            "görüntüleme yükü, gövde ve yer istasyonu yazılımı aynı program içinde üretildi.",
            "Yaklaşık 1 metre çözünürlüklü pankromatik görüntü alan uydu, 680 kilometre "
            "yükseklikteki güneş eşzamanlı yörüngesinde görev yapıyor. Tarım, ormancılık, "
            "haritacılık, çevre izleme ve afet yönetimi başlıca kullanım alanları.",
            "İMECE'nin adı, projede görev alan ekiplerin ortak çalışmasını anlatır. Uydu, "
            "Türkiye'nin görüntüleme uydularında dışa bağımlılığını azaltan bir adım olarak "
            "değerlendiriliyor.",
        ],
        "specs": [
            ("Fırlatma", "15 Nisan 2023"),
            ("Çözünürlük", "~1 m pankromatik / ~4 m çok bantlı"),
            ("Yörünge", "Güneş eşzamanlı (~680 km)"),
            ("Görev", "Tarım, haritacılık, afet yönetimi"),
            ("Üretim", "TÜBİTAK UZAY (millî)"),
        ],
    },
    # -------------------------------------------------------------- HABERLEŞME
    {
        "slug": "uydu-turksat-1a",
        "group": "haberlesme",
        "name": "TÜRKSAT 1A",
        "type": "Haberleşme Uydusu (başarısız fırlatma)",
        "year": "1994",
        "maker": "Aérospatiale · TÜRKSAT",
        "img": "img/uzay-haberlesme-temsili.jpg",
        "images": ["img/uzay-haberlesme-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Türkiye'nin ilk haberleşme uydusu denemesi. 1994'te fırlatma aracı arızalandı ve "
            "uydu yörüngeye ulaşamadı."
        ),
        "long": [
            "TÜRKSAT 1A, 24 Ocak 1994'te Ariane 4 roketiyle fırlatıldı. Fırlatmanın son aşamasında "
            "meydana gelen arıza nedeniyle uydu yörüngeye oturtulamadı ve görev kaybedildi.",
            "Bu başarısızlık, Türkiye'nin uydu sahibi olma sürecinde önemli bir deneyim oldu: "
            "fırlatma sigortası, yedek uydu planlaması ve yer segmenti hazırlığı gibi konular "
            "programın bundan sonraki adımlarını şekillendirdi.",
            "TÜRKSAT 1A hiç hizmet veremediyse de Türkiye'nin haberleşme uydusu programının "
            "başlangıç noktası kabul edilir. Aynı yıl içinde yedek uydu TÜRKSAT 1B fırlatıldı.",
        ],
        "specs": [
            ("Fırlatma", "24 Ocak 1994"),
            ("Fırlatma aracı", "Ariane 4"),
            ("Sonuç", "Başarısız — yörüngeye ulaşamadı"),
            ("Görev", "Haberleşme (planlanan)"),
            ("Üretim", "Aérospatiale (Fransa)"),
        ],
    },
    {
        "slug": "uydu-turksat-1b",
        "group": "haberlesme",
        "name": "TÜRKSAT 1B",
        "type": "Haberleşme Uydusu",
        "year": "1994",
        "maker": "Aérospatiale · TÜRKSAT",
        "img": "img/uzay-haberlesme-temsili.jpg",
        "images": ["img/uzay-haberlesme-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Türkiye'nin yörüngede hizmet veren ilk haberleşme uydusu; 1994'ten itibaren TV ve "
            "telefon trafiği taşıdı."
        ),
        "long": [
            "TÜRKSAT 1B, 10 Ağustos 1994'te fırlatıldı ve aynı yıl hizmete girdi. Böylece Türkiye, "
            "kendi haberleşme uydusuna sahip ülkeler arasına katıldı.",
            "Uydu, 42 derece doğu yörünge konumundan televizyon yayınları ve telefon haberleşmesi "
            "hizmeti verdi. Yurt içindeki uzak bölgelerle kurulan bağlantılar, fiber altyapının "
            "henüz yaygın olmadığı dönemde kritik önemdeydi.",
            "TÜRKSAT 1B, uzun yıllar görevde kaldı ve 2000'lerin başında yörünge dışına alındı. "
            "Türkiye'nin uydu işletmeciliği deneyimi bu uyduyla başladı.",
        ],
        "specs": [
            ("Fırlatma", "10 Ağustos 1994"),
            ("Yörünge konumu", "42° Doğu"),
            ("Görev", "TV yayını, telefon haberleşmesi"),
            ("Üretim", "Aérospatiale (Fransa)"),
            ("Önemi", "Hizmete giren ilk Türk haberleşme uydusu"),
        ],
    },
    {
        "slug": "uydu-turksat-1c",
        "group": "haberlesme",
        "name": "TÜRKSAT 1C",
        "type": "Haberleşme Uydusu",
        "year": "1996",
        "maker": "Aérospatiale · TÜRKSAT",
        "img": "img/uzay-haberlesme-temsili.jpg",
        "images": ["img/uzay-haberlesme-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "TÜRKSAT 1B'nin yedeği olarak fırlatılan uydu; kuşağın kapasitesini genişletti."
        ),
        "long": [
            "TÜRKSAT 1C, 9 Temmuz 1996'da fırlatıldı ve 42 derece doğu konumunda hizmete girdi. "
            "TÜRKSAT 1B ile birlikte çalışarak kuşağın kapasitesini ve güvenilirliğini artırdı.",
            "Uydu üzerinden televizyon yayınları, veri iletişimi ve telefon trafiği taşındı. "
            "Yedekli çalışma sayesinde bir uyduda arıza olduğunda hizmet kesintisiz sürdürülebildi.",
            "TÜRKSAT 1C, 2000'lerin ortasına kadar görev yaptı. Bu uyduyla birlikte Türkiye, "
            "yörünge kaynaklarını (frekans ve konum hakları) yönetme deneyimi kazandı.",
        ],
        "specs": [
            ("Fırlatma", "9 Temmuz 1996"),
            ("Yörünge konumu", "42° Doğu"),
            ("Görev", "TV yayını, veri, telefon"),
            ("Üretim", "Aérospatiale (Fransa)"),
            ("Rol", "TÜRKSAT 1B yedeği"),
        ],
    },
    {
        "slug": "uydu-turksat-2a",
        "group": "haberlesme",
        "name": "TÜRKSAT 2A",
        "type": "Haberleşme Uydusu",
        "year": "2001",
        "maker": "Alcatel Space · TÜRKSAT",
        "img": "img/uzay-haberlesme-temsili.jpg",
        "images": ["img/uzay-haberlesme-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Kuşağın ikinci nesli; daha yüksek güç ve daha geniş kapsama alanı sağladı."
        ),
        "long": [
            "TÜRKSAT 2A, 10 Ocak 2001'de fırlatıldı. Birinci nesil uydulara göre daha güçlü "
            "transponder kapasitesi ve daha geniş kapsama alanı sunuyordu.",
            "Uydu, Avrupa, Orta Doğu ve Orta Asya'yı kapsayan bir hizmet alanı sağladı. "
            "Televizyon yayıncılığının yanında kurumsal veri ağları ve internet bağlantısı için de "
            "kullanıldı.",
            "TÜRKSAT 2A ile Türkiye, uydu kapasitesini ticari müşterilere kiralama modelini "
            "geliştirdi. Uydu 2010'ların başına kadar görevde kaldı.",
        ],
        "specs": [
            ("Fırlatma", "10 Ocak 2001"),
            ("Kuşak", "2. nesil TÜRKSAT"),
            ("Kapsama", "Avrupa, Orta Doğu, Orta Asya"),
            ("Görev", "TV, veri, internet bağlantısı"),
            ("Üretim", "Alcatel Space (Fransa)"),
        ],
    },
    {
        "slug": "uydu-turksat-3a",
        "group": "haberlesme",
        "name": "TÜRKSAT 3A",
        "type": "Haberleşme Uydusu",
        "year": "2008",
        "maker": "Thales Alenia Space · TÜRKSAT",
        "img": "img/uzay-haberlesme-temsili.jpg",
        "images": ["img/uzay-haberlesme-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Yüksek güçlü yayın kapasitesiyle Türkiye'nin uydu yayıncılığında kapasitesini "
            "artıran uydu."
        ),
        "long": [
            "TÜRKSAT 3A, 13 Haziran 2008'de Ariane 5 roketiyle fırlatıldı. Uydu, 42 derece doğu "
            "konumunda hizmete girdi ve kuşağın yayın kapasitesini belirgin biçimde artırdı.",
            "Yüksek güçlü transponderleri sayesinde daha küçük çanak antenlerle yayın alınabiliyordu. "
            "Bu özellik, uydu televizyonculuğunun yaygınlaşmasında etkili oldu.",
            "Uydu, Türkiye'nin yanı sıra Avrupa, Orta Doğu, Kuzey Afrika ve Orta Asya'ya hizmet "
            "verdi. TÜRKSAT 3A, kuşağın en uzun süre görev yapan uydularından biri oldu.",
        ],
        "specs": [
            ("Fırlatma", "13 Haziran 2008"),
            ("Fırlatma aracı", "Ariane 5"),
            ("Yörünge konumu", "42° Doğu"),
            ("Görev", "TV yayını, veri haberleşmesi"),
            ("Üretim", "Thales Alenia Space"),
        ],
    },
    {
        "slug": "uydu-turksat-4a",
        "group": "haberlesme",
        "name": "TÜRKSAT 4A",
        "type": "Haberleşme Uydusu",
        "year": "2014",
        "maker": "Mitsubishi Electric · TÜRKSAT",
        "img": "img/uzay-haberlesme-temsili.jpg",
        "images": ["img/uzay-haberlesme-temsili.jpg", "img/uzay-turksat4b.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Geniş kapsama alanı ve yüksek kapasitesiyle kuşağın en güçlü uydularından biri."
        ),
        "long": [
            "TÜRKSAT 4A, 14 Şubat 2014'te fırlatıldı. Uydu, 42 derece doğu konumunda hizmete girdi "
            "ve kuşağın kapasitesini önemli ölçüde büyüttü.",
            "Uydu üzerinde farklı bantlarda çalışan transponderler bulunuyor; bu sayede hem "
            "televizyon yayını hem de geniş bant veri hizmeti verilebiliyor. Kapsama alanı Avrupa, "
            "Orta Doğu, Afrika ve Asya'yı içeriyor.",
            "TÜRKSAT 4A ile Türkiye, uydu kapasitesini bölgesel bir hizmete dönüştürdü. Uydu "
            "hâlen haberleşme ve yayın hizmetlerinde kullanılıyor.",
        ],
        "specs": [
            ("Fırlatma", "14 Şubat 2014"),
            ("Yörünge konumu", "42° Doğu"),
            ("Kapsama", "Avrupa, Orta Doğu, Afrika, Asya"),
            ("Görev", "TV yayını, geniş bant veri"),
            ("Üretim", "Mitsubishi Electric (Japonya)"),
        ],
    },
    {
        "slug": "uydu-turksat-4b",
        "group": "haberlesme",
        "name": "TÜRKSAT 4B",
        "type": "Haberleşme Uydusu",
        "year": "2015",
        "maker": "Mitsubishi Electric · TÜRKSAT",
        "img": "img/uzay-turksat4b.jpg",
        "images": ["img/uzay-turksat4b.jpg", "img/uzay-haberlesme-temsili.jpg"],
        "credit": "Foto: Wikimedia Commons · CC BY-SA 4.0 · TEKNOFEST 2022 maketi",
        "note": "Maket",
        "desc": (
            "TÜRKSAT 4A'nın yedeği olarak 50 derece doğu konumunda konuşlandırılan haberleşme "
            "uydusu."
        ),
        "long": [
            "TÜRKSAT 4B, 16 Ekim 2015'te fırlatıldı ve 50 derece doğu yörünge konumuna yerleştirildi. "
            "Bu konum, kuşağın doğuya doğru kapsama alanını genişletmesini sağladı.",
            "Uydu, geniş bant internet ve kurumsal veri haberleşmesi başta olmak üzere yayın "
            "hizmetleri de veriyor. Yüksek kapasiteli transponderleri, yoğun veri trafiğinin "
            "taşınmasına imkân tanıyor.",
            "TÜRKSAT 4B, 4A ile birlikte yedekli bir kuşak yapısı oluşturdu. İki uydunun birlikte "
            "çalışması, hizmet sürekliliği açısından önemli bir adımdı.",
        ],
        "specs": [
            ("Fırlatma", "16 Ekim 2015"),
            ("Yörünge konumu", "50° Doğu"),
            ("Görev", "Geniş bant, veri, yayın"),
            ("Üretim", "Mitsubishi Electric (Japonya)"),
            ("Rol", "TÜRKSAT 4A ile yedekli kuşak"),
        ],
    },
    {
        "slug": "uydu-turksat-5a",
        "group": "haberlesme",
        "name": "TÜRKSAT 5A",
        "type": "Haberleşme Uydusu",
        "year": "2021",
        "maker": "Airbus · TÜRKSAT",
        "img": "img/uzay-haberlesme-temsili.jpg",
        "images": ["img/uzay-haberlesme-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Kuşağın yeni nesil uydularından biri; 31 derece doğu konumunda hizmet veriyor."
        ),
        "long": [
            "TÜRKSAT 5A, 8 Ocak 2021'de Falcon 9 roketiyle fırlatıldı. Uydu 31 derece doğu "
            "konumunda hizmete girdi ve kuşağın kapsama alanını genişletti.",
            "Elektrik itki sistemiyle yörüngede konumunu koruyan uydu, daha uzun görev ömrü ve "
            "daha verimli yakıt kullanımı sağlıyor. Televizyon yayınları ve veri haberleşmesi "
            "başlıca görevleri arasında.",
            "TÜRKSAT 5A ile Türkiye, kuşağını yenileme sürecine girdi. Uydu, 5B ile birlikte "
            "TÜRKSAT'ın yeni nesil kapasitesini oluşturuyor.",
        ],
        "specs": [
            ("Fırlatma", "8 Ocak 2021"),
            ("Fırlatma aracı", "Falcon 9"),
            ("Yörünge konumu", "31° Doğu"),
            ("Görev", "TV yayını, veri haberleşmesi"),
            ("Üretim", "Airbus (Avrupa)"),
        ],
    },
    {
        "slug": "uydu-turksat-5b",
        "group": "haberlesme",
        "name": "TÜRKSAT 5B",
        "type": "Yüksek Kapasiteli Haberleşme Uydusu",
        "year": "2021",
        "maker": "Airbus · TÜRKSAT",
        "img": "img/uzay-haberlesme-temsili.jpg",
        "images": ["img/uzay-haberlesme-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Türkiye'nin en yüksek kapasiteli haberleşme uydusu; 42 derece doğu konumunda."
        ),
        "long": [
            "TÜRKSAT 5B, 19 Aralık 2021'de Falcon 9 roketiyle fırlatıldı. Uydu, 42 derece doğu "
            "konumunda hizmete girerek kuşağın kapasitesini belirgin biçimde artırdı.",
            "Yüksek verimli çoklu nokta demet (spot beam) yapısı, aynı frekansın farklı bölgelerde "
            "tekrar kullanılmasına imkân verir. Bu sayede uçak ve gemi bağlantıları ile geniş bant "
            "internet hizmeti sunulabiliyor.",
            "TÜRKSAT 5B, Türkiye'nin uydu kapasitesini yaklaşık iki katına çıkaran bir proje olarak "
            "duyuruldu. Uydu, 5A ile birlikte yeni nesil kuşağı oluşturuyor.",
        ],
        "specs": [
            ("Fırlatma", "19 Aralık 2021"),
            ("Fırlatma aracı", "Falcon 9"),
            ("Yörünge konumu", "42° Doğu"),
            ("Görev", "Geniş bant, uçak/gemi bağlantısı"),
            ("Üretim", "Airbus (Avrupa)"),
        ],
    },
    {
        "slug": "uydu-turksat-6a",
        "group": "haberlesme",
        "name": "TÜRKSAT 6A",
        "type": "Haberleşme Uydusu (yerli ve millî)",
        "year": "2024",
        "maker": "TUSAŞ · TÜBİTAK UZAY · ASELSAN",
        "img": "img/uzay-turksat6a.jpg",
        "images": ["img/uzay-turksat6a.jpg", "img/uzay-haberlesme-temsili.jpg"],
        "credit": "Foto: Wikimedia Commons · CC BY-SA 4.0 · maket",
        "note": "Maket",
        "desc": (
            "Türkiye'nin ilk yerli ve millî haberleşme uydusu; Temmuz 2024'te yörüngeye fırlatıldı."
        ),
        "long": [
            "TÜRKSAT 6A, 8 Temmuz 2024'te Falcon 9 roketiyle fırlatıldı. Uydu, TUSAŞ ana "
            "yükleniciliğinde TÜBİTAK UZAY ve ASELSAN işbirliğiyle Türkiye'de üretildi.",
            "Uydunun gövdesi, güç sistemi, haberleşme yükü ve yer istasyonu yazılımı millî imkânlarla "
            "geliştirildi. 42 derece doğu konumunda hizmet veren uydu, televizyon yayıncılığı ve "
            "veri haberleşmesi yapıyor.",
            "Kapsama alanı Avrupa, Orta Doğu, Asya ve Afrika'yı içeriyor; bu sayede Türkiye'nin "
            "uydu hizmetleri ihracatında da yeni bir dönem başladı. TÜRKSAT 6A, haberleşme "
            "uydularında dışa bağımlılığı azaltan en somut adım.",
        ],
        "specs": [
            ("Fırlatma", "8 Temmuz 2024"),
            ("Yörünge konumu", "42° Doğu"),
            ("Kapsama", "Avrupa, Orta Doğu, Asya, Afrika"),
            ("Görev", "TV yayını, veri haberleşmesi"),
            ("Üretim", "TUSAŞ · TÜBİTAK UZAY · ASELSAN (millî)"),
        ],
    },
    # ------------------------------------------------------------------ KÜÇÜK
    {
        "slug": "uydu-itupsat1",
        "group": "kucuk",
        "name": "İTÜpSAT1",
        "type": "1U CubeSat",
        "year": "2009",
        "maker": "İstanbul Teknik Üniversitesi",
        "img": "img/uzay-kup-temsili.jpg",
        "images": ["img/uzay-kup-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Türkiye'nin ilk öğrenci uydusu; 2009'da Hindistan'dan fırlatılan 1U CubeSat."
        ),
        "long": [
            "İTÜpSAT1, 23 Eylül 2009'da PSLV roketiyle fırlatıldı. İstanbul Teknik Üniversitesi "
            "öğrenci ve akademisyenlerinin geliştirdiği uydu, 10×10×10 santimetrelik 1U CubeSat "
            "standardındadır.",
            "Uydunun görevi, haberleşme ve telemetri denemeleri yapmaktı. Yer istasyonuyla kurulan "
            "bağlantılar sayesinde öğrenciler gerçek yörünge koşullarında uydu işletmeyi öğrendi.",
            "İTÜpSAT1, Türkiye'de üniversite düzeyinde uydu mühendisliği eğitiminin başlangıcı "
            "sayılır. Sonraki küçük uydu projeleri bu deneyimin üzerine kuruldu.",
        ],
        "specs": [
            ("Fırlatma", "23 Eylül 2009"),
            ("Boyut", "1U CubeSat (10×10×10 cm)"),
            ("Görev", "Telemetri, haberleşme denemesi"),
            ("Geliştiren", "İTÜ öğrenci ve akademisyenleri"),
            ("Önemi", "Türkiye'nin ilk öğrenci uydusu"),
        ],
    },
    {
        "slug": "uydu-turksat-3usat",
        "group": "kucuk",
        "name": "TÜRKSAT-3USAT",
        "type": "3U CubeSat",
        "year": "2013",
        "maker": "TÜRKSAT · İTÜ",
        "img": "img/uzay-kup-temsili.jpg",
        "images": ["img/uzay-kup-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "TÜRKSAT ve İTÜ işbirliğiyle geliştirilen 3U küp uydu; amatör telsiz haberleşmesi "
            "denemeleri yaptı."
        ),
        "long": [
            "TÜRKSAT-3USAT, 26 Nisan 2013'te Çin'den fırlatıldı. 3U (30×10×10 cm) boyutundaki uydu, "
            "TÜRKSAT ve İstanbul Teknik Üniversitesi işbirliğiyle geliştirildi.",
            "Uydunun ana görevi amatör telsiz haberleşmesi ve ses kaydı aktarımı denemeleriydi. "
            "Dünya genelindeki amatör telsizciler uydu üzerinden sinyal alıp gönderebildi.",
            "TÜRKSAT-3USAT, kurum ve üniversite işbirliğiyle geliştirilen küçük uydu modelinin ilk "
            "başarılı örneklerinden biri oldu.",
        ],
        "specs": [
            ("Fırlatma", "26 Nisan 2013"),
            ("Boyut", "3U CubeSat (30×10×10 cm)"),
            ("Görev", "Amatör telsiz, ses kaydı aktarımı"),
            ("Geliştiren", "TÜRKSAT · İTÜ"),
            ("Önemi", "Kurum-üniversite ortak küçük uydu projesi"),
        ],
    },
    {
        "slug": "uydu-ubakusat",
        "group": "kucuk",
        "name": "UBAKUSAT",
        "type": "3U CubeSat",
        "year": "2018",
        "maker": "UBAK · İTÜ",
        "img": "img/uzay-kup-temsili.jpg",
        "images": ["img/uzay-kup-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Ulaştırma Bakanlığı ve İTÜ işbirliğiyle geliştirilen, amatör telsiz deneyleri yapan "
            "3U küp uydu."
        ),
        "long": [
            "UBAKUSAT, 2 Nisan 2018'de fırlatıldı. Uydu, Ulaştırma, Denizcilik ve Haberleşme "
            "Bakanlığı ile İTÜ işbirliğinde geliştirilen 3U CubeSat'tır.",
            "Görevleri arasında amatör telsiz haberleşmesi, telemetri aktarımı ve düşük çözünürlüklü "
            "kamera denemeleri yer alıyordu. Uydu, yörüngede bir süre veri gönderdi.",
            "UBAKUSAT, Türkiye'nin küçük uydu ekosisteminde üniversite-sanayi-kamu işbirliğini "
            "gösteren bir örnektir.",
        ],
        "specs": [
            ("Fırlatma", "2 Nisan 2018"),
            ("Boyut", "3U CubeSat"),
            ("Görev", "Amatör telsiz, telemetri, kamera"),
            ("Geliştiren", "UBAK · İTÜ"),
            ("Önemi", "Kamu-üniversite işbirliği"),
        ],
    },
    {
        "slug": "uydu-aselsat",
        "group": "kucuk",
        "name": "ASELSAT",
        "type": "3U CubeSat",
        "year": "2021",
        "maker": "ASELSAN",
        "img": "img/uzay-kup-temsili.jpg",
        "images": ["img/uzay-kup-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "ASELSAN tarafından geliştirilen küçük uydu; yeni haberleşme ve görüntüleme "
            "teknolojilerini yörüngede denedi."
        ),
        "long": [
            "ASELSAT, 24 Ocak 2021'de Falcon 9 roketiyle fırlatıldı. ASELSAN'ın küçük uydu "
            "platformu üzerinde geliştirdiği bu uydu, 3U CubeSat sınıfındadır.",
            "Uydunun amacı, yeni nesil haberleşme ekipmanlarını ve kamera sistemlerini gerçek "
            "yörünge koşullarında test etmekti. Elde edilen veriler, sonraki uydu projelerinde "
            "kullanıldı.",
            "ASELSAT, özel sektörün küçük uydu alanına yatırım yapmasının somut örneklerinden "
            "biridir.",
        ],
        "specs": [
            ("Fırlatma", "24 Ocak 2021"),
            ("Fırlatma aracı", "Falcon 9"),
            ("Boyut", "3U CubeSat"),
            ("Görev", "Haberleşme ve kamera denemesi"),
            ("Geliştiren", "ASELSAN"),
        ],
    },
    {
        "slug": "uydu-grizu-263a",
        "group": "kucuk",
        "name": "Grizu-263A",
        "type": "PocketQube",
        "year": "2022",
        "maker": "Zonguldak Bülent Ecevit Üniversitesi",
        "img": "img/uzay-kup-temsili.jpg",
        "images": ["img/uzay-kup-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Zonguldak Bülent Ecevit Üniversitesi öğrencilerinin geliştirdiği, 5×5×5 santimetrelik "
            "cep uydusu."
        ),
        "long": [
            "Grizu-263A, 13 Ocak 2022'de fırlatıldı. Zonguldak Bülent Ecevit Üniversitesi Grizu-263 "
            "Uzay Takımı'nın geliştirdiği uydu, PocketQube standardında 5×5×5 santimetre "
            "boyutundadır.",
            "Uydunun görevi, düşük güçlü haberleşme ve telemetri denemeleri yapmaktı. Takım, uyduyu "
            "kendi imkânlarıyla tasarlayıp test etti.",
            "Grizu-263A, Türkiye'nin ilk cep uydusu olarak anılıyor. Proje, üniversite takımlarının "
            "küçük bütçelerle de uzaya erişebildiğini göstermesi açısından önemli.",
        ],
        "specs": [
            ("Fırlatma", "13 Ocak 2022"),
            ("Boyut", "PocketQube (5×5×5 cm)"),
            ("Görev", "Telemetri, haberleşme denemesi"),
            ("Geliştiren", "ZBEÜ Grizu-263 Uzay Takımı"),
            ("Önemi", "Türkiye'nin ilk cep uydusu"),
        ],
    },
    # ------------------------------------------------------------------- YOLDA
    {
        "slug": "uydu-gokturk-3",
        "group": "yolda",
        "name": "GÖKTÜRK-3 (SAR)",
        "type": "Radar Görüntüleme Uydusu",
        "year": "Geliştirme",
        "maker": "TUSAŞ · ASELSAN · TÜBİTAK UZAY",
        "img": "img/uzay-sar-temsili.jpg",
        "images": ["img/uzay-sar-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Sentetik açıklıklı radar (SAR) ile gece ve bulutlu havada da görüntü alabilen, "
            "geliştirme aşamasındaki uydu."
        ),
        "long": [
            "GÖKTÜRK-3, sentetik açıklıklı radar (SAR) yükü taşıyacak bir yer gözlem uydusudur. "
            "Radar görüntüleme, optik uyduların aksine gece ve bulutlu havalarda da çalışabildiği "
            "için afet ve güvenlik uygulamalarında önemli bir yetenek kazandırır.",
            "Proje kapsamında TUSAŞ uydu platformunu, ASELSAN radar yükünü, TÜBİTAK UZAY ise yer "
            "segmenti ve görüntü işleme tarafını geliştiriyor.",
            "Uydu henüz yörüngede değil; üretim ve test çalışmaları sürüyor. Fırlatma tarihi kurum "
            "duyurularına göre güncelleniyor. Bu sayfadaki görsel temsilîdir.",
        ],
        "specs": [
            ("Durum", "Geliştirme / fırlatma hazırlığı"),
            ("Yük", "Sentetik açıklıklı radar (SAR)"),
            ("Avantaj", "Gece ve bulutlu havada görüntü"),
            ("Görev", "Afet yönetimi, güvenlik, haritacılık"),
            ("Kurumlar", "TUSAŞ · ASELSAN · TÜBİTAK UZAY"),
        ],
    },
    {
        "slug": "uydu-ayap-1",
        "group": "yolda",
        "name": "AYAP-1",
        "type": "Ay Araştırma Programı Aracı",
        "year": "Program",
        "maker": "TÜBİTAK UZAY · TUSAŞ",
        "img": "img/uzay-ay-temsili.jpg",
        "images": ["img/uzay-ay-temsili.jpg", "img/uzay-firlatma-temsili.jpg"],
        "credit": TEMS_CREDIT,
        "note": TEMS,
        "desc": (
            "Millî Uzay Programı'nın Ay'a erişme hedefi kapsamındaki ilk araç; tasarım ve "
            "hazırlık aşamasında."
        ),
        "long": [
            "AYAP-1, Millî Uzay Programı'nda yer alan Ay Araştırma Programı'nın ilk aracıdır. Hedef, "
            "Türkiye'nin kendi geliştirdiği bir aracı Ay yüzeyine ulaştırmak ve orada bilimsel "
            "ölçümler yapmak.",
            "Program kapsamında itki sistemi, haberleşme, güdüm ve iniş teknolojileri geliştiriliyor. "
            "Bu teknolojiler, Dünya yörüngesinin ötesine geçen görevler için temel oluşturuyor.",
            "Araç henüz fırlatılmadı; takvim kurum duyurularına göre güncelleniyor. Sayfadaki "
            "görsel temsilîdir.",
        ],
        "specs": [
            ("Durum", "Tasarım ve hazırlık"),
            ("Hedef", "Ay yüzeyine erişim ve ölçüm"),
            ("Program", "Millî Uzay Programı · Ay Araştırma Programı"),
            ("Teknolojiler", "İtki, haberleşme, güdüm, iniş"),
            ("Kurumlar", "TÜBİTAK UZAY · TUSAŞ"),
        ],
    },
]

SPACE_GALLERY = [
    ("img/uzay-turksat6a.jpg", "TÜRKSAT 6A maketi", "Türkiye'nin ilk millî haberleşme uydusu"),
    ("img/uzay-gokturk.jpg", "GÖKTÜRK-2 maketi", "Yüksek çözünürlüklü yer gözlem uydusu"),
    ("img/uzay-turksat4b.jpg", "TÜRKSAT 4B maketi", "TEKNOFEST 2022'de sergilenen maket"),
    ("img/uzay-imece-temsili.jpg", "İMECE (temsilî)", "Yerli yüksek çözünürlüklü gözlem uydusu"),
    ("img/uzay-gozlem-temsili.jpg", "Gözlem uydusu (temsilî)", "Yer gözlem uydusu çizimi"),
    ("img/uzay-haberlesme-temsili.jpg", "Haberleşme uydusu (temsilî)", "Jeostasyonel uydu çizimi"),
    ("img/uzay-kup-temsili.jpg", "Küp uydu (temsilî)", "CubeSat çizimi"),
    ("img/uzay-sar-temsili.jpg", "SAR uydusu (temsilî)", "Radar görüntüleme uydusu çizimi"),
    ("img/uzay-firlatma-temsili.jpg", "Fırlatma (temsilî)", "Yörüngeye yerleştirme çizimi"),
    ("img/uzay-ay-temsili.jpg", "Ay aracı (temsilî)", "Ay Araştırma Programı çizimi"),
]
