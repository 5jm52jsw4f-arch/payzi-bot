# -*- coding: utf-8 -*-
"""Günlük paylaşım içerik havuzu. Hiçbir metinde para, kazanç, dolar, TL geçmemelidir
(post.py bunu otomatik denetler ve geçerse paylaşımı DURDURUR).
Her gün 5 gönderi paylaşılır; 30 öğe 6 günde bir kendini tekrar eder."""

PAL = {
 "mor":   dict(bg="radial-gradient(circle at 50% 28%,#8a24e0 0%,#3a0a78 45%,#0c0224 100%)", ray="255,255,255", frame="#e04dff", g=("#c84bff","#f0a8ff","#ffe0ff"), hi="#ffd43b", card="rgba(13,2,36,0.82)", sub="#e6dcf5", btn="linear-gradient(180deg,#c24bff,#6a12c9)", btnfg="#ffffff", btnb="#ffb8ff", numbg="#ffd43b", numfg="#14032e"),
 "mavi":  dict(bg="radial-gradient(circle at 50% 35%,#2f7bff 0%,#0f2f9e 45%,#050a2b 100%)", ray="170,220,255", frame="#5ee7ff", g=("#2aa8ff","#8fd8ff","#e0f6ff"), hi="#5ee7ff", card="rgba(5,10,43,0.84)", sub="#d6ecff", btn="#5ee7ff", btnfg="#04123a", btnb="#ffffff", numbg="#5ee7ff", numfg="#04123a"),
 "altin": dict(bg="radial-gradient(circle at 50% 50%,#ffb300 0%,#b84a00 42%,#2a0900 100%)", ray="255,240,160", frame="#ffd43b", g=("#ff9a1a","#ffd27a","#fff1cc"), hi="#ffe45c", card="rgba(42,9,0,0.86)", sub="#ffeccc", btn="linear-gradient(180deg,#ffe45c,#ffb300)", btnfg="#2a0900", btnb="#ffffff", numbg="#ffe45c", numfg="#2a0900"),
 "turkuaz": dict(bg="radial-gradient(circle at 50% 30%,#10c7b0 0%,#056b73 42%,#031a2a 100%)", ray="200,255,240", frame="#7dffd9", g=("#14d8b8","#8dffe6","#e3fff8"), hi="#ffe45c", card="rgba(3,26,42,0.84)", sub="#c9fff0", btn="#7dffd9", btnfg="#03232a", btnb="#ffffff", numbg="#ffe45c", numfg="#2a0900"),
 "pembe": dict(bg="radial-gradient(circle at 50% 22%,#ff3da8 0%,#a30f6a 42%,#260018 100%)", ray="255,210,240", frame="#ff8ad8", g=("#ff3da8","#ff9ad4","#ffe0f2"), hi="#ffe45c", card="rgba(38,0,24,0.86)", sub="#ffe0f2", btn="linear-gradient(180deg,#ff6ac0,#c01882)", btnfg="#ffffff", btnb="#ffe0f2", numbg="#ffe45c", numfg="#2a0900"),
 "yesil": dict(bg="radial-gradient(circle at 50% 30%,#2fe07a 0%,#0a7a45 42%,#021f12 100%)", ray="210,255,225", frame="#8dffb4", g=("#1fd16a","#8dffb4","#e6fff0"), hi="#ffe45c", card="rgba(2,31,18,0.86)", sub="#d6ffe6", btn="#8dffb4", btnfg="#03220f", btnb="#ffffff", numbg="#ffe45c", numfg="#2a0900"),
}

def H(l1,l2,sub,pills,pal,cap):  return dict(layout="hero",pal=pal,l1=l1,l2=l2,sub=sub,pills=pills,cap=cap)
def S(l1,l2,cards,pal,cap):      return dict(layout="steps",pal=pal,l1=l1,l2=l2,cards=cards,cap=cap)
def T(l1,l2,cards,pal,cap):      return dict(layout="tips",pal=pal,l1=l1,l2=l2,cards=cards,cap=cap)
def F(l1,l2,cards,pal,cap):      return dict(layout="faq",pal=pal,l1=l1,l2=l2,cards=cards,cap=cap)
def P(l1,l2,sub,pills,pal,cap):  return dict(layout="panda",pal=pal,l1=l1,l2=l2,sub=sub,pills=pills,cap=cap)

BANK = [
 H("CANLI YAYINDA","SINIRLARI AŞ!","Payzi Live ailesine katıl",["Daha fazla yayın saati","Daha fazla hediye","Daha fazla elmas"],"mor","Canlı yayında sınırları aşmaya hazır mısın? 💜 Payzi Live ailesi seni bekliyor."),
 S("3 ADIMDA","YAYINCI OL",[("Uygulamayı indir","App Store veya Google Play"),("Başvurunu yap","Başvuru linki için DM’den LİNK yaz"),("İlk yayınını aç","Canlı yayında izleyicilerle buluş")],"mavi","Yayıncı olmak sandığından kolay! 🎙️ Üç adımda başla: indir, başvur, yayına çık."),
 P("YAYINA ÇIK","ELMASI TOPLA","Kota, yayınlarında topladığın elmas miktarıdır",["Daha fazla yayın saati","Daha fazla hediye","Daha fazla elmas"],"altin","Kota nedir? 💎 Yayınlarında topladığın elmas miktarıdır. Yayına çık, elmaslarını topla!"),
 T("İLK YAYIN İÇİN","3 İPUCU",[("Işığını ve sesini ayarla","Net görüntü izleyiciyi yayında tutar"),("İzleyeni adıyla selamla","Hediye gönderene hemen teşekkür et"),("Yayın saatlerini sabit tut","Takipçin ne zaman geleceğini bilsin")],"turkuaz","İlk yayına çıkmadan önce bu 3 ipucunu not al ✨"),
 F("SIK SORULAN","SORULAR",[("Kota nedir?","Yayınlarında topladığın elmas miktarıdır."),("Kimler başvurabilir?","Başvurular 18 yaş ve üzeri içindir."),("Nasıl başvururum?","DM’den LİNK yaz, linki gönderelim.")],"pembe","Aklındaki soruların cevapları burada 👇"),

 H("YAYIN SENİNLE","BAŞLAR!","Kamerayı aç, toplulukla buluş",["Canlı sohbet","Hediyeler","Yeni arkadaşlar"],"mavi","Kamerayı aç, toplulukla buluş! 🎥 Payzi Live'da yayın seninle başlar."),
 S("İLK YAYIN","HAZIRLIĞI",[("Mekânını hazırla","Düzenli ve aydınlık bir köşe seç"),("Bağlantını test et","İnternetin yayın boyunca sağlam olsun"),("Konunu belirle","Ne konuşacağını önceden düşün")],"yesil","İlk yayına hazırlanıyor musun? 🌿 Bu üç adım işini kolaylaştırır."),
 P("PANDA İLE","BAŞLA!","Payzi Live’da yalnız değilsin",["Canlı sohbet","Dostça topluluk","Kolay başlangıç"],"mor","Payzi Live'da yalnız değilsin! 🐼💜 Panda ailesine katıl."),
 T("SOHBETİ","CANLI TUT",[("Soru sor","İzleyicilere sorularla yaklaş"),("Yorumları oku","Yazanlara adıyla cevap ver"),("Oyun veya anket yap","Herkesi sohbete dahil et")],"pembe","Sohbet canlıysa yayın da canlı! 💬 Üç basit öneri:"),
 F("MERAK","EDİLENLER",[("Uygulama nereden inir?","App Store ve Google Play’de bulunur."),("Yayına nasıl başlarım?","Uygulamayı indir, başvur, yayına çık."),("Kim başvurabilir?","Başvurular 18 yaş ve üzeri içindir.")],"mavi","En çok merak edilenleri senin için topladık 🔎"),

 H("BU SENİN","SAHNEN!","İlk yayınına bugün başla",["Kendin ol","Eğlen","Topluluğunu büyüt"],"pembe","Sahne senin! 🌟 İlk yayınına bugün başlamaya ne dersin?"),
 S("BAŞVURU","NASIL YAPILIR?",[("Linki al","DM’den LİNK yaz"),("Başvuruyu tamamla","Gerekli bilgileri gir"),("Yayına hazırlan","Uygulamayı kur, profilini düzenle")],"altin","Başvuru adımları çok kısa 📩 Linki almak için DM'den LİNK yazman yeterli."),
 P("KENDİN OL","PARLA!","Canlı yayında fark yarat",["Samimi ol","Eğlen","Paylaş"],"turkuaz","Kendin ol, yayında parla! ✨ Samimiyet izleyiciyi yakalar."),
 T("KAMERA","ÖNÜNDE RAHAT OL",[("Göz hizasında dur","Kamerayı yüz hizana yerleştir"),("Gülümse","Doğal ve samimi ol"),("Arka planı sadeleştir","Düzenli bir ortam güven verir")],"mor","Kamera karşısında rahat olmanın üç yolu 🎬"),
 F("ELMAS","NEDİR?",[("Elmas nedir?","Yayınlarında topladığın değerli birim."),("Kota ile ilişkisi?","Kota, topladığın elmas miktarıdır."),("Nasıl toplanır?","Canlı yayın yaparak.")],"altin","Elmas ve kota kafanı mı karıştırdı? 💎 Kısaca anlatalım."),

 H("HAZIR MISIN?","YAYINA ÇIK!","Payzi Live seni bekliyor",["Kolay başlangıç","Canlı etkileşim","Dostça topluluk"],"turkuaz","Hazır mısın? 🚀 Payzi Live seni bekliyor!"),
 S("PROFİLİNİ","PARLAT",[("Net bir fotoğraf seç","Yüzün veya logon rahat görünsün"),("Kısa bir biyografi yaz","Kim olduğunu tek cümlede anlat"),("Yayın saatlerini yaz","Takipçin ne zaman geleceğini bilsin")],"mor","Güçlü bir profil, güçlü bir ilk izlenim 💫"),
 P("TOPLULUĞA","HOŞ GELDİN","Payzi Live ailesi seninle",["Yeni arkadaşlar","Canlı eğlence","Güçlü topluluk"],"pembe","Topluluğa hoş geldin! 💖 Payzi Live ailesi seninle."),
 T("SES","KALİTESİ",[("Sessiz bir yer seç","Gürültüyü azalt"),("Mikrofona yaklaş","Net konuş, acele etme"),("Kulaklık kullan","Yankıyı engelle")],"mavi","İyi görüntü kadar iyi ses de önemli 🎧"),
 F("YENİ","BAŞLAYANLARA",[("Nasıl başlarım?","Uygulamayı indir, başvur, yayına çık."),("İlk yayında ne yapayım?","Kendini tanıt, izleyiciyle sohbet et."),("Başvuru linki nerede?","DM’den LİNK yaz, gönderelim.")],"yesil","Yeni başlayanlar için kısa rehber 🌱"),

 H("YAYINCI AİLESİ","BÜYÜYOR!","Sen de aramıza katıl",["Yeni yayıncılar","Canlı eğlence","Güçlü topluluk"],"altin","Payzi Live ailesi büyüyor! 👑 Sen de aramıza katıl."),
 S("YAYIN","SONRASI",[("Tekrar izle","Yayının nerede iyi gitti, not al"),("Teşekkür et","İzleyicilere ve hediye gönderenlere teşekkür et"),("Yarına planla","Bir sonraki yayının konusunu seç")],"turkuaz","Yayın bitti, iş bitmedi 😉 Gelişmek için üç adım:"),
 P("SEN YAYINDA","BİZ YANINDA","Payzi Live ailesi seninle",["Dostça topluluk","Canlı etkileşim","Kolay başlangıç"],"yesil","Sen yayında, biz yanında! 🌿"),
 T("YAYINI","BAŞLATIRKEN",[("İlk 30 saniye önemli","Kendini kısaca tanıt"),("Konuyu söyle","Bugün ne yapacağını anlat"),("Takibe davet et","Yayını beğenen takip etsin")],"altin","Yayının ilk anları kritik ⏱️ Şunlara dikkat et:"),
 F("BAŞVURU","SORULARI",[("Başvuru kimler için?","18 yaş ve üzeri herkes için."),("Linki nasıl alırım?","DM’den LİNK yaz."),("Uygulama ücretli mi?","Güncel bilgi için uygulama mağazasına bak.")],"pembe","Başvuru hakkında merak ettiklerin 💌"),

 H("SESİNİ DUYUR","EKRANDA PARLA!","Canlı yayında fark yarat",["Samimi sohbet","Yeni dostluklar","Eğlenceli yayınlar"],"mor","Sesini duyur, ekranda parla! 🎤"),
 S("YENİ BAŞLAYANA","REHBER",[("Küçük başla","İlk günlerde kısa yayınlar yap"),("Düzenli ol","Aynı saatlerde yayına çık"),("Sabırlı ol","Topluluk adım adım büyür")],"mavi","Büyük başarılar küçük adımlarla başlar 🪜"),
 P("HER YAYIN","YENİ BİR MACERA","Panda ailesiyle birlikte",["Canlı sohbet","Yeni arkadaşlar","Eğlence"],"turkuaz","Her yayın yeni bir macera! 🐼✨"),
 T("İZLEYİCİYİ","NASIL TUTARSIN?",[("Enerjini yüksek tut","Heyecanın bulaşıcıdır"),("Boş bırakma","Sessiz kalmak yerine anlat"),("Katılımı ödüllendir","Teşekkür etmeyi unutma")],"yesil","İzleyiciyi yayında tutmanın üç yolu 🔥"),
 F("GÜNLÜK","SORU-CEVAP",[("Telefonla yayın olur mu?","Uygulama üzerinden canlı yayın yaparsın."),("Ne zaman yayın yapayım?","Sana uygun saatleri sen seç."),("Başvuru için ne lazım?","DM’den LİNK yaz, gönderelim.")],"mor","Günün soru-cevap köşesi ❓"),
]
assert len(BANK) == 30
