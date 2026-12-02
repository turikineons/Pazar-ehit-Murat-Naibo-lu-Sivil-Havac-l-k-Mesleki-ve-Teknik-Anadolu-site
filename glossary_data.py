# -*- coding: utf-8 -*-
"""Havacılık ve uzay sözlüğü verisi.

Her kayıt: (terim, kategori, tanım)
Tanımlar eğitim amaçlı, sade ve genel geçer tanımlardır.
"""

TERMS = [
    # ---------------------------------------------------- Aerodinamik ve yapı
    ("Aerodinamik", "Aerodinamik ve Yapı",
     "Havanın hareketli cisimlerle etkileşimini inceleyen bilim dalı. Taşıma ve sürüklenme "
     "kuvvetlerinin nasıl oluştuğunu açıklar."),
    ("Airfoil (kanat profili)", "Aerodinamik ve Yapı",
     "Kanadın kesit biçimi. Üst yüzeydeki hava akışını hızlandırarak basınç farkı ve taşıma "
     "kuvveti oluşturur."),
    ("Açıklık (kanat açıklığı)", "Aerodinamik ve Yapı",
     "Kanat uçları arasındaki mesafe. Genellikle açıklık arttıkça taşıma artar, sürüklenme de "
     "bir miktar yükselir."),
    ("Dihedral", "Aerodinamik ve Yapı",
     "Kanatların gövdeye göre yukarı doğru açı yapması. Yatay dengeyi (stabiliteyi) artırır."),
    ("Flap", "Aerodinamik ve Yapı",
     "Kanadın arka kenarından aşağı açılan hareketli yüzey. Kalkış ve inişte taşımayı artırır, "
     "daha düşük hızda uçuşa izin verir."),
    ("Gövde (füzelaj)", "Aerodinamik ve Yapı",
     "Yükü, mürettebatı, yakıtı ve sistemleri taşıyan ana yapı."),
    ("Hücum açısı", "Aerodinamik ve Yapı",
     "Kanat kirişi ile hava akışı arasındaki açı. Belirli bir değerin üzerine çıkınca taşıma "
     "ani olarak düşer (stall)."),
    ("Kanat yüklemesi", "Aerodinamik ve Yapı",
     "Aracın ağırlığının kanat alanına oranı. Düşük değer daha yumuşak uçuş, yüksek değer daha "
     "çevik ama daha hızlı iniş demektir."),
    ("Sürüklenme (drag)", "Aerodinamik ve Yapı",
     "Hava akışına karşı oluşan direnç kuvveti. Hızın karesiyle birlikte hızla artar."),
    ("Taşıma kuvveti (lift)", "Aerodinamik ve Yapı",
     "Kanadın hava akışı sayesinde oluşturduğu, aracı yukarı kaldıran kuvvet."),
    ("Titanyum ve kompozit", "Aerodinamik ve Yapı",
     "Havacılıkta sık kullanılan malzemeler. Kompozit (karbon elyaf) hafiflik, titanyum ise "
     "yüksek sıcaklık ve yorulma dayanımı sağlar."),

    # ------------------------------------------------------- Uçuş ve kontrol
    ("Aileron", "Uçuş ve Kontrol",
     "Kanadın dış kısmındaki hareketli yüzey. Bir kanatta yukarı, diğerinde aşağı hareket ederek "
     "yatış (roll) kontrolünü sağlar."),
    ("APU (yardımcı güç ünitesi)", "Uçuş ve Kontrol",
     "Motor çalışmadan elektrik ve basınçlı hava sağlayan küçük yardımcı motor."),
    ("ATC (hava trafik kontrol)", "Uçuş ve Kontrol",
     "Uçuşları düzenleyen, birbirinden ayıran ve yönlendiren yer birimi."),
    ("Aviyonik", "Uçuş ve Kontrol",
     "Uçaktaki elektronik seyir, haberleşme, gösterge ve kontrol sistemlerinin bütünü."),
    ("Elevatör (irtifa dümeni)", "Uçuş ve Kontrol",
     "Kuyrukta bulunan hareketli yüzey. Burnun yukarı-aşağı hareketini (pitch) kontrol eder."),
    ("Flaperon", "Uçuş ve Kontrol",
     "Flap ile aileron görevini birlikte yapan kanat yüzeyi; hafif uçaklarda sık görülür."),
    ("İtki (thrust)", "Uçuş ve Kontrol",
     "Aracı ileri iten kuvvet. Pervane, jet motoru veya roket tarafından üretilir."),
    ("İrtifa", "Uçuş ve Kontrol",
     "Aracın referans yüzeye (genellikle deniz seviyesi) göre yüksekliği."),
    ("Kokpit", "Uçuş ve Kontrol",
     "Pilotların uçuşu yönettiği, gösterge ve kumandaların bulunduğu bölüm."),
    ("MTOW (azami kalkış ağırlığı)", "Uçuş ve Kontrol",
     "Hava aracının güvenli biçimde kalkabileceği en yüksek ağırlık."),
    ("Otopilot", "Uçuş ve Kontrol",
     "Aracın belirlenen rota, irtifa ve hızda kendiliğinden uçmasını sağlayan sistem."),
    ("Pervane", "Uçuş ve Kontrol",
     "Dönen kanatçıkları hava kütlesini geriye iterek itki üreten sistem."),
    ("Pist (runway)", "Uçuş ve Kontrol",
     "Uçakların kalkış ve iniş yaptığı, işaretlenmiş düzenlenmiş şerit."),
    ("Rudder (istikamet dümeni)", "Uçuş ve Kontrol",
     "Dikey kuyruktaki hareketli yüzey. Aracın sağa-sola yönelmesini (yaw) sağlar."),
    ("Seyir irtifası", "Uçuş ve Kontrol",
     "Aracın görev boyunca en verimli uçtuğu yükseklik."),
    ("Stall (tutunma kaybı)", "Uçuş ve Kontrol",
     "Hücum açısı aşırı arttığında hava akışının kanattan ayrılması ve taşımanın ani düşmesi."),
    ("Tavan (servis tavanı)", "Uçuş ve Kontrol",
     "Hava aracının güvenle ulaşabildiği en yüksek irtifa."),
    ("Turbofan", "Uçuş ve Kontrol",
     "Jet motoru türü. Büyük fan ile havayı hızlandırıp itki üretir; yolcu uçaklarında yaygındır."),
    ("VFR / IFR", "Uçuş ve Kontrol",
     "Görerek uçuş (VFR) ve aletlerle uçuş (IFR) kuralları. IFR'de pilot konumu aletlerden izler."),
    ("Yaklaşma (approach)", "Uçuş ve Kontrol",
     "İniş öncesi piste hizalanma ve alçalma aşaması."),

    # ------------------------------------------------------- İHA sistemleri
    ("FPV (birinci şahıs görüş)", "İHA Sistemleri",
     "Kameradan alınan görüntünün gecikmesiz olarak pilota/operatöre iletilmesi; yarış ve "
     "ince manevra uçuşlarında kullanılır."),
    ("Faydalı yük (payload)", "İHA Sistemleri",
     "Aracın görev için taşıdığı kamera, sensör, haberleşme terminali gibi yük."),
    ("Havada kalış süresi", "İHA Sistemleri",
     "Aracın yakıt veya batarya sınırı içinde havada kalabildiği süre."),
    ("İHA (UAV)", "İHA Sistemleri",
     "İnsansız hava aracı. Yerden kontrol edilen ya da otonom uçan hava platformu."),
    ("Menzil", "İHA Sistemleri",
     "Aracın tek yakıt dolumu veya tek şarjla kat edebildiği en uzun mesafe."),
    ("Otonom uçuş", "İHA Sistemleri",
     "Aracın önceden tanımlı rota ve görevleri operatör müdahalesi olmadan izlemesi."),
    ("SİHA", "İHA Sistemleri",
     "Silahlı insansız hava aracı; keşif ve taarruz görevlerini birlikte yapabilen platform."),
    ("Telemetri", "İHA Sistemleri",
     "Aracın konum, hız, motor ve batarya durumu gibi verilerinin yer istasyonuna iletilmesi."),
    ("VTOL", "İHA Sistemleri",
     "Dikey kalkış ve iniş yapabilen hava aracı. Pist gerektirmez."),
    ("Yer istasyonu (GCS)", "İHA Sistemleri",
     "İHA'yı kontrol eden, telemetri ve görüntü alan yer sistemleri bütünü."),

    # ---------------------------------------------------------------- Uzay
    ("Alçak Dünya yörüngesi (LEO)", "Uzay",
     "Yerden yaklaşık 160-2.000 km yükseklikteki yörünge. Gözlem ve küçük uydular burada çalışır."),
    ("Fırlatma penceresi", "Uzay",
     "Bir aracın hedef yörüngeye ulaşabilmesi için fırlatmanın yapılabileceği zaman aralığı."),
    ("GEO (yer eşlemeli yörünge)", "Uzay",
     "Yaklaşık 35.786 km yükseklikte, Dünya'nın dönüş hızıyla eşleşen yörünge. Uydu yerden sabit "
     "görünür; haberleşme uyduları için idealdir."),
    ("Kademe (roket)", "Uzay",
     "Roketin yakıtını tüketince ayrılan bölümlerinden her biri. Kademeler ağırlığı azaltır."),
    ("Kübik uydu (CubeSat)", "Uzay",
     "10x10x10 cm'lik '1U' birimine dayanan küçük uydu standardı. Üniversite ve lise takımları "
     "için düşük maliyetli uzay deneyimi sağlar."),
    ("Uydu", "Uzay",
     "Bir gök cismi çevresinde yörüngede hareket eden doğal veya insan yapımı cisim."),
    ("Yer gözlem uydusu", "Uzay",
     "Dünya yüzeyini optik veya radar sensörlerle görüntüleyen uydu; tarım, haritacılık ve afet "
     "yönetiminde kullanılır."),
    ("Yörünge", "Uzay",
     "Bir cismin başka bir cismin çekim etkisi altında izlediği yol."),

    # ------------------------------------------------ Haberleşme ve sensör
    ("Bant genişliği", "Haberleşme ve Sensör",
     "Bir haberleşme kanalının saniyede taşıyabildiği veri miktarı."),
    ("Elektro-optik (EO) kamera", "Haberleşme ve Sensör",
     "Görünür ışıkla görüntü alan kamera sistemi. Gündüz ve açık havada yüksek çözünürlük verir."),
    ("Frekans", "Haberleşme ve Sensör",
     "Saniyedeki titreşim sayısı (hertz). Haberleşme kanalının yerini ve menzilini belirler."),
    ("GNSS (küresel uydu seyir sistemi)", "Haberleşme ve Sensör",
     "Uydulardan gelen sinyallerle konum ve zaman belirleyen sistemlerin genel adı (GPS, Galileo, "
     "GLONASS)."),
    ("Kızılötesi (IR)", "Haberleşme ve Sensör",
     "Gözle görülmeyen, ısı yayan elektromanyetik bant. Gece görüş ve sıcaklık algılamada kullanılır."),
    ("LOS / BLOS", "Haberleşme ve Sensör",
     "Görüş hattı içinde (LOS) ve görüş hattı ötesinde (BLOS) haberleşme. BLOS için uydu veya "
     "röle gerekir."),
    ("Radar kesit alanı (RKA)", "Haberleşme ve Sensör",
     "Bir cismin radara ne kadar güçlü yansıdığının ölçüsü. Küçük RKA düşük görünürlük demektir."),
    ("SAR (yapay açıklıklı radar)", "Haberleşme ve Sensör",
     "Bulutlu ve karanlık koşullarda da görüntü alabilen radar tekniği."),
    ("Uplink / downlink", "Haberleşme ve Sensör",
     "Yerden uyduya doğru veri aktarımı (uplink) ve uydudan yere doğru aktarım (downlink)."),
    ("Veri bağı (data link)", "Haberleşme ve Sensör",
     "Araç ile yer istasyonu arasındaki komut ve veri hattı."),
]

CATS = [
    "Aerodinamik ve Yapı",
    "Uçuş ve Kontrol",
    "İHA Sistemleri",
    "Uzay",
    "Haberleşme ve Sensör",
]
