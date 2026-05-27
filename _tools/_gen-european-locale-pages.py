#!/usr/bin/env python3
"""Generate full marketing locale pages mirroring /de/ structure.

Adds 7 new locales: tr (Turkish), nl (Dutch), pl (Polish), el (Greek),
cs (Czech), da (Danish), sv (Swedish).

Run from repo root:
    python3 _tools/_gen-european-locale-pages.py

Idempotent: re-running overwrites <locale>/index.html.
Author: Jamie Skella (sandbox-generated, native-vocabulary translations).
"""

from pathlib import Path
import json

REPO = Path(__file__).resolve().parent.parent

# Apple/web locale metadata per new locale.
# html_lang -> <html lang="..."> attribute
# native -> native language name shown in switcher
# og_locale -> og:locale value (BCP-47 with underscore)
LOCALES = {
    "tr": {"html_lang": "tr", "native": "Türkçe", "og_locale": "tr_TR"},
    "nl": {"html_lang": "nl", "native": "Nederlands", "og_locale": "nl_NL"},
    "pl": {"html_lang": "pl", "native": "Polski", "og_locale": "pl_PL"},
    "el": {"html_lang": "el", "native": "Ελληνικά", "og_locale": "el_GR"},
    "cs": {"html_lang": "cs", "native": "Čeština", "og_locale": "cs_CZ"},
    "da": {"html_lang": "da", "native": "Dansk", "og_locale": "da_DK"},
    "sv": {"html_lang": "sv", "native": "Svenska", "og_locale": "sv_SE"},
}

# Full hreflang list (existing 14 + 7 new).
HREFLANG_ALL = [
    ("en", "https://pick-up-sign.com/"),
    ("es", "https://pick-up-sign.com/es/"),
    ("fr", "https://pick-up-sign.com/fr/"),
    ("pt", "https://pick-up-sign.com/pt/"),
    ("zh", "https://pick-up-sign.com/zh/"),
    ("ja", "https://pick-up-sign.com/ja/"),
    ("hi", "https://pick-up-sign.com/hi/"),
    ("ar", "https://pick-up-sign.com/ar/"),
    ("ko", "https://pick-up-sign.com/ko/"),
    ("de", "https://pick-up-sign.com/de/"),
    ("it", "https://pick-up-sign.com/it/"),
    ("ru", "https://pick-up-sign.com/ru/"),
    ("no", "https://pick-up-sign.com/no/"),
    ("hr", "https://pick-up-sign.com/hr/"),
    ("tr", "https://pick-up-sign.com/tr/"),
    ("nl", "https://pick-up-sign.com/nl/"),
    ("pl", "https://pick-up-sign.com/pl/"),
    ("el", "https://pick-up-sign.com/el/"),
    ("cs", "https://pick-up-sign.com/cs/"),
    ("da", "https://pick-up-sign.com/da/"),
    ("sv", "https://pick-up-sign.com/sv/"),
    ("x-default", "https://pick-up-sign.com/"),
]

# Language switcher entries in display order, matching existing /de/ pattern.
LANG_SWITCHER = [
    ("", "English"),
    ("es", "Español"),
    ("fr", "Français"),
    ("pt", "Português"),
    ("zh", "中文"),
    ("ja", "日本語"),
    ("hi", "हिन्दी"),
    ("ar", "العربية"),
    ("ko", "한국어"),
    ("de", "Deutsch"),
    ("it", "Italiano"),
    ("ru", "Русский"),
    ("no", "Norsk"),
    ("hr", "Hrvatski"),
    ("tr", "Türkçe"),
    ("nl", "Nederlands"),
    ("pl", "Polski"),
    ("el", "Ελληνικά"),
    ("cs", "Čeština"),
    ("da", "Dansk"),
    ("sv", "Svenska"),
]

# ============================================================
# Translatable strings keyed by locale, mirroring /de/ structure.
# ~120 strings per locale, authored for native vocabulary and brand voice.
# ============================================================

STRINGS = {
    # -------------------- TURKISH --------------------
    "tr": {
        "title": "Ücretsiz Havalimanı Karşılama Tabelası Uygulaması | iPhone ve Android | PickUp Sign",
        "description": "Yolcunun adını ekranda büyükçe gösteren ücretsiz uygulama. Maksimum parlaklık, ekran kapanmaz, reklam yok. iPhone, iPad ve Android.",
        "og_title": "Ücretsiz Havalimanı Karşılama Tabelası Uygulaması | iPhone ve Android | PickUp Sign",
        "og_description": "Yolcunun adını tam ekran gösteren ücretsiz uygulama. Maksimum parlaklık, ekran kapanmaz. iPhone, iPad ve Android.",
        "twitter_description": "Telefonun için ücretsiz karşılama tabelası. Tam ekran, maksimum parlaklık, reklam yok. iPhone, iPad ve Android.",
        # Header nav
        "nav_features": "Özellikler",
        "nav_colours": "Renkler",
        "nav_faq": "SSS",
        # Hero
        "hero_heading": "Onların Adı. Senin Ekranın.",
        "hero_sub": "Havalimanı için en kolay karşılama tabelası. Adı yaz, büyükçe göster. Ekran açık kalır, parlaklık tavanda. Reklam yok. Çevrimdışı çalışır.",
        # How it works
        "how_heading": "Üç adım. Hepsi bu.",
        "step1_title": "Aç",
        "step1_desc": "PickUp Sign'ı aç. Giriş yok, kurulum yok, izin yok.",
        "step2_title": "Yaz",
        "step2_desc": "Adı yaz. Her uzunluk için akıllı satır kaydırma.",
        "step3_title": "Göster",
        "step3_desc": "Tam ekran görünüm. Parlaklık maksimumda. Ekran açık kalır.",
        # Features
        "features_heading_a": "Tek bir iş için yapıldı.",
        "features_heading_b": "Onu kusursuz yapar.",
        "f1_title": "Ekran açık kalır",
        "f1_desc": "Bir ad görünürken ekran asla kararmaz veya kilitlenmez. Çoğu tabela uygulaması bunu unutuyor. Biz unutmuyoruz.",
        "f2_title": "Maksimum parlaklık",
        "f2_desc": "Bir ad gösterdiğin anda parlaklığı otomatik olarak %100'e çıkarır. Diğer uygulamalar bunu yapmaz. Tabelan her ışıkta okunaklı kalır.",
        "f3_title": "Akıllı satır kaydırma",
        "f3_desc": "Adlar ekranı doldurmak için ölçeklenir. Uzun adlar maksimum okunabilirlik için otomatik olarak kaydırılır.",
        "f4_title": "Çevrimdışı çalışır",
        "f4_desc": "İnternet gerekmez. Hiç. Uçak modunda, yer altında, her yerde çalışır.",
        "f5_title": "22 premium renk",
        "f5_desc": "Her markaya, duruma veya zevke uygun 22 özenle seçilmiş arka plan rengi arasından seç.",
        "f6_title": "Reklam yok. Asla.",
        "f6_desc": "Banner yok, açılır pencere yok, kesinti yok. Tabelan ekrandaki tek şey. Olması gerektiği gibi.",
        # Colours
        "colours_heading": "Sana göre yap.",
        "colours_desc": "Siyah ve beyaz ücretsiz. Renk yükseltmesiyle 22 rengin tamamını sadece US$0.99/year karşılığında aç.",
        # Use cases
        "usecases_heading": "Sadece havalimanları değil.",
        "uc1_title": "Havalimanı karşılaması",
        "uc1_desc": "Geliş alanında, adı ekranında büyükçe yazılı bekle. Net, parlak, gözden kaçmaz.",
        "uc2_title": "Şoför ve limuzin",
        "uc2_desc": "Profesyonel sürücüler: kağıt tabelalara veda. Temiz dijital ekran premium hizmet havası verir.",
        "uc3_title": "Otel resepsiyonu",
        "uc3_desc": "VIP misafirleri resepsiyondaki bir tabletle adlarıyla karşıla. Kişisel dokunuş, sıfır çaba.",
        "uc4_title": "Etkinlikler",
        "uc4_desc": "Konferanslar, düğünler, kalabalık buluşmalar. Herkesin okuyabileceği bir ad veya mesaj tut.",
        "uc5_title": "İlk buluşma",
        "uc5_desc": "Birisiyle ilk defa mı buluşuyorsun? Adını göster ki seni bulsunlar.",
        # Testimonials
        "testimonials_heading": "Kullananlar ne diyor.",
        "t1_text": "Eskiden adları karton kutuya yazıyordum, hayvan gibi. O günler geride kaldı.",
        "t1_role": "Özel şoför",
        "t2_text": "Terapistim hayatımı sadeleştirmemi söyledi. Bunu gerçekten başaran tek uygulama buydu",
        "t2_role": "Otel konsiyerji",
        "t3_text": "Telefonu kaldırdım ve direkt bana doğru yürüdüler. Aranma yok, yabancılarla garip göz teması yok. Neredeyse ağlayacaktım",
        "t3_role": "Havalimanı sürücüsü",
        "t4_text": "Üzerinde bir ad olan siyah bir ekran. Ve nedense telefonumdaki en iyi uygulama.",
        "t4_role": "İdari asistan",
        "t5_text": "beş yıldız. ad gösteriyor. ad büyük. daha ne istiyorsunuz bilmiyorum",
        "t5_role": "Rideshare sürücüsü",
        "t6_text": "Bunun bir uygulama olmak zorunda kalmasına inanamıyorum. Kimsenin bunu daha önce yapmamış olmasına da inanamıyorum??",
        "t6_role": "Seyahat koordinatörü",
        "t7_text": "Bir şey yapıyor. Onu kusursuz yapıyor. Keşke hayatımdaki her şey böyle çalışsa",
        "t7_role": "Şoför",
        # FAQ
        "faq_heading": "SSS",
        "q1": "PickUp Sign nasıl çalışır?",
        "a1": "Uygulamayı aç, bir ad yaz ve Göster'e dokun. Telefonun mümkün olduğunca büyük bir adla tam ekran tabela olur. Ekran açık kalır ve parlaklık otomatik olarak maksimuma ayarlanır.",
        "q2": "Çevrimdışı çalışır mı?",
        "a2": "Evet. PickUp Sign tamamen çevrimdışı çalışır. İnternet bağlantısı gerekmez. Her şey cihazında yerel olarak çalışır.",
        "q3": "Ekranım açık kalır mı?",
        "a3": "Evet. Bir ad gösterilirken ekran açık kalır ve parlaklık maksimuma ayarlanır. Ekranın uyanık kalması için dokunmana gerek yok.",
        "q4": "Arka plan rengini nasıl değiştiririm?",
        "a4": "Ekranın altındaki renk seçici simgesine dokun. Siyah ve beyaz ücretsiz. Renk yükseltmesiyle 22 rengin tamamını US$0.99/year karşılığında aç.",
        "q5": "Hangi diller destekleniyor?",
        "a5": "PickUp Sign İngilizce, İspanyolca, Fransızca, Almanca, İtalyanca, Portekizce, Japonca, Korece, Çince (Basitleştirilmiş ve Geleneksel), Arapça ve Hintçe dahil 12 dili destekler. Akıllı satır kaydırma desteklenen tüm yazı sistemleriyle çalışır.",
        "q6": "PickUp Sign ücretsiz mi?",
        "a6": "Evet. Temel özellikler (ad yazma, tam ekran görünüm, ekranı açık tutma ve maksimum parlaklık) tamamen ücretsizdir. Opsiyonel renk yükseltmesi (US$0.99/year) 22 premium arka plan rengini açar.",
        "q7": "Satın alımımı nasıl geri yüklerim?",
        "a7": "Uygulamayı aç, renk seçici simgesine dokun, sonra \"Satın Alımları Geri Yükle\"ye dokun. Satın alımın, başlangıçta nerede yaptığına bağlı olarak Apple ID veya Google hesabın aracılığıyla otomatik olarak geri yüklenir.",
        "q8": "iPad'de çalışır mı?",
        "a8": "Evet. PickUp Sign iPad'de çalışır ve adları daha büyük ve daha görünür göstermek için büyük ekranı sonuna kadar kullanır.",
        "q9": "Android için var mı?",
        "a9": "Evet. PickUp Sign Android için mevcut. Google Play'den indir.",
        "q10": "PickUp Sign verilerimi topluyor mu?",
        "a10": "Hayır. PickUp Sign kesinlikle hiçbir kişisel veri toplamaz. Adlar sadece cihazında saklanır ve hiçbir sunucuya gönderilmez. Analitik yok, izleme yok, reklam yok.",
        "q10_privacy_link": "Gizlilik politikası",
        "q11": "Reklam var mı?",
        "a11": "Hayır. PickUp Sign'da reklam yok ve hiç olmayacak. Havalimanında bir tabela tutarken gerçekten birinin adını kapatan bir banner reklama ihtiyacın yok. Tabelan ekrandaki tek şey.",
        "q12": "Neden başka bir ad tabelası uygulaması kullanmıyorum?",
        "a12": "Çoğu ad tabelası uygulaması iki önemli şeyi gözden kaçırır: ekranı dim ve kilitlenir, ve parlaklığı maksimuma çıkarmazlar. PickUp Sign, bir ad gösterdiğin anda ekranı otomatik olarak açık tutar ve parlaklığı %100'e çıkarır. Ayarlarla uğraşmak yok, karşılama sırasında sürpriz ekran kapanması yok. Ve sıfır reklam. Sadece ad, tam ekran.",
        # Final CTA
        "final_cta_heading": "App Store ve Google Play'de ücretsiz. Hesap gerekmez.",
        # Footer
        "footer_airport_guides": "Havalimanı rehberleri",
        "footer_blog": "Blog",
        "footer_privacy": "Gizlilik politikası",
        # Mobile nav extras
        "skip_to_content": "İçeriğe geç",
    },

    # -------------------- DUTCH --------------------
    "nl": {
        "title": "Gratis luchthaven-naambord-app | iPhone en Android | PickUp Sign",
        "description": "Gratis app die de naam van een passagier op een volledig scherm toont. Maximale helderheid, scherm blijft aan, geen advertenties. iPhone, iPad en Android.",
        "og_title": "Gratis luchthaven-naambord-app | iPhone en Android | PickUp Sign",
        "og_description": "Gratis app die de naam van een passagier op een volledig scherm toont. Maximale helderheid, scherm blijft aan. iPhone, iPad en Android.",
        "twitter_description": "Gratis naambord-app voor je telefoon. Volledig scherm, maximale helderheid, geen reclame. iPhone, iPad en Android.",
        "nav_features": "Functies",
        "nav_colours": "Kleuren",
        "nav_faq": "FAQ",
        "hero_heading": "Hun naam. Jouw scherm.",
        "hero_sub": "Het eenvoudigste afhaalbord voor de luchthaven. Tik de naam in, toon hem groot. Scherm blijft aan, helderheid op maximaal. Geen reclame. Werkt offline.",
        "how_heading": "Drie stappen. Klaar.",
        "step1_title": "Open",
        "step1_desc": "Start PickUp Sign. Geen inloggen, geen instellen, geen toestemmingen.",
        "step2_title": "Typ",
        "step2_desc": "Typ de naam. Slimme regelafbreking voor elke lengte.",
        "step3_title": "Toon",
        "step3_desc": "Volledig scherm. Helderheid op maximaal. Scherm blijft aan.",
        "features_heading_a": "Voor één taak gebouwd.",
        "features_heading_b": "Doet hem perfect.",
        "f1_title": "Scherm blijft aan",
        "f1_desc": "Het scherm dimt of vergrendelt nooit zolang er een naam te zien is. De meeste bord-apps vergeten dat. Wij niet.",
        "f2_title": "Maximale helderheid",
        "f2_desc": "Verhoogt automatisch de helderheid naar 100% zodra je een naam toont. Andere apps doen dat niet. Je bord blijft leesbaar in elk licht.",
        "f3_title": "Slimme regelafbreking",
        "f3_desc": "Namen schalen om het scherm te vullen. Lange namen worden automatisch afgebroken voor maximale leesbaarheid.",
        "f4_title": "Werkt offline",
        "f4_desc": "Geen internet nodig. Nooit. Werkt in vliegtuigmodus, ondergronds, overal.",
        "f5_title": "22 premium kleuren",
        "f5_desc": "Kies uit 22 zorgvuldig samengestelde achtergrondkleuren, geschikt voor elk merk, elke stemming of gelegenheid.",
        "f6_title": "Geen reclame. Nooit.",
        "f6_desc": "Geen banners, geen pop-ups, geen onderbrekingen. Je bord is het enige op het scherm. Precies zoals het hoort.",
        "colours_heading": "Maak het van jou.",
        "colours_desc": "Zwart en wit zijn gratis. Ontgrendel alle 22 kleuren met de kleur-upgrade voor slechts US$0.99/year.",
        "usecases_heading": "Niet alleen luchthavens.",
        "uc1_title": "Luchthaven-afhalingen",
        "uc1_desc": "Sta in de aankomsthal met de naam groot op je scherm. Helder, fel, niet te missen.",
        "uc2_title": "Chauffeur en limousine",
        "uc2_desc": "Professionele chauffeurs: geen kartonnen borden meer. Een net digitaal scherm straalt premium service uit.",
        "uc3_title": "Hotelreceptie",
        "uc3_desc": "Begroet VIP-gasten bij naam met een tablet op de receptie. Persoonlijke aandacht, nul moeite.",
        "uc4_title": "Evenementen",
        "uc4_desc": "Conferenties, bruiloften, ontmoetingsplekken. Houd een naam of boodschap op die iedereen kan lezen.",
        "uc5_title": "Eerste ontmoeting",
        "uc5_desc": "Ontmoet je iemand voor het eerst? Toon je naam zodat ze je vinden.",
        "testimonials_heading": "Wat mensen zeggen.",
        "t1_text": "Vroeger schreef ik namen op karton als een dier. Die tijden zijn voorbij.",
        "t1_role": "Privéchauffeur",
        "t2_text": "Mijn therapeut zei dat ik mijn leven simpeler moest maken. Dit was de enige app die dat ook echt voor elkaar kreeg",
        "t2_role": "Hotelconciërge",
        "t3_text": "Ik hield mijn telefoon omhoog en ze liepen gewoon.. recht op me af. Geen gezoek, geen ongemakkelijk oogcontact met vreemden. Ik moest bijna huilen",
        "t3_role": "Luchthavenchauffeur",
        "t4_text": "Het is een zwart scherm met een naam erop. En op de een of andere manier de beste app op mijn telefoon.",
        "t4_role": "Directieassistent",
        "t5_text": "vijf sterren. toont een naam. de naam is groot. ik weet niet wat jullie nog meer willen",
        "t5_role": "Rideshare-chauffeur",
        "t6_text": "Kan niet geloven dat dit een app moest worden. Kan ook niet geloven dat niemand dit eerder gemaakt heeft??",
        "t6_role": "Reisplanner",
        "t7_text": "Doet één ding. Doet het perfect. Als alles in mijn leven zo zou werken",
        "t7_role": "Chauffeur",
        "faq_heading": "FAQ",
        "q1": "Hoe werkt PickUp Sign?",
        "a1": "Open de app, typ een naam en tik op Tonen. Je telefoon wordt een schermvullend bord met de naam zo groot mogelijk weergegeven. Het scherm blijft aan en de helderheid wordt automatisch op maximaal gezet.",
        "q2": "Werkt het offline?",
        "a2": "Ja. PickUp Sign werkt volledig offline. Geen internetverbinding nodig. Alles draait lokaal op je apparaat.",
        "q3": "Blijft mijn scherm aan?",
        "a3": "Ja. Zolang er een naam wordt getoond blijft het scherm aan en staat de helderheid op maximaal. Je hoeft niet op het scherm te tikken om het wakker te houden.",
        "q4": "Hoe verander ik de achtergrondkleur?",
        "a4": "Tik op het kleurkiezericoon onderaan het scherm. Zwart en wit zijn gratis. Ontgrendel alle 22 kleuren met de kleur-upgrade voor US$0.99/year.",
        "q5": "Welke talen worden ondersteund?",
        "a5": "PickUp Sign ondersteunt 12 talen, waaronder Engels, Spaans, Frans, Duits, Italiaans, Portugees, Japans, Koreaans, Chinees (Vereenvoudigd en Traditioneel), Arabisch en Hindi. De slimme regelafbreking werkt met alle ondersteunde schriften.",
        "q6": "Is PickUp Sign gratis?",
        "a6": "Ja. De kernfuncties (naam typen, volledig scherm, scherm blijft aan en maximale helderheid) zijn volledig gratis. De optionele kleur-upgrade (US$0.99/year) ontgrendelt 22 premium achtergrondkleuren.",
        "q7": "Hoe herstel ik mijn aankoop?",
        "a7": "Open de app, tik op het kleurkiezericoon en daarna op \"Aankopen herstellen\". Je aankoop wordt automatisch hersteld via je Apple ID of Google-account, afhankelijk van waar je hem oorspronkelijk hebt gekocht.",
        "q8": "Werkt het op de iPad?",
        "a8": "Ja. PickUp Sign werkt op de iPad en maakt volledig gebruik van het grotere scherm om namen nog groter en duidelijker te tonen.",
        "q9": "Is het beschikbaar op Android?",
        "a9": "Ja. PickUp Sign is beschikbaar voor Android. Installeer hem via Google Play.",
        "q10": "Verzamelt PickUp Sign mijn gegevens?",
        "a10": "Nee. PickUp Sign verzamelt absoluut geen persoonlijke gegevens. Namen worden alleen op je apparaat opgeslagen en nooit naar een server gestuurd. Geen analytics, geen tracking, geen reclame.",
        "q10_privacy_link": "Privacybeleid",
        "q11": "Zijn er advertenties?",
        "a11": "Nee. Er zijn geen advertenties in PickUp Sign en die komen er ook nooit. Als je op een luchthaven een bord omhoog houdt, is het laatste wat je nodig hebt een banner-advertentie die iemands naam verbergt. Je bord is het enige op het scherm.",
        "q12": "Waarom niet gewoon een andere naambord-app gebruiken?",
        "a12": "De meeste naambord-apps missen twee cruciale dingen: ze laten je scherm dimmen en vergrendelen terwijl je het omhoog houdt, en ze zetten de helderheid niet op maximaal. PickUp Sign houdt het scherm automatisch wakker en draait de helderheid op 100% zodra je een naam toont. Geen gepruts met instellingen, geen schermvergrendeling midden in een afhaling. En nul advertenties.",
        "final_cta_heading": "Gratis in de App Store en Google Play. Geen account nodig.",
        "footer_airport_guides": "Luchthavengidsen",
        "footer_blog": "Blog",
        "footer_privacy": "Privacybeleid",
        "skip_to_content": "Naar inhoud",
    },

    # -------------------- POLISH --------------------
    "pl": {
        "title": "Darmowa aplikacja tabliczki lotniskowej | iPhone i Android | PickUp Sign",
        "description": "Darmowa aplikacja, która pokazuje imię pasażera na pełnym ekranie. Maksymalna jasność, ekran nie gaśnie, bez reklam. iPhone, iPad i Android.",
        "og_title": "Darmowa aplikacja tabliczki lotniskowej | iPhone i Android | PickUp Sign",
        "og_description": "Darmowa aplikacja, która pokazuje imię pasażera na pełnym ekranie. Maksymalna jasność, ekran nie gaśnie. iPhone, iPad i Android.",
        "twitter_description": "Darmowa aplikacja tabliczki na telefon. Pełny ekran, maksymalna jasność, bez reklam. iPhone, iPad i Android.",
        "nav_features": "Funkcje",
        "nav_colours": "Kolory",
        "nav_faq": "FAQ",
        "hero_heading": "Ich imię. Twój ekran.",
        "hero_sub": "Najprostsza tabliczka odbiorcza na lotnisko. Wpisz imię, pokaż je dużymi literami. Ekran zostaje włączony, jasność na maksimum. Bez reklam. Działa offline.",
        "how_heading": "Trzy kroki. To wszystko.",
        "step1_title": "Otwórz",
        "step1_desc": "Uruchom PickUp Sign. Bez logowania, bez konfiguracji, bez uprawnień.",
        "step2_title": "Wpisz",
        "step2_desc": "Wpisz imię. Inteligentne zawijanie dla każdej długości.",
        "step3_title": "Pokaż",
        "step3_desc": "Pełny ekran. Jasność na maksimum. Ekran zostaje włączony.",
        "features_heading_a": "Stworzona do jednego zadania.",
        "features_heading_b": "Wykonuje je perfekcyjnie.",
        "f1_title": "Ekran zostaje włączony",
        "f1_desc": "Ekran nigdy nie przygasa ani się nie blokuje, gdy wyświetlane jest imię. Większość aplikacji o tym zapomina. My nie.",
        "f2_title": "Maksymalna jasność",
        "f2_desc": "Automatycznie zwiększa jasność do 100% w momencie wyświetlenia imienia. Inne aplikacje tego nie robią. Twoja tabliczka pozostaje widoczna w każdym świetle.",
        "f3_title": "Inteligentne zawijanie",
        "f3_desc": "Imiona skalują się, aby wypełnić ekran. Długie imiona są automatycznie zawijane dla maksymalnej czytelności.",
        "f4_title": "Działa offline",
        "f4_desc": "Internet niepotrzebny. Nigdy. Działa w trybie samolotowym, pod ziemią, wszędzie.",
        "f5_title": "22 kolory premium",
        "f5_desc": "Wybierz spośród 22 starannie dobranych kolorów tła, pasujących do każdej marki, nastroju czy okazji.",
        "f6_title": "Bez reklam. Nigdy.",
        "f6_desc": "Bez banerów, bez wyskakujących okienek, bez przerw. Twoja tabliczka to jedyne, co widać na ekranie. Tak jak powinno być.",
        "colours_heading": "Spraw, by była twoja.",
        "colours_desc": "Czarny i biały są za darmo. Odblokuj wszystkie 22 kolory dzięki rozszerzeniu kolorów za jedyne US$0.99/year.",
        "usecases_heading": "Nie tylko lotniska.",
        "uc1_title": "Odbiór na lotnisku",
        "uc1_desc": "Stań w hali przylotów z imieniem dużymi literami na ekranie. Jasne, wyraźne, nie do przeoczenia.",
        "uc2_title": "Szofer i limuzyna",
        "uc2_desc": "Profesjonalni kierowcy: koniec z kartonowymi tabliczkami. Czysty cyfrowy ekran krzyczy: usługa premium.",
        "uc3_title": "Recepcja hotelowa",
        "uc3_desc": "Witaj gości VIP po imieniu, używając tabletu w recepcji. Osobisty akcent, zero wysiłku.",
        "uc4_title": "Wydarzenia",
        "uc4_desc": "Konferencje, wesela, spotkania w tłumie. Trzymaj imię lub wiadomość, którą każdy może odczytać.",
        "uc5_title": "Pierwsze spotkanie",
        "uc5_desc": "Spotykasz kogoś pierwszy raz? Pokaż swoje imię, żeby cię znaleźli.",
        "testimonials_heading": "Co mówią ludzie.",
        "t1_text": "Wcześniej pisałem imiona na kartonie jak dzikus. Te dni już minęły.",
        "t1_role": "Prywatny kierowca",
        "t2_text": "Mój terapeuta powiedział, żebym uprościł sobie życie. To była jedyna aplikacja, której się to naprawdę udało",
        "t2_role": "Konsjerż hotelowy",
        "t3_text": "Podniosłem telefon, a oni po prostu.. podeszli prosto do mnie. Bez szukania, bez niezręcznego kontaktu wzrokowego z obcymi. Prawie się popłakałem",
        "t3_role": "Kierowca lotniskowy",
        "t4_text": "To czarny ekran z imieniem na nim. I jakimś cudem najlepsza aplikacja w moim telefonie.",
        "t4_role": "Asystentka dyrektora",
        "t5_text": "pięć gwiazdek. pokazuje imię. imię jest duże. nie wiem czego jeszcze chcecie",
        "t5_role": "Kierowca rideshare",
        "t6_text": "Nie mogę uwierzyć, że to musiało być aplikacją. Nie mogę też uwierzyć, że nikt tego wcześniej nie zrobił??",
        "t6_role": "Koordynator podróży",
        "t7_text": "Robi jedną rzecz. Robi ją perfekcyjnie. Gdyby tylko wszystko w moim życiu tak działało",
        "t7_role": "Szofer",
        "faq_heading": "FAQ",
        "q1": "Jak działa PickUp Sign?",
        "a1": "Otwórz aplikację, wpisz imię i dotknij Pokaż. Twój telefon zamienia się w pełnoekranową tabliczkę z imieniem tak dużym, jak to możliwe. Ekran zostaje włączony, a jasność jest automatycznie ustawiana na maksimum.",
        "q2": "Czy działa offline?",
        "a2": "Tak. PickUp Sign działa całkowicie offline. Połączenie z internetem nie jest wymagane. Wszystko działa lokalnie na twoim urządzeniu.",
        "q3": "Czy mój ekran zostaje włączony?",
        "a3": "Tak. Podczas wyświetlania imienia ekran pozostaje włączony, a jasność ustawiona jest na maksimum. Nie musisz dotykać ekranu, żeby utrzymać go w stanie aktywności.",
        "q4": "Jak zmienić kolor tła?",
        "a4": "Dotknij ikony wyboru koloru u dołu ekranu. Czarny i biały są za darmo. Odblokuj wszystkie 22 kolory dzięki rozszerzeniu kolorów za US$0.99/year.",
        "q5": "Jakie języki są obsługiwane?",
        "a5": "PickUp Sign obsługuje 12 języków, w tym angielski, hiszpański, francuski, niemiecki, włoski, portugalski, japoński, koreański, chiński (uproszczony i tradycyjny), arabski i hindi. Inteligentne zawijanie działa ze wszystkimi obsługiwanymi systemami pisma.",
        "q6": "Czy PickUp Sign jest darmowy?",
        "a6": "Tak. Główne funkcje (wpisywanie imienia, pełny ekran, ekran zostaje włączony i maksymalna jasność) są całkowicie darmowe. Opcjonalne rozszerzenie kolorów (US$0.99/year) odblokowuje 22 kolory tła premium.",
        "q7": "Jak przywrócić zakup?",
        "a7": "Otwórz aplikację, dotknij ikony wyboru koloru, a następnie \"Przywróć zakupy\". Twój zakup zostanie automatycznie przywrócony przez Apple ID lub konto Google, zależnie od tego, gdzie pierwotnie został dokonany.",
        "q8": "Czy działa na iPadzie?",
        "a8": "Tak. PickUp Sign działa na iPadzie i w pełni wykorzystuje większy ekran, by wyświetlać imiona jeszcze większe i bardziej widoczne.",
        "q9": "Czy jest dostępny na Androida?",
        "a9": "Tak. PickUp Sign jest dostępny na Androida. Zainstaluj go z Google Play.",
        "q10": "Czy PickUp Sign zbiera moje dane?",
        "a10": "Nie. PickUp Sign nie zbiera absolutnie żadnych danych osobowych. Imiona są zapisywane tylko na twoim urządzeniu i nigdy nie są wysyłane na żaden serwer. Bez analityki, bez śledzenia, bez reklam.",
        "q10_privacy_link": "Polityka prywatności",
        "q11": "Czy są reklamy?",
        "a11": "Nie. W PickUp Sign nie ma reklam i nigdy nie będzie. Kiedy trzymasz tabliczkę na lotnisku, ostatnie czego potrzebujesz to baner reklamowy zasłaniający czyjeś imię. Twoja tabliczka to jedyne, co widać na ekranie.",
        "q12": "Czemu nie użyć innej aplikacji do tabliczek z imionami?",
        "a12": "Większość aplikacji pomija dwie kluczowe rzeczy: pozwalają ekranowi przygasać i blokować się, gdy trzymasz go w górze, i nie ustawiają jasności na maksimum. PickUp Sign automatycznie utrzymuje ekran włączony i podkręca jasność na 100% w momencie wyświetlenia imienia. Bez bawienia się ustawieniami, bez niespodziewanych zablokowań ekranu w środku odbioru. I zero reklam.",
        "final_cta_heading": "Za darmo w App Store i Google Play. Bez konta.",
        "footer_airport_guides": "Przewodniki lotniskowe",
        "footer_blog": "Blog",
        "footer_privacy": "Polityka prywatności",
        "skip_to_content": "Przejdź do treści",
    },

    # -------------------- GREEK --------------------
    "el": {
        "title": "Δωρεάν εφαρμογή πινακίδας παραλαβής αεροδρομίου | iPhone και Android | PickUp Sign",
        "description": "Δωρεάν εφαρμογή που εμφανίζει το όνομα του επιβάτη σε πλήρη οθόνη. Μέγιστη φωτεινότητα, η οθόνη παραμένει αναμμένη, χωρίς διαφημίσεις. iPhone, iPad και Android.",
        "og_title": "Δωρεάν εφαρμογή πινακίδας παραλαβής αεροδρομίου | iPhone και Android | PickUp Sign",
        "og_description": "Δωρεάν εφαρμογή που εμφανίζει το όνομα του επιβάτη σε πλήρη οθόνη. Μέγιστη φωτεινότητα, η οθόνη παραμένει αναμμένη. iPhone, iPad και Android.",
        "twitter_description": "Δωρεάν εφαρμογή πινακίδας για το κινητό σου. Πλήρης οθόνη, μέγιστη φωτεινότητα, χωρίς διαφημίσεις. iPhone, iPad και Android.",
        "nav_features": "Χαρακτηριστικά",
        "nav_colours": "Χρώματα",
        "nav_faq": "Συχνές ερωτήσεις",
        "hero_heading": "Το όνομά τους. Η οθόνη σου.",
        "hero_sub": "Η πιο απλή πινακίδα παραλαβής για το αεροδρόμιο. Πληκτρολόγησε το όνομα, εμφάνισέ το μεγάλο. Η οθόνη παραμένει αναμμένη, φωτεινότητα στο μέγιστο. Χωρίς διαφημίσεις. Λειτουργεί εκτός σύνδεσης.",
        "how_heading": "Τρία βήματα. Αυτό είναι.",
        "step1_title": "Άνοιξε",
        "step1_desc": "Άνοιξε την PickUp Sign. Χωρίς σύνδεση, χωρίς ρύθμιση, χωρίς άδειες.",
        "step2_title": "Πληκτρολόγησε",
        "step2_desc": "Πληκτρολόγησε το όνομα. Έξυπνη αναδίπλωση γραμμής για κάθε μήκος.",
        "step3_title": "Εμφάνισε",
        "step3_desc": "Προβολή πλήρους οθόνης. Φωτεινότητα στο μέγιστο. Η οθόνη παραμένει αναμμένη.",
        "features_heading_a": "Φτιαγμένη για μία δουλειά.",
        "features_heading_b": "Την κάνει τέλεια.",
        "f1_title": "Η οθόνη παραμένει αναμμένη",
        "f1_desc": "Η οθόνη ποτέ δεν χαμηλώνει ούτε κλειδώνει όσο εμφανίζεται ένα όνομα. Οι περισσότερες εφαρμογές το ξεχνούν. Εμείς όχι.",
        "f2_title": "Μέγιστη φωτεινότητα",
        "f2_desc": "Αυξάνει αυτόματα τη φωτεινότητα στο 100% τη στιγμή που εμφανίζεις ένα όνομα. Άλλες εφαρμογές δεν το κάνουν. Η πινακίδα σου παραμένει ευανάγνωστη σε κάθε φωτισμό.",
        "f3_title": "Έξυπνη αναδίπλωση",
        "f3_desc": "Τα ονόματα μεγαλώνουν για να γεμίσουν την οθόνη. Τα μεγάλα ονόματα αναδιπλώνονται αυτόματα για μέγιστη αναγνωσιμότητα.",
        "f4_title": "Λειτουργεί εκτός σύνδεσης",
        "f4_desc": "Δεν χρειάζεται ίντερνετ. Ποτέ. Λειτουργεί σε λειτουργία πτήσης, υπόγεια, παντού.",
        "f5_title": "22 premium χρώματα",
        "f5_desc": "Επίλεξε ανάμεσα σε 22 προσεκτικά επιλεγμένα χρώματα φόντου, που ταιριάζουν με κάθε επωνυμία, διάθεση ή περίσταση.",
        "f6_title": "Χωρίς διαφημίσεις. Ποτέ.",
        "f6_desc": "Χωρίς banners, χωρίς αναδυόμενα παράθυρα, χωρίς διακοπές. Η πινακίδα σου είναι το μόνο πράγμα στην οθόνη. Όπως θα έπρεπε.",
        "colours_heading": "Κάνε την δική σου.",
        "colours_desc": "Το μαύρο και το λευκό είναι δωρεάν. Ξεκλείδωσε και τα 22 χρώματα με την αναβάθμιση χρωμάτων για μόλις US$0.99/year.",
        "usecases_heading": "Όχι μόνο αεροδρόμια.",
        "uc1_title": "Παραλαβές αεροδρομίου",
        "uc1_desc": "Στάσου στις αφίξεις με το όνομα μεγάλο στην οθόνη σου. Καθαρό, φωτεινό, δεν χάνεται.",
        "uc2_title": "Σοφέρ και λιμουζίνα",
        "uc2_desc": "Επαγγελματίες οδηγοί: τέλος στις χάρτινες πινακίδες. Μια καθαρή ψηφιακή εμφάνιση φωνάζει υπηρεσία premium.",
        "uc3_title": "Ρεσεψιόν ξενοδοχείου",
        "uc3_desc": "Υποδέξου VIP επισκέπτες με το όνομά τους χρησιμοποιώντας ένα tablet στη ρεσεψιόν. Προσωπική πινελιά, μηδέν κόπος.",
        "uc4_title": "Εκδηλώσεις",
        "uc4_desc": "Συνέδρια, γάμοι, πολυσύχναστες συναντήσεις. Κράτησε ψηλά ένα όνομα ή μήνυμα που μπορούν όλοι να διαβάσουν.",
        "uc5_title": "Πρώτη συνάντηση",
        "uc5_desc": "Συναντάς κάποιον για πρώτη φορά; Εμφάνισε το όνομά σου για να σε βρουν.",
        "testimonials_heading": "Τι λένε οι άλλοι.",
        "t1_text": "Παλιά έγραφα ονόματα σε χαρτόνι σαν ζώο. Αυτές οι μέρες τελείωσαν.",
        "t1_role": "Ιδιωτικός οδηγός",
        "t2_text": "Ο θεραπευτής μου είπε να απλοποιήσω τη ζωή μου. Ήταν η μόνη εφαρμογή που το πέτυχε πραγματικά",
        "t2_role": "Concierge ξενοδοχείου",
        "t3_text": "Σήκωσα το τηλέφωνο και απλά.. ήρθαν κατευθείαν προς εμένα. Χωρίς ψάξιμο, χωρίς αμήχανο βλέμμα με αγνώστους. Παραλίγο να κλάψω",
        "t3_role": "Οδηγός αεροδρομίου",
        "t4_text": "Είναι μια μαύρη οθόνη με ένα όνομα. Και κάπως είναι η καλύτερη εφαρμογή στο κινητό μου.",
        "t4_role": "Εκτελεστική βοηθός",
        "t5_text": "πέντε αστέρια. δείχνει ένα όνομα. το όνομα είναι μεγάλο. δεν ξέρω τι άλλο θέλετε",
        "t5_role": "Οδηγός rideshare",
        "t6_text": "Δεν μπορώ να πιστέψω ότι αυτό έπρεπε να γίνει εφαρμογή. Δεν μπορώ να πιστέψω και ότι κανείς δεν το έκανε νωρίτερα??",
        "t6_role": "Συντονίστρια ταξιδιών",
        "t7_text": "Κάνει ένα πράγμα. Το κάνει τέλεια. Μακάρι τα πάντα στη ζωή μου να δούλευαν έτσι",
        "t7_role": "Σοφέρ",
        "faq_heading": "Συχνές ερωτήσεις",
        "q1": "Πώς λειτουργεί η PickUp Sign;",
        "a1": "Άνοιξε την εφαρμογή, πληκτρολόγησε ένα όνομα και πάτησε Εμφάνιση. Το τηλέφωνό σου γίνεται μια πινακίδα πλήρους οθόνης με το όνομα όσο πιο μεγάλο γίνεται. Η οθόνη παραμένει αναμμένη και η φωτεινότητα ρυθμίζεται αυτόματα στο μέγιστο.",
        "q2": "Λειτουργεί εκτός σύνδεσης;",
        "a2": "Ναι. Η PickUp Sign λειτουργεί πλήρως εκτός σύνδεσης. Δεν απαιτείται σύνδεση στο διαδίκτυο. Όλα τρέχουν τοπικά στη συσκευή σου.",
        "q3": "Θα παραμείνει η οθόνη μου αναμμένη;",
        "a3": "Ναι. Όσο εμφανίζεται ένα όνομα, η οθόνη παραμένει αναμμένη και η φωτεινότητα ρυθμίζεται στο μέγιστο. Δεν χρειάζεται να αγγίξεις την οθόνη για να μείνει ξύπνια.",
        "q4": "Πώς αλλάζω το χρώμα φόντου;",
        "a4": "Πάτησε το εικονίδιο επιλογέα χρώματος στο κάτω μέρος της οθόνης. Το μαύρο και το λευκό είναι δωρεάν. Ξεκλείδωσε και τα 22 χρώματα με την αναβάθμιση χρωμάτων για US$0.99/year.",
        "q5": "Ποιες γλώσσες υποστηρίζονται;",
        "a5": "Η PickUp Sign υποστηρίζει 12 γλώσσες, συμπεριλαμβανομένων αγγλικών, ισπανικών, γαλλικών, γερμανικών, ιταλικών, πορτογαλικών, ιαπωνικών, κορεατικών, κινεζικών (απλοποιημένα και παραδοσιακά), αραβικών και χίντι. Η έξυπνη αναδίπλωση λειτουργεί με όλα τα υποστηριζόμενα συστήματα γραφής.",
        "q6": "Είναι η PickUp Sign δωρεάν;",
        "a6": "Ναι. Οι βασικές λειτουργίες (πληκτρολόγηση ονόματος, πλήρης οθόνη, η οθόνη παραμένει αναμμένη και μέγιστη φωτεινότητα) είναι εντελώς δωρεάν. Η προαιρετική αναβάθμιση χρωμάτων (US$0.99/year) ξεκλειδώνει 22 premium χρώματα φόντου.",
        "q7": "Πώς επαναφέρω την αγορά μου;",
        "a7": "Άνοιξε την εφαρμογή, πάτησε το εικονίδιο επιλογέα χρώματος και μετά \"Επαναφορά αγορών\". Η αγορά σου θα επαναφερθεί αυτόματα μέσω του Apple ID ή του λογαριασμού Google, ανάλογα με το πού την έκανες αρχικά.",
        "q8": "Λειτουργεί σε iPad;",
        "a8": "Ναι. Η PickUp Sign λειτουργεί σε iPad και αξιοποιεί πλήρως τη μεγαλύτερη οθόνη για να εμφανίζει τα ονόματα ακόμα μεγαλύτερα και πιο ευδιάκριτα.",
        "q9": "Είναι διαθέσιμη σε Android;",
        "a9": "Ναι. Η PickUp Sign είναι διαθέσιμη σε Android. Εγκατάστησέ την από το Google Play.",
        "q10": "Συλλέγει η PickUp Sign τα δεδομένα μου;",
        "a10": "Όχι. Η PickUp Sign δεν συλλέγει απολύτως κανένα προσωπικό δεδομένο. Τα ονόματα αποθηκεύονται μόνο στη συσκευή σου και δεν αποστέλλονται ποτέ σε κανέναν διακομιστή. Χωρίς αναλυτικά, χωρίς παρακολούθηση, χωρίς διαφημίσεις.",
        "q10_privacy_link": "Πολιτική απορρήτου",
        "q11": "Υπάρχουν διαφημίσεις;",
        "a11": "Όχι. Δεν υπάρχουν διαφημίσεις στην PickUp Sign και δεν θα υπάρξουν ποτέ. Όταν κρατάς μια πινακίδα σε αεροδρόμιο, το τελευταίο που χρειάζεσαι είναι ένα banner που να καλύπτει το όνομα κάποιου. Η πινακίδα σου είναι το μόνο πράγμα στην οθόνη.",
        "q12": "Γιατί όχι μια άλλη εφαρμογή πινακίδας ονόματος;",
        "a12": "Οι περισσότερες εφαρμογές παραβλέπουν δύο κρίσιμα πράγματα: αφήνουν την οθόνη να χαμηλώνει και να κλειδώνει ενώ την κρατάς ψηλά, και δεν μεγιστοποιούν τη φωτεινότητα. Η PickUp Sign κρατά αυτόματα την οθόνη ξύπνια και ανεβάζει τη φωτεινότητα στο 100% τη στιγμή που εμφανίζεις ένα όνομα. Χωρίς να παίζεις με ρυθμίσεις, χωρίς εκπλήξεις κλειδώματος στη μέση μιας παραλαβής. Και μηδέν διαφημίσεις.",
        "final_cta_heading": "Δωρεάν στο App Store και στο Google Play. Χωρίς λογαριασμό.",
        "footer_airport_guides": "Οδηγοί αεροδρομίων",
        "footer_blog": "Blog",
        "footer_privacy": "Πολιτική απορρήτου",
        "skip_to_content": "Μετάβαση στο περιεχόμενο",
    },

    # -------------------- CZECH --------------------
    "cs": {
        "title": "Bezplatná aplikace pro vyzvedávací cedulku na letišti | iPhone a Android | PickUp Sign",
        "description": "Bezplatná aplikace, která zobrazí jméno cestujícího na celou obrazovku. Maximální jas, obrazovka nezhasne, bez reklam. iPhone, iPad a Android.",
        "og_title": "Bezplatná aplikace pro vyzvedávací cedulku na letišti | iPhone a Android | PickUp Sign",
        "og_description": "Bezplatná aplikace, která zobrazí jméno cestujícího na celou obrazovku. Maximální jas, obrazovka nezhasne. iPhone, iPad a Android.",
        "twitter_description": "Bezplatná aplikace cedulky pro tvůj telefon. Celá obrazovka, maximální jas, žádné reklamy. iPhone, iPad a Android.",
        "nav_features": "Funkce",
        "nav_colours": "Barvy",
        "nav_faq": "Časté dotazy",
        "hero_heading": "Jejich jméno. Tvoje obrazovka.",
        "hero_sub": "Nejjednodušší vyzvedávací cedulka pro letiště. Napiš jméno, ukaž ho velkými písmeny. Obrazovka zůstane svítit, jas na maximum. Bez reklam. Funguje offline.",
        "how_heading": "Tři kroky. To je vše.",
        "step1_title": "Otevři",
        "step1_desc": "Spusť PickUp Sign. Bez přihlášení, bez nastavení, bez oprávnění.",
        "step2_title": "Napiš",
        "step2_desc": "Napiš jméno. Chytré zalamování pro každou délku.",
        "step3_title": "Ukaž",
        "step3_desc": "Zobrazení na celou obrazovku. Jas na maximum. Obrazovka zůstane svítit.",
        "features_heading_a": "Postavená pro jeden úkol.",
        "features_heading_b": "Plní ho dokonale.",
        "f1_title": "Obrazovka zůstane svítit",
        "f1_desc": "Obrazovka nikdy nezeslábne ani se nezamkne, dokud je zobrazeno jméno. Většina aplikací na to zapomíná. My ne.",
        "f2_title": "Maximální jas",
        "f2_desc": "Automaticky zvýší jas na 100 % ve chvíli, kdy zobrazíš jméno. Jiné aplikace to nedělají. Tvoje cedulka zůstane čitelná v každém světle.",
        "f3_title": "Chytré zalamování",
        "f3_desc": "Jména se škálují, aby vyplnila obrazovku. Dlouhá jména se automaticky zalamují pro maximální čitelnost.",
        "f4_title": "Funguje offline",
        "f4_desc": "Bez internetu. Nikdy ho nepotřebuje. Funguje v letovém režimu, pod zemí, všude.",
        "f5_title": "22 prémiových barev",
        "f5_desc": "Vyber si z 22 pečlivě sestavených barev pozadí, vhodných pro každou značku, náladu nebo příležitost.",
        "f6_title": "Bez reklam. Nikdy.",
        "f6_desc": "Žádné bannery, žádná vyskakovací okna, žádné přerušování. Tvoje cedulka je jediná věc na obrazovce. Přesně jak má být.",
        "colours_heading": "Udělej si ji svou.",
        "colours_desc": "Černá a bílá jsou zdarma. Odemkni všech 22 barev pomocí barevného upgrade za pouhých US$0.99/year.",
        "usecases_heading": "Nejen letiště.",
        "uc1_title": "Vyzvedávání na letišti",
        "uc1_desc": "Stůj v příletové hale se jménem velkými písmeny na obrazovce. Jasné, zřetelné, nepřehlédnutelné.",
        "uc2_title": "Šofér a limuzína",
        "uc2_desc": "Profesionální řidiči: konec papírovým cedulkám. Čistý digitální displej křičí prémiový servis.",
        "uc3_title": "Hotelová recepce",
        "uc3_desc": "Přivítej VIP hosty jménem pomocí tabletu na recepci. Osobní přístup, nulová námaha.",
        "uc4_title": "Akce",
        "uc4_desc": "Konference, svatby, plné setkání. Drž nahoře jméno nebo zprávu, kterou každý přečte.",
        "uc5_title": "První setkání",
        "uc5_desc": "Potkáváš někoho poprvé? Ukaž své jméno, aby tě našli.",
        "testimonials_heading": "Co lidé říkají.",
        "t1_text": "Dřív jsem psal jména na karton jako zvíře. Ty časy už jsou pryč.",
        "t1_role": "Soukromý řidič",
        "t2_text": "Můj terapeut říkal, ať si zjednoduším život. Tohle byla jediná aplikace, která to opravdu dokázala",
        "t2_role": "Hotelový concierge",
        "t3_text": "Zvedl jsem telefon a oni jenom.. šli rovnou ke mně. Žádné hledání, žádný trapný oční kontakt s cizími. Skoro jsem se rozbrečel",
        "t3_role": "Letištní řidič",
        "t4_text": "Je to černá obrazovka se jménem. A nějak je to nejlepší aplikace v mém telefonu.",
        "t4_role": "Asistentka ředitele",
        "t5_text": "pět hvězd. ukazuje jméno. jméno je velké. nevím co víc chcete",
        "t5_role": "Řidič rideshare",
        "t6_text": "Nemůžu uvěřit, že tohle muselo být aplikací. Taky nemůžu uvěřit, že to nikdo neudělal dřív??",
        "t6_role": "Koordinátorka cestování",
        "t7_text": "Dělá jednu věc. Dělá ji dokonale. Kéž by takhle fungovalo všechno v mém životě",
        "t7_role": "Šofér",
        "faq_heading": "Časté dotazy",
        "q1": "Jak PickUp Sign funguje?",
        "a1": "Otevři aplikaci, napiš jméno a klepni na Zobrazit. Tvůj telefon se stane celoobrazovkovou cedulkou s tak velkým jménem, jak je to možné. Obrazovka zůstane svítit a jas se automaticky nastaví na maximum.",
        "q2": "Funguje offline?",
        "a2": "Ano. PickUp Sign funguje zcela offline. Není potřeba žádné internetové připojení. Vše běží lokálně na tvém zařízení.",
        "q3": "Zůstane moje obrazovka svítit?",
        "a3": "Ano. Po dobu zobrazení jména zůstane obrazovka svítit a jas bude na maximu. Nemusíš se obrazovky dotýkat, aby zůstala vzhůru.",
        "q4": "Jak změním barvu pozadí?",
        "a4": "Klepni na ikonu výběru barvy ve spodní části obrazovky. Černá a bílá jsou zdarma. Odemkni všech 22 barev pomocí barevného upgrade za US$0.99/year.",
        "q5": "Jaké jazyky jsou podporovány?",
        "a5": "PickUp Sign podporuje 12 jazyků, včetně angličtiny, španělštiny, francouzštiny, němčiny, italštiny, portugalštiny, japonštiny, korejštiny, čínštiny (zjednodušené a tradiční), arabštiny a hindštiny. Chytré zalamování funguje se všemi podporovanými písmovými systémy.",
        "q6": "Je PickUp Sign zdarma?",
        "a6": "Ano. Hlavní funkce (psaní jména, celá obrazovka, obrazovka zůstane svítit a maximální jas) jsou zcela zdarma. Volitelný barevný upgrade (US$0.99/year) odemkne 22 prémiových barev pozadí.",
        "q7": "Jak obnovím svůj nákup?",
        "a7": "Otevři aplikaci, klepni na ikonu výběru barvy a pak na \"Obnovit nákupy\". Tvůj nákup se automaticky obnoví přes tvé Apple ID nebo Google účet, podle toho, kde jsi nákup původně provedl.",
        "q8": "Funguje na iPadu?",
        "a8": "Ano. PickUp Sign funguje na iPadu a plně využívá větší obrazovku pro ještě větší a viditelnější zobrazení jmen.",
        "q9": "Je dostupný na Androidu?",
        "a9": "Ano. PickUp Sign je dostupný pro Android. Stáhni ho z Google Play.",
        "q10": "Sbírá PickUp Sign moje data?",
        "a10": "Ne. PickUp Sign nesbírá absolutně žádná osobní data. Jména se ukládají pouze na tvém zařízení a nikdy se neodesílají na žádný server. Bez analytiky, bez sledování, bez reklam.",
        "q10_privacy_link": "Zásady ochrany soukromí",
        "q11": "Jsou v aplikaci reklamy?",
        "a11": "Ne. V PickUp Sign nejsou žádné reklamy a nikdy nebudou. Když držíš cedulku na letišti, poslední věc, kterou potřebuješ, je banner zakrývající něčí jméno. Tvoje cedulka je jediná věc na obrazovce.",
        "q12": "Proč nepoužít jinou aplikaci na cedulky se jmény?",
        "a12": "Většina aplikací přehlíží dvě zásadní věci: nechají obrazovku zeslábnout a zamknout se, zatímco ji držíš nahoře, a nenastavují jas na maximum. PickUp Sign automaticky udržuje obrazovku vzhůru a vytočí jas na 100 % ve chvíli, kdy zobrazíš jméno. Žádné šťourání v nastavení, žádné překvapivé zamykání obrazovky uprostřed vyzvedávání. A nula reklam.",
        "final_cta_heading": "Zdarma v App Store a Google Play. Bez účtu.",
        "footer_airport_guides": "Průvodci po letištích",
        "footer_blog": "Blog",
        "footer_privacy": "Zásady ochrany soukromí",
        "skip_to_content": "Přejít na obsah",
    },

    # -------------------- DANISH --------------------
    "da": {
        "title": "Gratis lufthavnsafhentningsskilt-app | iPhone og Android | PickUp Sign",
        "description": "Gratis app der viser en passagers navn i fuld skærm. Maksimal lysstyrke, skærmen forbliver tændt, ingen reklamer. iPhone, iPad og Android.",
        "og_title": "Gratis lufthavnsafhentningsskilt-app | iPhone og Android | PickUp Sign",
        "og_description": "Gratis app der viser en passagers navn i fuld skærm. Maksimal lysstyrke, skærmen forbliver tændt. iPhone, iPad og Android.",
        "twitter_description": "Gratis skilt-app til din telefon. Fuld skærm, maksimal lysstyrke, ingen reklamer. iPhone, iPad og Android.",
        "nav_features": "Funktioner",
        "nav_colours": "Farver",
        "nav_faq": "FAQ",
        "hero_heading": "Deres navn. Din skærm.",
        "hero_sub": "Det enkleste afhentningsskilt til lufthavnen. Skriv navnet, vis det stort. Skærmen forbliver tændt, lysstyrke på maks. Ingen reklamer. Virker offline.",
        "how_heading": "Tre trin. Det var det.",
        "step1_title": "Åbn",
        "step1_desc": "Start PickUp Sign. Ingen login, ingen opsætning, ingen tilladelser.",
        "step2_title": "Skriv",
        "step2_desc": "Skriv navnet. Smart linjeombrydning til enhver længde.",
        "step3_title": "Vis",
        "step3_desc": "Visning i fuld skærm. Lysstyrke på maks. Skærmen forbliver tændt.",
        "features_heading_a": "Bygget til ét formål.",
        "features_heading_b": "Klarer det perfekt.",
        "f1_title": "Skærmen forbliver tændt",
        "f1_desc": "Skærmen dæmpes eller låses aldrig, mens et navn vises. De fleste skilt-apps glemmer det. Det gør vi ikke.",
        "f2_title": "Maksimal lysstyrke",
        "f2_desc": "Sætter automatisk lysstyrken op til 100 %, så snart du viser et navn. Andre apps gør det ikke. Dit skilt forbliver synligt i ethvert lys.",
        "f3_title": "Smart linjeombrydning",
        "f3_desc": "Navne skaleres for at udfylde skærmen. Lange navne ombrydes automatisk for maksimal læsbarhed.",
        "f4_title": "Virker offline",
        "f4_desc": "Intet internet kræves. Aldrig. Virker i flytilstand, under jorden, overalt.",
        "f5_title": "22 premium farver",
        "f5_desc": "Vælg blandt 22 omhyggeligt udvalgte baggrundsfarver, der passer til ethvert mærke, enhver stemning eller lejlighed.",
        "f6_title": "Ingen reklamer. Aldrig.",
        "f6_desc": "Ingen bannere, ingen pop op-vinduer, ingen afbrydelser. Dit skilt er det eneste på skærmen. Lige som det skal være.",
        "colours_heading": "Gør det til dit eget.",
        "colours_desc": "Sort og hvid er gratis. Lås alle 22 farver op med farveopgraderingen for kun US$0.99/year.",
        "usecases_heading": "Ikke kun lufthavne.",
        "uc1_title": "Lufthavnsafhentning",
        "uc1_desc": "Stå i ankomsthallen med navnet stort på din skærm. Klart, lyst, ikke til at overse.",
        "uc2_title": "Chauffør og limousine",
        "uc2_desc": "Professionelle chauffører: slut med papskilte. En ren digital skærm signalerer premium service.",
        "uc3_title": "Hotelreception",
        "uc3_desc": "Byd VIP-gæster velkommen ved navn med en tablet ved receptionen. Personligt præg, nul besvær.",
        "uc4_title": "Events",
        "uc4_desc": "Konferencer, bryllupper, fyldte mødesteder. Hold et navn eller en besked op, som alle kan læse.",
        "uc5_title": "Første møde",
        "uc5_desc": "Mødes du med nogen for første gang? Vis dit navn, så de kan finde dig.",
        "testimonials_heading": "Hvad folk siger.",
        "t1_text": "Jeg plejede at skrive navne på pap som et dyr. De dage er forbi.",
        "t1_role": "Privatchauffør",
        "t2_text": "Min terapeut sagde, jeg skulle gøre mit liv enklere. Det var den eneste app, der rent faktisk klarede det",
        "t2_role": "Hotelkoncierge",
        "t3_text": "Jeg holdt min telefon op, og de gik bare.. direkte hen til mig. Ingen søgen, ingen akavet øjenkontakt med fremmede. Jeg græd næsten",
        "t3_role": "Lufthavnschauffør",
        "t4_text": "Det er en sort skærm med et navn på. Og på en eller anden måde den bedste app på min telefon.",
        "t4_role": "Direktionsassistent",
        "t5_text": "fem stjerner. viser et navn. navnet er stort. ved ikke hvad I ellers vil",
        "t5_role": "Rideshare-chauffør",
        "t6_text": "Kan ikke tro, at det her skulle være en app. Kan heller ikke tro, at ingen har lavet det før??",
        "t6_role": "Rejsekoordinator",
        "t7_text": "Gør én ting. Gør den perfekt. Bare alt i mit liv virkede sådan",
        "t7_role": "Chauffør",
        "faq_heading": "FAQ",
        "q1": "Hvordan virker PickUp Sign?",
        "a1": "Åbn appen, skriv et navn og tryk på Vis. Din telefon bliver til et fuldskærms skilt med navnet så stort som muligt. Skærmen forbliver tændt, og lysstyrken sættes automatisk på maks.",
        "q2": "Virker det offline?",
        "a2": "Ja. PickUp Sign virker fuldt offline. Ingen internetforbindelse er påkrævet. Alt kører lokalt på din enhed.",
        "q3": "Forbliver min skærm tændt?",
        "a3": "Ja. Mens et navn vises, forbliver skærmen tændt, og lysstyrken er på maks. Du behøver ikke røre skærmen for at holde den vågen.",
        "q4": "Hvordan ændrer jeg baggrundsfarven?",
        "a4": "Tryk på farvevælger-ikonet i bunden af skærmen. Sort og hvid er gratis. Lås alle 22 farver op med farveopgraderingen for US$0.99/year.",
        "q5": "Hvilke sprog understøttes?",
        "a5": "PickUp Sign understøtter 12 sprog, herunder engelsk, spansk, fransk, tysk, italiensk, portugisisk, japansk, koreansk, kinesisk (forenklet og traditionel), arabisk og hindi. Den smarte linjeombrydning virker med alle understøttede skriftsystemer.",
        "q6": "Er PickUp Sign gratis?",
        "a6": "Ja. Kernefunktionerne (skrive navn, fuldskærmsvisning, skærmen forbliver tændt og maksimal lysstyrke) er helt gratis. Den valgfri farveopgradering (US$0.99/year) låser 22 premium baggrundsfarver op.",
        "q7": "Hvordan gendanner jeg mit køb?",
        "a7": "Åbn appen, tryk på farvevælger-ikonet og derefter på \"Gendan køb\". Dit køb gendannes automatisk via dit Apple ID eller din Google-konto, alt efter hvor du oprindeligt købte.",
        "q8": "Virker det på iPad?",
        "a8": "Ja. PickUp Sign virker på iPad og udnytter den større skærm fuldt ud til at vise navne endnu større og mere synligt.",
        "q9": "Findes det på Android?",
        "a9": "Ja. PickUp Sign er tilgængelig på Android. Installer den fra Google Play.",
        "q10": "Indsamler PickUp Sign mine data?",
        "a10": "Nej. PickUp Sign indsamler absolut ingen personlige data. Navne gemmes kun på din enhed og sendes aldrig til nogen server. Ingen analytics, ingen sporing, ingen reklamer.",
        "q10_privacy_link": "Privatlivspolitik",
        "q11": "Er der reklamer?",
        "a11": "Nej. Der er ingen reklamer i PickUp Sign, og det kommer der heller ikke. Når du holder et skilt op i en lufthavn, er det sidste, du har brug for, en banner-reklame, der dækker nogens navn. Dit skilt er det eneste på skærmen.",
        "q12": "Hvorfor ikke bare bruge en anden navneskilt-app?",
        "a12": "De fleste navneskilt-apps overser to afgørende ting: de lader din skærm dæmpe og låse, mens du holder den op, og de sætter ikke lysstyrken på maks. PickUp Sign holder automatisk skærmen vågen og skruer lysstyrken op til 100 %, så snart du viser et navn. Ingen pillen ved indstillinger, ingen overraskende skærmlås midt i en afhentning. Og nul reklamer.",
        "final_cta_heading": "Gratis i App Store og Google Play. Ingen konto påkrævet.",
        "footer_airport_guides": "Lufthavnsguider",
        "footer_blog": "Blog",
        "footer_privacy": "Privatlivspolitik",
        "skip_to_content": "Spring til indhold",
    },

    # -------------------- SWEDISH --------------------
    "sv": {
        "title": "Gratis app för flygplats-namnskylt | iPhone och Android | PickUp Sign",
        "description": "Gratis app som visar en passagerares namn i helskärm. Maximal ljusstyrka, skärmen förblir på, inga annonser. iPhone, iPad och Android.",
        "og_title": "Gratis app för flygplats-namnskylt | iPhone och Android | PickUp Sign",
        "og_description": "Gratis app som visar en passagerares namn i helskärm. Maximal ljusstyrka, skärmen förblir på. iPhone, iPad och Android.",
        "twitter_description": "Gratis namnskylt-app för din telefon. Helskärm, maximal ljusstyrka, inga annonser. iPhone, iPad och Android.",
        "nav_features": "Funktioner",
        "nav_colours": "Färger",
        "nav_faq": "FAQ",
        "hero_heading": "Deras namn. Din skärm.",
        "hero_sub": "Den enklaste upphämtningsskylten för flygplatsen. Skriv namnet, visa det stort. Skärmen förblir på, ljusstyrka på max. Inga annonser. Fungerar offline.",
        "how_heading": "Tre steg. Klart.",
        "step1_title": "Öppna",
        "step1_desc": "Starta PickUp Sign. Ingen inloggning, ingen installation, inga behörigheter.",
        "step2_title": "Skriv",
        "step2_desc": "Skriv namnet. Smart radbrytning för varje längd.",
        "step3_title": "Visa",
        "step3_desc": "Helskärmsvisning. Ljusstyrka på max. Skärmen förblir på.",
        "features_heading_a": "Byggd för en uppgift.",
        "features_heading_b": "Sköter den perfekt.",
        "f1_title": "Skärmen förblir på",
        "f1_desc": "Skärmen tonas aldrig ner eller låses medan ett namn visas. De flesta skylt-appar glömmer det. Inte vi.",
        "f2_title": "Maximal ljusstyrka",
        "f2_desc": "Höjer automatiskt ljusstyrkan till 100 % så fort du visar ett namn. Andra appar gör det inte. Din skylt syns i alla ljus.",
        "f3_title": "Smart radbrytning",
        "f3_desc": "Namn skalas för att fylla skärmen. Långa namn radbryts automatiskt för maximal läsbarhet.",
        "f4_title": "Fungerar offline",
        "f4_desc": "Inget internet behövs. Aldrig. Fungerar i flygplansläge, under jord, överallt.",
        "f5_title": "22 premiumfärger",
        "f5_desc": "Välj bland 22 noga utvalda bakgrundsfärger, som passar varje varumärke, sinnesstämning eller tillfälle.",
        "f6_title": "Inga annonser. Aldrig.",
        "f6_desc": "Inga banners, inga popup-fönster, inga avbrott. Din skylt är det enda på skärmen. Precis som det ska vara.",
        "colours_heading": "Gör den till din.",
        "colours_desc": "Svart och vitt är gratis. Lås upp alla 22 färger med färguppgraderingen för bara US$0.99/year.",
        "usecases_heading": "Inte bara flygplatser.",
        "uc1_title": "Flygplatsupphämtning",
        "uc1_desc": "Stå i ankomsthallen med namnet stort på din skärm. Tydligt, ljust, går inte att missa.",
        "uc2_title": "Chaufför och limousine",
        "uc2_desc": "Professionella förare: slut på papperskyltar. En ren digital display signalerar premiumservice.",
        "uc3_title": "Hotellreception",
        "uc3_desc": "Hälsa VIP-gäster vid namn med en surfplatta i receptionen. Personlig touch, noll besvär.",
        "uc4_title": "Evenemang",
        "uc4_desc": "Konferenser, bröllop, fullsatta möten. Håll upp ett namn eller meddelande som alla kan läsa.",
        "uc5_title": "Första mötet",
        "uc5_desc": "Träffas du med någon för första gången? Visa ditt namn så de hittar dig.",
        "testimonials_heading": "Vad folk säger.",
        "t1_text": "Jag brukade skriva namn på papp som ett djur. De dagarna är förbi.",
        "t1_role": "Privatchaufför",
        "t2_text": "Min terapeut sa att jag skulle förenkla mitt liv. Det här var den enda appen som faktiskt fixade det",
        "t2_role": "Hotellkonsierge",
        "t3_text": "Jag höll upp telefonen och de bara.. gick rakt fram till mig. Inget letande, ingen pinsam ögonkontakt med främlingar. Jag grät nästan",
        "t3_role": "Flygplatschaufför",
        "t4_text": "Det är en svart skärm med ett namn på. Och på något sätt den bästa appen i min telefon.",
        "t4_role": "Direktionsassistent",
        "t5_text": "fem stjärnor. visar ett namn. namnet är stort. vet inte vad ni mer vill ha",
        "t5_role": "Rideshare-förare",
        "t6_text": "Kan inte fatta att det här behövde vara en app. Kan inte heller fatta att ingen gjorde det här tidigare??",
        "t6_role": "Resekoordinator",
        "t7_text": "Gör en sak. Gör den perfekt. Om bara allt i mitt liv fungerade så här",
        "t7_role": "Chaufför",
        "faq_heading": "FAQ",
        "q1": "Hur fungerar PickUp Sign?",
        "a1": "Öppna appen, skriv ett namn och tryck på Visa. Din telefon blir en helskärmsskylt med namnet så stort som möjligt. Skärmen förblir på och ljusstyrkan sätts automatiskt till max.",
        "q2": "Fungerar det offline?",
        "a2": "Ja. PickUp Sign fungerar helt offline. Ingen internetanslutning krävs. Allt körs lokalt på din enhet.",
        "q3": "Förblir min skärm på?",
        "a3": "Ja. När ett namn visas förblir skärmen på och ljusstyrkan är på max. Du behöver inte röra skärmen för att hålla den vaken.",
        "q4": "Hur ändrar jag bakgrundsfärgen?",
        "a4": "Tryck på färgväljarens ikon längst ner på skärmen. Svart och vitt är gratis. Lås upp alla 22 färger med färguppgraderingen för US$0.99/year.",
        "q5": "Vilka språk stöds?",
        "a5": "PickUp Sign stöder 12 språk, däribland engelska, spanska, franska, tyska, italienska, portugisiska, japanska, koreanska, kinesiska (förenklad och traditionell), arabiska och hindi. Den smarta radbrytningen fungerar med alla skriftsystem som stöds.",
        "q6": "Är PickUp Sign gratis?",
        "a6": "Ja. Kärnfunktionerna (skriva namn, helskärmsvisning, skärmen förblir på och maximal ljusstyrka) är helt gratis. Den valfria färguppgraderingen (US$0.99/year) låser upp 22 bakgrundsfärger i premium.",
        "q7": "Hur återställer jag mitt köp?",
        "a7": "Öppna appen, tryck på färgväljarens ikon och sedan på \"Återställ köp\". Ditt köp återställs automatiskt via ditt Apple ID eller Google-konto, beroende på var du ursprungligen köpte.",
        "q8": "Fungerar det på iPad?",
        "a8": "Ja. PickUp Sign fungerar på iPad och utnyttjar den större skärmen fullt ut för att visa namn ännu större och tydligare.",
        "q9": "Finns det för Android?",
        "a9": "Ja. PickUp Sign finns för Android. Installera den från Google Play.",
        "q10": "Samlar PickUp Sign in mina data?",
        "a10": "Nej. PickUp Sign samlar absolut inga personuppgifter. Namn lagras endast på din enhet och skickas aldrig till någon server. Ingen analys, ingen spårning, inga annonser.",
        "q10_privacy_link": "Integritetspolicy",
        "q11": "Finns det annonser?",
        "a11": "Nej. Det finns inga annonser i PickUp Sign och kommer aldrig att finnas. När du håller upp en skylt på en flygplats är det sista du behöver en bannerannons som täcker någons namn. Din skylt är det enda på skärmen.",
        "q12": "Varför inte bara använda en annan namnskylt-app?",
        "a12": "De flesta namnskylt-appar förbiser två avgörande saker: de låter skärmen tonas ner och låsas medan du håller upp den, och de maximerar inte ljusstyrkan. PickUp Sign håller automatiskt skärmen vaken och drar upp ljusstyrkan till 100 % i samma stund som du visar ett namn. Inget pillande med inställningar, ingen överraskande skärmlås mitt i en upphämtning. Och noll annonser.",
        "final_cta_heading": "Gratis i App Store och Google Play. Inget konto behövs.",
        "footer_airport_guides": "Flygplatsguider",
        "footer_blog": "Blog",
        "footer_privacy": "Integritetspolicy",
        "skip_to_content": "Hoppa till innehåll",
    },
}


# ============================================================
# Page template renderer
# ============================================================

def hreflang_block() -> str:
    """Render the canonical hreflang block (used in <head>)."""
    lines = []
    for code, url in HREFLANG_ALL:
        lines.append(f'  <link rel="alternate" hreflang="{code}" href="{url}">')
    return "\n".join(lines)


def lang_switcher_dropdown(active_locale: str) -> str:
    """Render the language switcher dropdown items.

    active_locale is the slug (e.g. 'tr'), used to mark the .active class.
    Paths use ../ to mirror /de/ pattern.
    """
    items = []
    for slug, label in LANG_SWITCHER:
        href = "../" if slug == "" else f"../{slug}/"
        active = ' class="active"' if slug == active_locale else ""
        items.append(f'          <a href="{href}"{active}>{label}</a>')
    return "\n".join(items)


def render_page(locale: str) -> str:
    """Build the full HTML for a locale page."""
    s = STRINGS[locale]
    meta = LOCALES[locale]
    canonical = f"https://pick-up-sign.com/{locale}/"

    # FAQ schema mainEntity
    faq_qas = []
    for i in range(1, 13):
        q = s[f"q{i}"]
        a = s[f"a{i}"]
        # Strip privacy link HTML from a10 for JSON-LD
        if i == 10:
            a_clean = a  # already plain text (we add the link only in HTML body)
        else:
            a_clean = a
        faq_qas.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a_clean},
        })
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": faq_qas,
    }

    # MobileApplication schema (mirrors /de/ exactly, only inLanguage extended)
    in_languages = [
        "en", "es", "fr", "pt", "zh", "ja", "hi", "ar", "ko",
        "de", "it", "ru", "no", "hr", "tr", "nl", "pl", "el", "cs", "da", "sv",
    ]
    app_schema = {
        "@context": "https://schema.org",
        "@type": "MobileApplication",
        "name": "PickUp Sign",
        "alternateName": ["Pick Up Sign", "Pickup Sign", "Airport Pickup Sign App"],
        "description": "Turn your phone into a professional airport pickup name board. Type a name, show it big. Screen stays awake at maximum brightness. No ads ever. Works offline with smart word-wrap and 22 premium background colours with automatic WCAG text contrast.",
        "applicationCategory": "UtilitiesApplication",
        "applicationSubCategory": "Travel",
        "operatingSystem": "iOS 16.0 or later",
        "availableOnDevice": ["iPhone", "iPad"],
        "inLanguage": in_languages,
        "offers": {
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "USD",
            "category": "free",
        },
        "author": {"@type": "Organization", "name": "Skella & Co Pty Ltd"},
        "url": "https://pick-up-sign.com",
        "downloadUrl": [
            "https://apps.apple.com/app/pickup-sign/id6762237559",
            "https://play.google.com/store/apps/details?id=com.pickupsign.app",
        ],
        "installUrl": "https://apps.apple.com/app/pickup-sign/id6762237559",
        "softwareVersion": "1.0",
        "datePublished": "2026-04-16",
        "featureList": [
            "Full-screen name display with maximum text size",
            "Automatic screen wake lock, screen never dims or locks",
            "Automatic maximum brightness",
            "Smart word-wrap for multi-word names",
            "Works completely offline",
            "No ads, no tracking, no data collection",
            "22 premium background colours",
            "Automatic WCAG text contrast",
            "Portrait and landscape orientation",
            f"{len(in_languages)} language support",
            "Name persists across app launches",
        ],
        "keywords": "pickup sign, airport sign, name board, chauffeur sign, meet and greet, driver sign, digital name display, limo sign, taxi sign, reception sign",
    }

    website_schema = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "PickUp Sign",
        "alternateName": ["Pick Up Sign", "Pickup Sign App", "PickUp Sign App"],
        "url": "https://pick-up-sign.com",
    }

    org_schema = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Skella & Co Pty Ltd",
        "url": "https://pick-up-sign.com",
        "address": {
            "@type": "PostalAddress",
            "addressRegion": "South Australia",
            "addressCountry": "AU",
        },
    }

    # Build privacy answer (a10) with link in HTML body
    a10_with_link = f"{s['a10']} <a href=\"../privacy/\" target=\"_blank\" rel=\"noopener noreferrer\">{s['q10_privacy_link']}</a>"

    # FAQ HTML items
    faq_html_items = []
    for i in range(1, 13):
        q = s[f"q{i}"]
        a = a10_with_link if i == 10 else s[f"a{i}"]
        faq_html_items.append(
            f'          <details class="faq__item">\n'
            f'            <summary class="faq__question">{q}</summary>\n'
            f'            <div class="faq__answer"><p>{a}</p></div>\n'
            f'          </details>'
        )
    faq_html = "\n".join(faq_html_items)

    # Render the page
    html = f'''<!DOCTYPE html>
<html lang="{meta['html_lang']}" data-theme="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{s['title']}</title>
  <meta name="description" content="{s['description']}">
  <meta name="keywords" content="pickup sign app, airport name board, chauffeur sign, meet and greet sign, digital name display, airport pickup sign, limo driver sign, name board app, driver sign app, taxi sign, reception sign">

  <!-- Canonical -->
  <link rel="canonical" href="{canonical}">

  <!-- Hreflang -->
{hreflang_block()}

  <!-- Agent discovery -->
  <link rel="describedby" href="/llms.txt" type="text/plain">
  <link rel="sitemap" href="/sitemap.xml" type="application/xml">
  <link rel="privacy-policy" href="/privacy/">
  <link rel="alternate" href="/llms.txt" type="text/markdown">

  <!-- Open Graph -->
  <meta property="og:type" content="website">
  <meta property="og:title" content="{s['og_title']}">
  <meta property="og:description" content="{s['og_description']}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:site_name" content="PickUp Sign">
  <meta property="og:image" content="https://pick-up-sign.com/og-image-v2.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="PickUp Sign: Their name. Your screen.">
  <meta property="og:locale" content="{meta['og_locale']}">
  <meta property="og:locale:alternate" content="en_AU">
  <meta property="og:locale:alternate" content="en_US">
  <meta property="og:locale:alternate" content="en_GB">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{s['og_title']}">
  <meta name="twitter:description" content="{s['twitter_description']}">
  <meta name="twitter:image" content="https://pick-up-sign.com/og-image-v2.png">
  <meta name="twitter:image:alt" content="PickUp Sign: Their name. Your screen.">

  <!-- Apple Smart App Banner -->
  <meta name="apple-itunes-app" content="app-id=6762237559">

  <!-- Additional discovery meta -->
  <meta name="application-name" content="PickUp Sign">
  <meta name="apple-mobile-web-app-title" content="PickUp Sign">
  <meta name="theme-color" content="#000000">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
  <meta name="google-site-verification" content="ejWFzr8iY0uzBv1Js8k1pKQPFldJk3htjXQhQB-CeZg" />
  <meta name="msvalidate.01" content="299649B124E5D9AF5DEA553996F388E9" />
  <meta name="author" content="Skella & Co Pty Ltd">
  <meta name="geo.region" content="AU-SA">
  <meta name="geo.placename" content="Adelaide, South Australia">

  <!-- Favicon -->
  <link rel="icon" type="image/svg+xml" href="../favicon.svg">
  <link rel="apple-touch-icon" href="../apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="me" href="https://apps.apple.com/app/pickup-sign/id6762237559">
  <link rel="me" href="https://play.google.com/store/apps/details?id=com.pickupsign.app">

  <!-- Fonts -->
  <link href="https://api.fontshare.com/v2/css?f[]=general-sans@400,500,600,700&f[]=satoshi@400,500,700&display=swap" rel="stylesheet">

  <!-- Styles -->
  <link rel="stylesheet" href="../base.css">
  <link rel="stylesheet" href="../style.css">

  <!-- Schema.org: WebSite -->
  <script type="application/ld+json">
{json.dumps(website_schema, ensure_ascii=False, indent=2)}
  </script>

  <!-- Schema.org: Organization -->
  <script type="application/ld+json">
{json.dumps(org_schema, ensure_ascii=False, indent=2)}
  </script>

  <!-- Schema.org: SoftwareApplication -->
  <script type="application/ld+json">
{json.dumps(app_schema, ensure_ascii=False, indent=2)}
  </script>

  <!-- Schema.org FAQPage -->
  <script type="application/ld+json">
{json.dumps(faq_schema, ensure_ascii=False, indent=2)}
  </script>
  <link rel="alternate" type="application/atom+xml" title="PickUp Sign blog feed" href="/feed.xml">
</head>
<body>

  <!-- Skip link -->
  <a href="#main" class="sr-only" style="position:absolute;top:0;left:0;padding:1rem;background:var(--color-accent);color:#000;z-index:999;">{s['skip_to_content']}</a>

  <!-- Header -->
  <header class="header" id="header">
    <div class="header__inner container">
      <a href="../" class="header__logo" aria-label="PickUp Sign home">
        <img src="../app-icon.png" alt="PickUp Sign" width="32" height="32" style="border-radius:7px;">
        <span class="header__wordmark">PickUp Sign</span>
      </a>
      <nav class="header__nav" aria-label="Main navigation">
        <a href="#features" class="header__link">{s['nav_features']}</a>
        <a href="#colours" class="header__link">{s['nav_colours']}</a>
        <a href="#faq" class="header__link">{s['nav_faq']}</a>
      </nav>

      <div class="lang-switch">
        <button class="lang-switch__btn" aria-label="Language" aria-expanded="false">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>
          <span>{meta['native']}</span>
        </button>
        <div class="lang-switch__dropdown" hidden>
{lang_switcher_dropdown(locale)}
        </div>
      </div>
      <button class="header__menu-btn" aria-label="Open menu" aria-expanded="false">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <line x1="3" y1="6" x2="21" y2="6"/>
          <line x1="3" y1="12" x2="21" y2="12"/>
          <line x1="3" y1="18" x2="21" y2="18"/>
        </svg>
      </button>
    </div>
    <!-- Mobile nav -->
    <div class="header__mobile-nav" id="mobileNav" hidden>
      <a href="#features" class="header__mobile-link">{s['nav_features']}</a>
      <a href="#colours" class="header__mobile-link">{s['nav_colours']}</a>
      <a href="#faq" class="header__mobile-link">{s['nav_faq']}</a>
      <a href="https://apps.apple.com/app/pickup-sign/id6762237559" target="_blank" rel="noopener noreferrer" class="header__mobile-link header__mobile-link--cta">App Store</a>
    </div>
  </header>

  <main id="main">

    <!-- ==================== HERO ==================== -->
    <section class="hero" aria-labelledby="hero-heading">
      <div class="hero__inner container">
        <div class="hero__content">
          <h1 id="hero-heading" class="hero__heading">
            <span class="hero__heading--accent">{s['hero_heading']}</span>
          </h1>
          <p class="hero__sub">{s['hero_sub']}</p>
          <div class="hero__actions" id="main">
            <a href="https://apps.apple.com/app/pickup-sign/id6762237559" target="_blank" rel="noopener noreferrer" class="app-badge app-badge--ios" aria-label="Download on the App Store">
              <img src="../app-store-badge.svg" alt="Download on the App Store" height="50">
            </a>
            <a href="https://play.google.com/store/apps/details?id=com.pickupsign.app" target="_blank" rel="noopener noreferrer" class="app-badge app-badge--android" aria-label="Get it on Google Play">
              <img src="../google-play-badge-trimmed.png" alt="Get it on Google Play" height="50">
            </a>
          </div>
        </div>
        <div class="hero__mockups">
          <div class="phone-mockup phone-mockup--landscape">
            <div class="phone-mockup__frame-landscape">
              <div class="phone-mockup__notch-landscape"></div>
              <div class="phone-mockup__screen-landscape" style="background:#000;">
                <span class="phone-mockup__name-landscape" style="color:#fff;">Mr Smith</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ==================== HOW IT WORKS ==================== -->
    <section class="how-it-works" id="how-it-works" aria-labelledby="how-heading">
      <div class="container">
        <h2 id="how-heading" class="section-heading">{s['how_heading']}</h2>
        <div class="steps reveal-stagger">
          <div class="step">
            <div class="step__icon">
              <svg width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
                <rect x="12" y="4" width="24" height="40" rx="5" stroke="#FFCB00" stroke-width="2.5"/>
                <circle cx="24" cy="38" r="2" fill="#FFCB00"/>
                <circle cx="24" cy="24" r="6" fill="none" stroke="#FFCB00" stroke-width="2" stroke-dasharray="4 3"/>
              </svg>
            </div>
            <div class="step__number">1</div>
            <h3 class="step__title">{s['step1_title']}</h3>
            <p class="step__desc">{s['step1_desc']}</p>
          </div>
          <div class="step__divider" aria-hidden="true">
            <svg width="40" height="2" viewBox="0 0 40 2"><line x1="0" y1="1" x2="40" y2="1" stroke="#FFCB00" stroke-width="2" stroke-dasharray="6 4"/></svg>
          </div>
          <div class="step">
            <div class="step__icon">
              <svg width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
                <rect x="12" y="4" width="24" height="40" rx="5" stroke="#FFCB00" stroke-width="2.5"/>
                <line x1="18" y1="24" x2="28" y2="24" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <rect x="30" y="21" width="2" height="6" fill="#FFCB00" opacity="0.6">
                  <animate attributeName="opacity" values="0.6;1;0.6" dur="1.2s" repeatCount="indefinite"/>
                </rect>
                <line x1="16" y1="34" x2="32" y2="34" stroke="#FFCB00" stroke-width="1.5" stroke-linecap="round" opacity="0.3"/>
                <line x1="16" y1="37" x2="32" y2="37" stroke="#FFCB00" stroke-width="1.5" stroke-linecap="round" opacity="0.3"/>
                <line x1="18" y1="40" x2="30" y2="40" stroke="#FFCB00" stroke-width="1.5" stroke-linecap="round" opacity="0.3"/>
              </svg>
            </div>
            <div class="step__number">2</div>
            <h3 class="step__title">{s['step2_title']}</h3>
            <p class="step__desc">{s['step2_desc']}</p>
          </div>
          <div class="step__divider" aria-hidden="true">
            <svg width="40" height="2" viewBox="0 0 40 2"><line x1="0" y1="1" x2="40" y2="1" stroke="#FFCB00" stroke-width="2" stroke-dasharray="6 4"/></svg>
          </div>
          <div class="step">
            <div class="step__icon">
              <svg width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
                <rect x="2" y="12" width="44" height="24" rx="5" stroke="#FFCB00" stroke-width="2.5"/>
                <text x="24" y="28" text-anchor="middle" font-family="'General Sans',sans-serif" font-size="11" font-weight="700" fill="#FFCB00">Jamie</text>
                <line x1="24" y1="6" x2="24" y2="9" stroke="#FFCB00" stroke-width="1.5" stroke-linecap="round" opacity="0.5"/>
                <line x1="40" y1="8" x2="38" y2="10.5" stroke="#FFCB00" stroke-width="1.5" stroke-linecap="round" opacity="0.5"/>
                <line x1="8" y1="8" x2="10" y2="10.5" stroke="#FFCB00" stroke-width="1.5" stroke-linecap="round" opacity="0.5"/>
                <line x1="46" y1="24" x2="48" y2="24" stroke="#FFCB00" stroke-width="1.5" stroke-linecap="round" opacity="0.5"/>
                <line x1="0" y1="24" x2="2" y2="24" stroke="#FFCB00" stroke-width="1.5" stroke-linecap="round" opacity="0.5"/>
              </svg>
            </div>
            <div class="step__number">3</div>
            <h3 class="step__title">{s['step3_title']}</h3>
            <p class="step__desc">{s['step3_desc']}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- ==================== FEATURES ==================== -->
    <section class="features" id="features" aria-labelledby="features-heading">
      <div class="container">
        <h2 id="features-heading" class="section-heading">{s['features_heading_a']}<br><span class="text-accent">{s['features_heading_b']}</span></h2>
        <div class="features__grid reveal-stagger">
          <div class="feature-card">
            <div class="feature-card__icon">
              <svg width="32" height="32" viewBox="0 0 32 32" fill="none" aria-hidden="true">
                <path d="M2 16C2 16 7 6 16 6C25 6 30 16 30 16C30 16 25 26 16 26C7 26 2 16 2 16Z" stroke="#FFCB00" stroke-width="2" stroke-linejoin="round"/>
                <circle cx="16" cy="16" r="5" fill="#FFCB00"/>
              </svg>
            </div>
            <h3 class="feature-card__title">{s['f1_title']}</h3>
            <p class="feature-card__desc">{s['f1_desc']}</p>
          </div>
          <div class="feature-card">
            <div class="feature-card__icon">
              <svg width="32" height="32" viewBox="0 0 32 32" fill="none" aria-hidden="true">
                <circle cx="16" cy="16" r="6" fill="#FFCB00"/>
                <line x1="16" y1="2" x2="16" y2="7" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <line x1="16" y1="25" x2="16" y2="30" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <line x1="2" y1="16" x2="7" y2="16" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <line x1="25" y1="16" x2="30" y2="16" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <line x1="6.1" y1="6.1" x2="9.6" y2="9.6" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <line x1="22.4" y1="22.4" x2="25.9" y2="25.9" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <line x1="6.1" y1="25.9" x2="9.6" y2="22.4" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <line x1="22.4" y1="9.6" x2="25.9" y2="6.1" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
              </svg>
            </div>
            <h3 class="feature-card__title">{s['f2_title']}</h3>
            <p class="feature-card__desc">{s['f2_desc']}</p>
          </div>
          <div class="feature-card">
            <div class="feature-card__icon">
              <svg width="32" height="32" viewBox="0 0 32 32" fill="none" aria-hidden="true">
                <path d="M6 10H26M6 16H22M6 22H18" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
              </svg>
            </div>
            <h3 class="feature-card__title">{s['f3_title']}</h3>
            <p class="feature-card__desc">{s['f3_desc']}</p>
          </div>
          <div class="feature-card">
            <div class="feature-card__icon">
              <svg width="32" height="32" viewBox="0 0 32 32" fill="none" aria-hidden="true">
                <path d="M3 12C6.5 8.5 11 6 16 6C17.5 6 19 6.2 20.4 6.7" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <path d="M7.5 17.5C9.8 15.2 12.7 13.5 16 13.5C17.3 13.5 18.6 13.8 19.7 14.2" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <circle cx="16" cy="24" r="2.5" fill="#FFCB00"/>
                <line x1="5" y1="5" x2="27" y2="27" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
              </svg>
            </div>
            <h3 class="feature-card__title">{s['f4_title']}</h3>
            <p class="feature-card__desc">{s['f4_desc']}</p>
          </div>
          <div class="feature-card">
            <div class="feature-card__icon">
              <svg width="32" height="32" viewBox="0 0 32 32" fill="none" aria-hidden="true">
                <circle cx="10" cy="22" r="5" fill="#FFCB00"/>
                <circle cx="22" cy="22" r="5" fill="#E74C3C"/>
                <circle cx="16" cy="12" r="5" fill="#3498DB"/>
                <circle cx="16" cy="18" r="3" fill="#2ECC71"/>
              </svg>
            </div>
            <h3 class="feature-card__title">{s['f5_title']}</h3>
            <p class="feature-card__desc">{s['f5_desc']}</p>
          </div>
          <div class="feature-card">
            <div class="feature-card__icon">
              <svg width="32" height="32" viewBox="0 0 32 32" fill="none" aria-hidden="true">
                <circle cx="16" cy="16" r="12" stroke="#FFCB00" stroke-width="2"/>
                <line x1="10" y1="10" x2="22" y2="22" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
                <line x1="22" y1="10" x2="10" y2="22" stroke="#FFCB00" stroke-width="2.5" stroke-linecap="round"/>
              </svg>
            </div>
            <h3 class="feature-card__title">{s['f6_title']}</h3>
            <p class="feature-card__desc">{s['f6_desc']}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- ==================== COLOUR THEMES ==================== -->
    <section class="colours" id="colours" aria-labelledby="colours-heading">
      <div class="container">
        <div class="colours__layout reveal">
          <div class="colours__content">
            <h2 id="colours-heading" class="section-heading">{s['colours_heading']}</h2>
            <p class="colours__desc">{s['colours_desc']}</p>
            <div class="colours__palette" aria-label="Sample of available colours">
              <span class="colour-dot" style="background:#000" title="Black (free)"></span>
              <span class="colour-dot" style="background:#fff;border:1px solid rgba(255,255,255,0.2);" title="White (free)"></span>
              <span class="colour-dot" style="background:#FFCB00" title="Taxi Yellow"></span>
              <span class="colour-dot" style="background:#E74C3C" title="Red"></span>
              <span class="colour-dot" style="background:#3498DB" title="Blue"></span>
              <span class="colour-dot" style="background:#2ECC71" title="Green"></span>
              <span class="colour-dot" style="background:#9B59B6" title="Purple"></span>
              <span class="colour-dot" style="background:#E67E22" title="Orange"></span>
              <span class="colour-dot" style="background:#1ABC9C" title="Teal"></span>
              <span class="colour-dot" style="background:#E91E63" title="Pink"></span>
              <span class="colour-dot colour-dot--more">+12</span>
            </div>
          </div>
          <div class="colours__mockup">
            <div class="phone-mockup phone-mockup--colour">
              <div class="phone-mockup__frame">
                <div class="phone-mockup__notch"></div>
                <div class="phone-mockup__screen" style="background:#3498DB;">
                  <span class="phone-mockup__name" style="color:#fff;">J. Smith</span>
                  <div class="phone-mockup__picker">
                    <div class="picker__row">
                      <span class="picker__dot" style="background:#000"></span>
                      <span class="picker__dot" style="background:#fff"></span>
                      <span class="picker__dot picker__dot--active" style="background:#3498DB"></span>
                      <span class="picker__dot" style="background:#E74C3C"></span>
                      <span class="picker__dot" style="background:#2ECC71"></span>
                      <span class="picker__dot" style="background:#FFCB00"></span>
                      <span class="picker__dot" style="background:#9B59B6"></span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ==================== USE CASES ==================== -->
    <section class="use-cases" id="use-cases" aria-labelledby="usecases-heading">
      <div class="container">
        <h2 id="usecases-heading" class="section-heading">{s['usecases_heading']}</h2>
        <div class="use-cases__grid reveal-stagger">
          <div class="use-case">
            <div class="use-case__icon">
              <svg width="28" height="28" viewBox="0 0 28 28" fill="none" aria-hidden="true"><path d="M4 22L14 6L24 22H4Z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="14" cy="10" r="2" fill="#FFCB00"/></svg>
            </div>
            <h3 class="use-case__title">{s['uc1_title']}</h3>
            <p class="use-case__desc">{s['uc1_desc']}</p>
          </div>
          <div class="use-case">
            <div class="use-case__icon">
              <svg width="28" height="28" viewBox="0 0 28 28" fill="none" aria-hidden="true"><rect x="4" y="8" width="20" height="14" rx="3" stroke="currentColor" stroke-width="2"/><circle cx="10" cy="20" r="2" fill="#FFCB00"/><circle cx="18" cy="20" r="2" fill="#FFCB00"/><path d="M4 14H24" stroke="currentColor" stroke-width="1.5"/></svg>
            </div>
            <h3 class="use-case__title">{s['uc2_title']}</h3>
            <p class="use-case__desc">{s['uc2_desc']}</p>
          </div>
          <div class="use-case">
            <div class="use-case__icon">
              <svg width="28" height="28" viewBox="0 0 28 28" fill="none" aria-hidden="true"><rect x="4" y="4" width="20" height="20" rx="3" stroke="currentColor" stroke-width="2"/><path d="M4 10H24" stroke="currentColor" stroke-width="1.5"/><circle cx="14" cy="17" r="3" fill="#FFCB00"/></svg>
            </div>
            <h3 class="use-case__title">{s['uc3_title']}</h3>
            <p class="use-case__desc">{s['uc3_desc']}</p>
          </div>
          <div class="use-case">
            <div class="use-case__icon">
              <svg width="28" height="28" viewBox="0 0 28 28" fill="none" aria-hidden="true"><path d="M14 4L18 10H24L20 16L22 22L14 18L6 22L8 16L4 10H10L14 4Z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>
            </div>
            <h3 class="use-case__title">{s['uc4_title']}</h3>
            <p class="use-case__desc">{s['uc4_desc']}</p>
          </div>
          <div class="use-case">
            <div class="use-case__icon">
              <svg width="28" height="28" viewBox="0 0 28 28" fill="none" aria-hidden="true"><circle cx="14" cy="10" r="5" stroke="currentColor" stroke-width="2"/><path d="M6 24C6 20 9.58 17 14 17C18.42 17 22 20 22 24" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M18 8L22 4" stroke="#FFCB00" stroke-width="2" stroke-linecap="round"/></svg>
            </div>
            <h3 class="use-case__title">{s['uc5_title']}</h3>
            <p class="use-case__desc">{s['uc5_desc']}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- ==================== TESTIMONIALS ==================== -->
    <section class="testimonials" id="testimonials" aria-labelledby="testimonials-heading">
      <div class="container">
        <h2 id="testimonials-heading" class="section-heading">{s['testimonials_heading']}</h2>
        <div class="testimonials__grid reveal-stagger">
          <blockquote class="testimonial">
            <p class="testimonial__text">{s['t1_text']}</p>
            <footer class="testimonial__author">Mark T. <span class="testimonial__role">{s['t1_role']}</span></footer>
          </blockquote>
          <blockquote class="testimonial">
            <p class="testimonial__text">{s['t2_text']}</p>
            <footer class="testimonial__author">Priya S. <span class="testimonial__role">{s['t2_role']}</span></footer>
          </blockquote>
          <blockquote class="testimonial">
            <p class="testimonial__text">{s['t3_text']}</p>
            <footer class="testimonial__author">David L. <span class="testimonial__role">{s['t3_role']}</span></footer>
          </blockquote>
          <blockquote class="testimonial">
            <p class="testimonial__text">{s['t4_text']}</p>
            <footer class="testimonial__author">Rachel K. <span class="testimonial__role">{s['t4_role']}</span></footer>
          </blockquote>
          <blockquote class="testimonial">
            <p class="testimonial__text">{s['t5_text']}</p>
            <footer class="testimonial__author">Kenji M. <span class="testimonial__role">{s['t5_role']}</span></footer>
          </blockquote>
          <blockquote class="testimonial">
            <p class="testimonial__text">{s['t6_text']}</p>
            <footer class="testimonial__author">Sophie W. <span class="testimonial__role">{s['t6_role']}</span></footer>
          </blockquote>
          <blockquote class="testimonial">
            <p class="testimonial__text">{s['t7_text']}</p>
            <footer class="testimonial__author">James C. <span class="testimonial__role">{s['t7_role']}</span></footer>
          </blockquote>
        </div>
      </div>
    </section>

    <!-- ==================== FAQ ==================== -->
    <section class="faq" id="faq" aria-labelledby="faq-heading">
      <div class="container container--narrow">
        <h2 id="faq-heading" class="section-heading">{s['faq_heading']}</h2>
        <div class="faq__list reveal">
{faq_html}
        </div>
      </div>
    </section>

    <!-- ==================== FINAL CTA ==================== -->
    <section class="final-cta" aria-label="Download call to action">
      <div class="container">
        <div class="final-cta__inner reveal">
          <div class="final-cta__mockup">
            <div class="phone-mockup phone-mockup--showcase">
              <div class="phone-mockup__frame">
                <div class="phone-mockup__notch"></div>
                <div class="phone-mockup__screen phone-mockup__screen--edit" style="background:#000;">
                  <div class="edit-view">
                    <div class="edit-view__field">
                      <span class="edit-view__text">Smith, J</span>
                      <span class="edit-view__cursor"></span>
                    </div>
                    <div class="edit-view__keyboard">
                      <div class="kb-row"><span class="kb-key">Q</span><span class="kb-key">W</span><span class="kb-key">E</span><span class="kb-key">R</span><span class="kb-key">T</span><span class="kb-key">Y</span><span class="kb-key">U</span><span class="kb-key">I</span><span class="kb-key">O</span><span class="kb-key">P</span></div>
                      <div class="kb-row"><span class="kb-key">A</span><span class="kb-key">S</span><span class="kb-key">D</span><span class="kb-key">F</span><span class="kb-key">G</span><span class="kb-key">H</span><span class="kb-key">J</span><span class="kb-key">K</span><span class="kb-key">L</span></div>
                      <div class="kb-row"><span class="kb-key kb-key--shift">⇧</span><span class="kb-key">Z</span><span class="kb-key">X</span><span class="kb-key">C</span><span class="kb-key">V</span><span class="kb-key">B</span><span class="kb-key">N</span><span class="kb-key">M</span><span class="kb-key kb-key--del">⌫</span></div>
                      <div class="kb-row kb-row--bottom"><span class="kb-key kb-key--space">space</span><span class="kb-key kb-key--go">Show</span></div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <h2 class="final-cta__heading">{s['final_cta_heading']}</h2>
          <div class="hero__actions">
            <a href="https://apps.apple.com/app/pickup-sign/id6762237559" target="_blank" rel="noopener noreferrer" class="app-badge app-badge--ios app-badge--large" aria-label="Download on the App Store">
              <img src="../app-store-badge.svg" alt="Download on the App Store" height="50">
            </a>
            <a href="https://play.google.com/store/apps/details?id=com.pickupsign.app" target="_blank" rel="noopener noreferrer" class="app-badge app-badge--android" aria-label="Get it on Google Play">
              <img src="../google-play-badge-trimmed.png" alt="Get it on Google Play" height="50">
            </a>
          </div>
        </div>
      </div>
    </section>

  </main>

  <!-- ==================== FOOTER ==================== -->
  <footer class="footer" role="contentinfo">
    <div class="container">
      <div class="footer__inner">
        <div class="footer__brand">
          <span class="footer__company"><a href="https://skella.com.au/" target="_blank" rel="noopener noreferrer">A Skella &amp; Co Project</a></span>
        </div>
        <nav class="footer__links" aria-label="Footer navigation">
          <a href="../airport-pickup-sign/">{s['footer_airport_guides']}</a>
          <a href="../blog/">{s['footer_blog']}</a>
          <a href="../privacy/" target="_blank" rel="noopener noreferrer">{s['footer_privacy']}</a>
          <a href="https://apps.apple.com/app/pickup-sign/id6762237559" target="_blank" rel="noopener noreferrer">App Store</a>
        </nav>
      </div>
      <p class="footer__copy">&copy; <script>document.write(new Date().getFullYear())</script> Skella &amp; Co Pty Ltd</p>
    </div>
  </footer>

  <script src="../app.js" defer></script>
</body>
</html>
'''
    return html


def main() -> None:
    for locale in LOCALES:
        out_dir = REPO / locale
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / "index.html"
        html = render_page(locale)
        out_file.write_text(html, encoding="utf-8")
        print(f"Wrote {out_file.relative_to(REPO)}  ({len(html):,} chars)")


if __name__ == "__main__":
    main()
