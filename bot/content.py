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
OLD = list(BANK)

# ---- 120 yeni öğe (24 x 5 düzen) ----
HX = [
 ("GECENİN","YILDIZI OL!","Akşam yayınlarında parla",["Akşam sohbeti","Canlı eğlence","Yeni dostlar"],"Gecenin yıldızı sen ol! 🌙 Akşam yayınlarında Payzi Live seninle."),
 ("SABAH YAYINI","ENERJİ KATAR!","Güne canlı yayınla başla",["Güne merhaba","Taze sohbet","Pozitif enerji"],"Sabah yayını güne enerji katar! ☀️ Payzi Live'da güne merhaba de."),
 ("EĞLENCE","SENDE BAŞLAR!","Kameranı aç, sohbet başlasın",["Espri yap","Şarkı söyle","Oyun oyna"],"Eğlence sende başlar! 🎉 Kameranı aç, sohbet başlasın."),
 ("YENİ BİR","BAŞLANGIÇ!","Bugün ilk adımı at",["Uygulamayı indir","Profilini kur","Yayına çık"],"Yeni bir başlangıç için en doğru gün bugün! 🚀"),
 ("SEN DE","ARAMIZA KATIL!","Payzi ailesi büyüyor",["Sıcak topluluk","Kolay başlangıç","Destek ekibi"],"Payzi ailesi büyüyor, sen de aramıza katıl! 💜"),
 ("KENDİ TARZIN","KENDİ YAYININ!","Seni sen yapan şeyi göster",["Tarzını yansıt","Rahat ol","Eğlen"],"Kendi tarzın, kendi yayının! 🎨 Seni sen yapan şeyi göster."),
 ("HAFTA SONU","YAYIN ZAMANI!","Boş zamanını canlı yayına çevir",["Rahat atmosfer","Uzun sohbetler","Yeni takipçiler"],"Hafta sonu yayın zamanı! 🎈 Boş zamanını canlı yayına çevir."),
 ("MİKROFON","SENDE!","Sesini herkese duyur",["Sohbet et","Hikâye anlat","Soruları yanıtla"],"Mikrofon sende! 🎙️ Sesini herkese duyur."),
 ("CANLI SOHBET","BAŞLIYOR!","İzleyicilerinle buluş",["Soru-cevap","Anketler","Canlı yorumlar"],"Canlı sohbet başlıyor! 💬 İzleyicilerinle buluş."),
 ("ADIM ADIM","YAYINCI OL!","Küçük adımlar büyük fark yaratır",["Başvur","Hazırlan","Yayına çık"],"Adım adım yayıncı ol! 👣 Küçük adımlar büyük fark yaratır."),
 ("PANDA AİLESİ","SENİ ÇAĞIRIYOR!","Dostça bir topluluk seni bekliyor",["Samimi ortam","Yeni arkadaşlar","Canlı eğlence"],"Panda ailesi seni çağırıyor! 🐼 Dostça bir topluluk seni bekliyor."),
 ("ELMASLARINI","TOPLAMAYA BAŞLA!","Canlı yayınla elmas topla",["Yayına çık","Elmas topla","Kotanı gör"],"Elmaslarını toplamaya başla! 💎 Canlı yayınla elmas topla."),
 ("KAMERA","HAZIR, IŞIK HAZIR!","Şimdi sıra sende",["Işığı ayarla","Sesi test et","Yayını aç"],"Kamera hazır, ışık hazır, şimdi sıra sende! 🎬"),
 ("HER GÜN","YENİ BİR YAYIN!","Düzenli yayın topluluğu büyütür",["Aynı saat","Aynı enerji","Yeni konu"],"Her gün yeni bir yayın! 📅 Düzenli yayın topluluğu büyütür."),
 ("İZLEYENİN","HEYECANI SENDE!","Samimiyet her şeyi değiştirir",["Gülümse","İçten ol","Teşekkür et"],"İzleyenin heyecanı sende! ✨ Samimiyet her şeyi değiştirir."),
 ("BU AKŞAM","CANLI BULUŞALIM!","Yayın odan hazır",["Sohbet","Müzik","Eğlence"],"Bu akşam canlı buluşalım! 🌃 Yayın odan hazır."),
 ("ARKADAŞINI","DA GETİR!","Birlikte daha eğlenceli",["Birlikte yayın","Ortak sohbet","Daha çok eğlence"],"Arkadaşını da getir, birlikte daha eğlenceli! 👯"),
 ("İLK İZLEYİCİ","SENİ BEKLİYOR!","İlk yayının unutulmaz olacak",["Heyecanlan","Gülümse","Başla"],"İlk izleyici seni bekliyor! 👀 İlk yayının unutulmaz olacak."),
 ("SAHNE IŞIKLARI","SENİ ARIYOR!","Şimdi parlama zamanı",["Cesur ol","Eğlen","Paylaş"],"Sahne ışıkları seni arıyor! 💡 Şimdi parlama zamanı."),
 ("TOPLULUK","SENİNLE GÜÇLÜ!","Birlikte büyüyoruz",["Birlik","Destek","Eğlence"],"Topluluk seninle güçlü! 🤝 Birlikte büyüyoruz."),
 ("CESUR OL","YAYINA ÇIK!","İlk adım en zoru, sonrası kolay",["Dene","Öğren","Geliş"],"Cesur ol, yayına çık! 🦁 İlk adım en zoru, sonrası kolay."),
 ("PAYZİ LIVE'DA","HER AN CANLI!","Yayınlar hiç bitmiyor",["Gündüz yayını","Akşam yayını","Gece yayını"],"Payzi Live'da her an canlı! ⚡ Yayınlar hiç bitmiyor."),
 ("SAHNE","HAZIR MI?","Panda ailesi alkışlamaya hazır",["Alkış","Selam","Sohbet"],"Sahne hazır mı? 👏 Panda ailesi alkışlamaya hazır."),
 ("YENİ HAFTA","YENİ YAYINLAR!","Haftaya enerjik başla",["Plan yap","Konu seç","Yayına çık"],"Yeni hafta, yeni yayınlar! 📆 Haftaya enerjik başla."),
]
SX = [
 ("PROFİL FOTOĞRAFI","SEÇERKEN",[("Net bir kare seç","Bulanık fotoğraftan kaçın"),("Işığı kontrol et","Gün ışığı en iyisidir"),("Sade tut","Yüzün veya logon öne çıksın")],"Profil fotoğrafı ilk izlenimin! 📸 Üç basit adım:"),
 ("YAYIN ODANI","DÜZENLE",[("Arka planı topla","Dağınıklık dikkat dağıtır"),("Işığı önüne al","Yüzünü aydınlat"),("Kamerayı sabitle","Titremeyen görüntü rahat izlenir")],"Yayın odan hazır mı? 🛋️ Üç adımda düzenle."),
 ("İLK 5 DAKİKA","REHBERİ",[("Selamla","Gelenlere hoş geldin de"),("Kendini tanıt","Adını ve konunu söyle"),("Soru sor","Sohbeti hemen başlat")],"Yayının ilk 5 dakikası çok önemli! ⏱️"),
 ("BAŞVURU ÖNCESİ","KONTROL LİSTESİ",[("Yaşını doğrula","Başvuru 18 yaş ve üzeri içindir"),("Uygulamayı indir","Güncel sürümü kullan"),("Profilini hazırla","Net bir fotoğraf ve kısa tanıtım")],"Başvurmadan önce bu listeye göz at ✅"),
 ("YAYIN PLANI","YAPMAK",[("Gün seç","Haftada 3 gün ile başla"),("Saat belirle","Aynı saatte yayına çık"),("Konu yaz","Her yayına bir başlık bul")],"Plan yapan yayıncı büyür! 🗓️"),
 ("YAYIN SONRASI","NOT AL",[("İzleyici sayına bak","Hangi saat güçlü, gör"),("Yorumları oku","Önerileri not al"),("Bir sonrakini planla","Yeni fikirle başla")],"Yayın bitti, iş bitmedi! 📝 Üç not al."),
 ("TELEFONLA YAYIN","HAZIRLIĞI",[("Şarjı doldur","Yayın uzun sürebilir"),("Bildirimleri kapat","Dikkatin dağılmasın"),("Telefonu sabitle","Sehpa veya stand kullan")],"Telefonla yayına çıkacaksan bunlara dikkat 📱"),
 ("İLK TAKİPÇİLERİNİ","KARŞILA",[("Adıyla selamla","Samimi bir giriş yap"),("Teşekkür et","Katılana minnet göster"),("Tekrar davet et","Bir dahaki yayını duyur")],"İlk takipçilerin çok değerli! 💜"),
 ("SESİNİ","GELİŞTİR",[("Yavaş konuş","Net ve anlaşılır ol"),("Vurgu yap","Monoton konuşmaktan kaçın"),("Su iç","Sesin uzun süre dayansın")],"Sesin yayının yarısı! 🎤 Üç adımda geliştir."),
 ("HİKÂYE","ANLATIMI",[("Girişi güçlü yap","İlk cümle merak uyandırsın"),("Detaylarla anlat","Canlı örnekler ver"),("Soruyla bitir","İzleyiciyi katılıma çağır")],"İyi anlatılan hikâye izleyiciyi tutar 📖"),
 ("SOHBET","BAŞLATMA",[("Basit soru sor","Günün nasıl geçti?"),("Cevapları oku","Yorumlara adıyla yanıt ver"),("Konuyu geliştir","Sohbeti derinleştir")],"Sohbet başlatmak sandığından kolay! 💬"),
 ("CANLI YAYINA","ISINMA",[("Boğazını rahatlat","Sıcak bir içecek iç"),("Nefes al","Derin nefes heyecanı azaltır"),("Kısa bir deneme yap","Sesini test et")],"Yayına çıkmadan ısınmak çok işe yarar 🔥"),
 ("EKRANDA","DURUŞ",[("Dik otur","Güven veren bir duruş"),("Kameraya bak","Göz teması kurmuş olursun"),("Elini kullan","Hareketler yayını canlandırır")],"Ekranda iyi görünmenin sırrı duruş! 🧍"),
 ("TOPLULUK","KURALLARI",[("Saygılı ol","Herkese nazik davran"),("Sınırları koru","Kişisel bilgini paylaşma"),("Uygunsuzu bildir","Gerekirse bildir")],"Güvenli bir topluluk hepimizin işi 🛡️"),
 ("ÜÇ DAKİKADA","HAZIRLAN",[("Kamerayı aç","Görüntüyü kontrol et"),("Sesi dene","Mikrofonu test et"),("Başlığı yaz","Yayın konusunu belirle")],"Üç dakikada yayına hazırsın! ⚡"),
 ("YENİ YAYINCI","SÖZLÜĞÜ",[("Kota","Topladığın elmas miktarı"),("Elmas","Yayında toplanan değerli birim"),("Yayın saati","Canlı kaldığın toplam süre")],"Yeni başlayanlar için mini sözlük 📚"),
 ("GÜNÜN","PLANI",[("Sabah","Konunu ve fikrini belirle"),("Öğleden sonra","Kamera ve ışığı hazırla"),("Akşam","Yayına çık ve eğlen")],"Günün planı hazır! 🗒️ Sabah, öğleden sonra, akşam."),
 ("KENDİNİ","TANIT",[("Adını söyle","Kısa ve net ol"),("Konunu anlat","Ne yapacağını belirt"),("Davet et","Takip etmelerini iste")],"Kendini tanıtmanın üç kolay yolu 👋"),
 ("HEDEF","BELİRLE",[("Küçük hedef seç","Haftada 3 yayın gibi"),("Takip et","İlerlemeni not al"),("Kutla","Her hedefte kendine teşekkür et")],"Hedefi olan yayıncı yolunu bulur 🎯"),
 ("TELEFON","AYARLARI",[("Uçak modu açma","İnternet kesilmesin"),("Depolama kontrol et","Yeterli yer olsun"),("Uygulamayı güncelle","Son sürümü kullan")],"Yayından önce telefon ayarlarına bak ⚙️"),
 ("İZLEYİCİYİ","KARŞILAMA",[("Gelene selam ver","Adını okuyarak karşıla"),("Neden izlediğini sor","Sohbet kurmak kolaylaşır"),("Teşekkür et","Kalana minnet göster")],"İzleyiciyi karşılamak yayının yarısı! 🤗"),
 ("ZAMANINI","YÖNET",[("Süreyi belirle","Yayın uzunluğunu önceden seç"),("Mola ver","Dinlenmek de önemli"),("Bitişi duyur","Kapanışı sıcak yap")],"Yayın süreni iyi yönet ⏳"),
 ("EKRAN","DÜZENİ",[("Başlığı sade yaz","Kısa ve merak uyandırıcı"),("Yorumları açık tut","Sohbeti kaçırma"),("Gereksiz sekmeleri kapat","Dikkatin dağılmasın")],"Ekranını düzenle, yayın akıcı olsun 🖥️"),
 ("İLK HAFTA","REHBERİ",[("1-2. gün","Kısa yayınlarla alış"),("3-4. gün","Süreyi uzat"),("5-7. gün","Düzenli saati oturt")],"İlk haftanı planla, rahat başla! 📅"),
]
PX = [
 ("PANDA SENİ","ÇAĞIRIYOR!","Canlı yayında buluşalım",["Sıcak karşılama","Eğlenceli sohbet","Yeni dostlar"],"Panda seni çağırıyor! 🐼 Canlı yayında buluşalım."),
 ("PAYZİ PANDASI","SELAM VERİYOR!","Bugün yayında görüşürüz",["Selam","Sohbet","Eğlence"],"Payzi pandası selam veriyor! 👋"),
 ("PANDA İLE","EĞLENCE BAŞLASIN!","Canlı yayın eğlenceli olsun",["Kahkaha","Sohbet","Oyun"],"Panda ile eğlence başlasın! 🎈"),
 ("PANDA KULAKLIKTA","SEN YAYINDA!","Birlikte yayın yapalım",["Müzik","Sohbet","Enerji"],"Panda kulaklıkta, sen yayında! 🎧"),
 ("PANDA DESTEK","EKİBİNDE!","Yalnız değilsin",["Sorularına yanıt","Yol gösterme","Güvenli ortam"],"Yalnız değilsin, panda destek ekibinde! 🤝"),
 ("PANDA SABAH","YAYINDA!","Güne enerjiyle başla",["Günaydın","Kahve","Sohbet"],"Panda sabah yayında! ☕ Günaydın Payzi ailesi."),
 ("PANDA AKŞAM","YAYINDA!","Akşam sohbetine katıl",["İyi akşamlar","Müzik","Samimi sohbet"],"Panda akşam yayında! 🌙"),
 ("PANDA GECE","YAYINDA!","Gece kuşlarına selam",["Gece sohbeti","Dingin ortam","Yeni dostlar"],"Gece kuşları, panda yayında! 🌌"),
 ("PANDA SENİ","ALKIŞLIYOR!","Her yayın bir başarı",["Cesaretine","Emeğine","Enerjine"],"Panda seni alkışlıyor! 👏 Her yayın bir başarı."),
 ("PANDA YENİ","BAŞLAYANLARLA!","İlk yayına birlikte hazırlan",["Adım adım","Sabırla","Eğlenerek"],"Panda yeni başlayanlarla! 🌱"),
 ("PANDA SEVGİ","DAĞITIYOR!","Kalp gönder, kalp al",["Kalp","Teşekkür","Dostluk"],"Panda sevgi dağıtıyor! 💖"),
 ("PANDA ELMAS","AVINDA!","Yayınla elmas topla",["Yayına çık","Elmas topla","Kotanı gör"],"Panda elmas avında! 💎"),
 ("PANDA HAFTA","SONUNDA!","Hafta sonu yayını kaçırma",["Uzun sohbet","Rahat yayın","Eğlence"],"Panda hafta sonunda yayında! 🎉"),
 ("PANDA GÜNE","MERHABA DİYOR!","Bugün de seninleyiz",["Selam","Enerji","Sohbet"],"Panda güne merhaba diyor! ☀️"),
 ("PANDA GURURLU","SENİNLE!","Her adımda yanında",["Cesaretine","Çabana","İlerlemene"],"Panda seninle gurur duyuyor! 🌟"),
 ("PANDA SAHNEDE","SIRA SENDE!","Sahne hazır",["Işık","Kamera","Aksiyon"],"Panda sahnede, sıra sende! 🎬"),
 ("PANDA SOHBET","ODASINDA!","Soruların yanıtsız kalmaz",["Soru sor","Yanıt al","Paylaş"],"Panda sohbet odasında! 💬"),
 ("PANDA SENİ","BEKLİYOR!","Başvuru adımları kısa",["Başvur","Hazırlan","Yayına çık"],"Panda seni bekliyor! ⏳"),
 ("PANDA HER","YERDE!","Telefonunla yayın yap",["Evde","Dışarıda","Her yerde"],"Panda her yerde! 📱"),
 ("PANDA","SIRRI VERİYOR!","İpucu: samimi ol",["Gülümse","İçten ol","Rahat ol"],"Panda sırrı veriyor: samimiyet! 🤫"),
 ("PANDA TOPLULUĞU","BÜYÜYOR!","Sen de katıl",["Yeni yüzler","Yeni sohbetler","Yeni dostluklar"],"Panda topluluğu büyüyor! 🌿"),
 ("PANDA HEDEF","KOYUYOR!","Küçük hedef, büyük adım",["Plan","Uygulama","Kutlama"],"Panda hedef koyuyor! 🎯"),
 ("PANDA TEŞEKKÜR","EDİYOR!","Her izleyiciye minnet",["İzleyene","Yorum yapana","Takip edene"],"Panda teşekkür ediyor! 🙏"),
 ("PANDA YENİ YILA","HAZIR!","Yeni yıl, yeni yayınlar",["Yeni hedef","Yeni enerji","Yeni dostlar"],"Panda yeni yıla hazır! 🎆"),
]
TX = [
 ("IŞIK","AYARI",[("Pencereye dön","Gün ışığı en doğal ışıktır"),("Arkadan ışık alma","Yüzün karanlık kalır"),("Lamba ekle","Önden yumuşak ışık kullan")],"İyi ışık iyi yayın demek! 💡"),
 ("BAĞLANTI","SAĞLAMLIĞI",[("Wi-Fi'ye geç","Kablosuz bağlantı daha kararlı"),("Diğer cihazları kapat","Bant genişliği boşalsın"),("Önce test et","Kısa bir deneme yap")],"Kesintisiz yayın için üç öneri 📶"),
 ("İZLEYİCİYE","HİTAP ET",[("Adını söyle","Kişisel hissettirir"),("Soruları yanıtla","Dinlendiğini göstersin"),("Teşekkür et","Küçük jest büyük etki")],"İzleyiciye hitap ederken dikkat et 🗣️"),
 ("YAYIN","BAŞLIĞI",[("Kısa tut","Üç beş kelime yeter"),("Merak uyandır","Soru sorabilirsin"),("Emoji ekle","Tek bir emoji yeter")],"Yayın başlığı dikkat çeker! 🏷️"),
 ("ENERJİ","YÖNETİMİ",[("Su iç","Ses ve enerji için"),("Mola ver","Uzun yayında nefes al"),("Gülümse","Enerji bulaşıcıdır")],"Enerjini iyi yönet! 🔋"),
 ("SESSİZLİKTEN","KAÇIN",[("Düşünce paylaş","Aklından geçeni anlat"),("Soru sor","İzleyiciyi konuşturmak kolay"),("Müzik aç","Sessizlik doldurulsun")],"Sessizlik yayını bitirir, kaçın! 🔊"),
 ("YORUMLARA","YANIT VER",[("Adıyla seslen","Samimiyet bağ kurar"),("Kısa ve net ol","Akışı bozma"),("Herkesi gör","Kimseyi atlama")],"Yorumlara yanıt vermek bağ kurar 💬"),
 ("YAYIN","SONU",[("Teşekkür et","Katılana minnet göster"),("Sonraki yayını duyur","Saat ve konu söyle"),("Sıcak bitir","Gülümseyerek vedalaş")],"Yayını güzel bitirmek önemli! 👋"),
 ("İLK","İZLENİM",[("Gülümse","Daha ilk saniyede fark yaratır"),("Net konuş","Anlaşılır ol"),("Enerjik ol","Heyecanını yansıt")],"İlk izlenim yayın boyunca kalır ✨"),
 ("HEYECANI","YEN",[("Derin nefes al","Sakinleşmene yardım eder"),("Bir arkadaşa söyle","Birlikte izleyin"),("Küçük başla","Kısa yayınla ısın")],"Heyecanlanmak normal! 😊 Üç öneri:"),
 ("KENDİNİ","İFADE ET",[("Doğal ol","Rol yapma"),("Hikâye anlat","Yaşadıklarını paylaş"),("Mizah kat","Gülümsetmek bağ kurar")],"Kendini ifade etmenin üç yolu 🎭"),
 ("GÖRÜNTÜ","KALİTESİ",[("Lensi sil","Bulanıklık biter"),("Kamerayı yatay tut","Dikey yayında sabit ol"),("Çözünürlüğü kontrol et","Net görüntü şart")],"Görüntü netse izleyici kalır 🔍"),
 ("DÜZENLİ","OLMANIN YOLU",[("Takvim yap","Yayın günlerini işaretle"),("Hatırlatıcı kur","Saat gelince uyar"),("Aksatma","Küçük de olsa yayına çık")],"Düzenlilik topluluğu büyütür! 🗓️"),
 ("ELİNİ","KULLAN",[("Selam ver","El sallamak sıcaklık katar"),("Ürünü göster","Yakından tut"),("Heyecanı yansıt","Jestlerle anlat")],"Eller konuşur! 🙌 Yayında kullan."),
 ("ARKADAŞÇA","KONUŞ",[("Resmî olma","Samimi bir dil seç"),("Sade kelimeler seç","Herkes anlasın"),("Dinlediğini göster","Cevaplarını bekle")],"Arkadaşça konuşmak izleyiciyi tutar 🗨️"),
 ("TEKNİK","SORUNLARDA",[("Panik yapma","Sakince izleyiciye söyle"),("Uygulamayı yeniden aç","Çoğu sorun çözülür"),("Bağlantıyı kontrol et","Wi-Fi'ye geç")],"Teknik sorun olursa şaşırma 🛠️"),
 ("GÜVENLİ","YAYIN İÇİN",[("Kişisel bilgi paylaşma","Adres, numara verme"),("Şüpheli kullanıcıyı bildir","Sınırlarını koru"),("Kendini önde tut","Rahat hissetmediğin şeyi yapma")],"Güvenli yayın önceliğimiz! 🛡️"),
 ("MOLA","VERİRKEN",[("Duyur","Kısa dönüyorum de"),("Müzik aç","Ekranda boşluk olmasın"),("Zamanında dön","Söylediğin süreye uy")],"Mola verirken izleyiciyi unutma ☕"),
 ("DÜŞÜNCELERİNİ","TOPLA",[("Madde yaz","Kağıda üç konu not et"),("Sıraya koy","En ilgi çekici olan başa"),("Esnek ol","Akışa göre değiştir")],"Konu bulmak zor mu? 📝 Üç öneri:"),
 ("TEŞEKKÜR","KÜLTÜRÜ",[("İzleyene","Adıyla teşekkür et"),("Yoruma","Cevap yazarak teşekkür et"),("Takipçiye","Hoş geldin de")],"Teşekkür etmek bağı güçlendirir 💜"),
 ("KENDİNE","GÜVEN",[("Hazırlan","Konuyu bil"),("Dene","Kayıtlı bir deneme yap"),("Kendine nazik ol","Mükemmel olmak şart değil")],"Kendine güvenmek pratikle oluşur 💪"),
 ("GECE","YAYINI",[("Işığı yumuşat","Göz yormayan lamba"),("Sesi düşük tut","Komşuları düşün"),("Sakin konuş","Gece sohbeti dingin olur")],"Gece yayınında dikkat edilecekler 🌙"),
 ("SABAH","YAYINI",[("Enerjik başla","Günaydın de"),("Kısa tut","İnsanlar işe gidiyor"),("Günün planını sor","Sohbet doğal gelişir")],"Sabah yayını için üç ipucu ☀️"),
 ("HAFTA SONU","YAYINI",[("Uzun tut","İzleyicinin vakti var"),("Konuk al","Arkadaşını çağır"),("Oyun oyna","Anket yap, eğlen")],"Hafta sonu yayınında esneklik al! 🎈"),
]
FX = [
 ("YAYIN","SORULARI",[("Yayın kaç saat sürer?","Sana uygun süreyi sen seç."),("Her gün yayın şart mı?","Düzenli olman yeterli."),("Telefon yeter mi?","Evet, uygulama yeterli.")],"Yayın hakkında merak ettiklerin 🎥"),
 ("KOTA","NASIL İŞLER?",[("Kota nedir?","Topladığın elmas miktarı."),("Nereden görürüm?","Uygulamada profilinden."),("Nasıl artar?","Canlı yayın yaparak.")],"Kota nasıl işler? 💎 Kısaca anlatalım."),
 ("BAŞLANGIÇ","SORULARI",[("Deneyim şart mı?","Hayır, yeni başlayanlar da katılabilir."),("Ekipman gerekir mi?","Telefon ve internet yeter."),("Kim başvurur?","18 yaş ve üzeri.")],"Başlamadan önce aklında kalanlar 🌱"),
 ("PROFİL","SORULARI",[("Profil nasıl olmalı?","Net fotoğraf ve kısa tanıtım."),("Takma ad olur mu?","Uygun ve saygılı bir ad seç."),("Sonradan değişir mi?","Uygulamadan düzenleyebilirsin.")],"Profil hakkında merak edilenler 🪪"),
 ("GÜVENLİK","SORULARI",[("Verilerim güvende mi?","Gizlilik politikasına göz at."),("Bilgi vermeli miyim?","Hayır, paylaşma."),("Şikâyet nasıl yapılır?","Uygulama içinden bildir.")],"Güvenlik hakkında bilgi 🛡️"),
 ("TOPLULUK","SORULARI",[("Topluluk kimlerden oluşur?","Yayıncılar ve izleyiciler."),("Nasıl iletişim kurarım?","Canlı sohbetten."),("Kurallar var mı?","Saygı ve nezaket esas.")],"Topluluk hakkında sorular 🌍"),
 ("ZAMAN","SORULARI",[("En iyi yayın saati?","Akşam saatleri yoğundur."),("Ne kadar yayın yapayım?","Küçük başla, uzat."),("Hafta sonu daha mı iyi?","İzleyici daha fazla olur.")],"Zaman yönetimi merak edilenleri ⏰"),
 ("ELMAS","SORULARI",[("Elmas nasıl toplanır?","Canlı yayında."),("Elmas neye yarar?","Kotanı doldurur."),("Elmas sınırı var mı?","Uygulamadaki bilgiye bak.")],"Elmas hakkında hızlı yanıtlar 💎"),
 ("TEKNİK","SORULAR",[("Hangi telefon olur?","Güncel bir model rahat eder."),("İnternet hızı?","Kararlı bir Wi-Fi öneriyoruz."),("Uygulama çöküyorsa?","Güncelle ve yeniden aç.")],"Teknik sorular 🔧"),
 ("YENİ BAŞLAYAN","SORULARI",[("Kaygılanırsam?","Küçük yayınla başla."),("Konu bulamazsam?","Kendini tanıt, soru sor."),("Kimse izlemezse?","Düzenli yayın seni büyütür.")],"Yeni başlayan yayıncılara 🌱"),
 ("İLETİŞİM","SORULARI",[("Nasıl ulaşırım?","Instagram'dan mesaj at."),("Cevap ne zaman döner?","En kısa sürede dönüyoruz."),("Başvuru durumu?","Mesajla öğrenebilirsin.")],"Bize nasıl ulaşırsın? 📩"),
 ("MİKROFON","SORULARI",[("Harici mikrofon şart mı?","Hayır, telefon yeter."),("Kulaklık kullanayım mı?","Yankıyı önler."),("Ses düşükse?","Mikrofona yaklaş.")],"Mikrofon hakkında kısa yanıtlar 🎤"),
 ("KAMERA","SORULARI",[("Ön kamera mı arka mı?","İkisi de olur, net olan."),("Yüzümü göstermeli miyim?","Uygulamadaki kurallara bak."),("Işık yetersizse?","Pencereye dön.")],"Kamera hakkında sorular 📷"),
 ("YAŞ","SORULARI",[("Yaş sınırı var mı?","Evet, 18 yaş ve üzeri."),("Yaş nasıl doğrulanır?","Başvuruda istenir."),("Yaşım küçükse?","Büyüyünce başvurabilirsin.")],"Yaş sınırı hakkında 🔞"),
 ("DESTEK","SORULARI",[("Desteğe nasıl ulaşırım?","Instagram'dan yaz."),("Hangi konuda yardım?","Başvuru ve yayın süreçleri."),("Cevap süresi?","Kısa sürede dönüş yaparız.")],"Destek ekibi hakkında 🤝"),
 ("YAYIN","KURALLARI",[("Neler yasak?","Zararlı ve uygunsuz içerik."),("İhlal olursa?","Uyarı veya kısıtlama uygulanır."),("Kuralları nerede görürüm?","Uygulama içinde.")],"Yayın kuralları kısaca 📜"),
 ("ETKİLEŞİM","SORULARI",[("İzleyiciyi nasıl tutarım?","Sohbet et, soru sor."),("Yorum gelmezse?","Konuyu değiştir."),("Hediye alırsan?","Teşekkür etmeyi unutma.")],"Etkileşim hakkında 💬"),
 ("PLAN","SORULARI",[("Haftada kaç yayın?","3 ile başla."),("Hafta içi mi sonu mu?","İkisini dene."),("Takvim tutmalı mıyım?","Evet, düzen yardımcı olur.")],"Yayın planı hakkında 🗓️"),
 ("İLK YAYIN","SORULARI",[("Ne konuşayım?","Kendini tanıt."),("Kaç dakika?","15-30 dakika yeterli."),("Heyecanlanırsam?","Derin nefes al.")],"İlk yayın hakkında 🎬"),
 ("HESAP","SORULARI",[("Hesabı nasıl açarım?","Uygulamadan kaydol."),("Şifremi unuttum?","Uygulamadan sıfırla."),("Hesabımı silebilir miyim?","Destekle iletişime geç.")],"Hesap hakkında 🔐"),
 ("UYGULAMA","SORULARI",[("Nereden inerim?","App Store ve Google Play."),("Hangi sürüm?","En güncel sürüm."),("İnternet gerekir mi?","Evet, canlı yayın için.")],"Uygulama hakkında 📲"),
 ("MOTİVASYON","SORULARI",[("Sıkılırsam?","Hedef koy, kutla."),("Rakip varsa?","Kendi tarzına odaklan."),("Düşük izlenirse?","Devam et, büyür.")],"Motivasyonun düşerse 💪"),
 ("ORTAK","YAYIN",[("Ortak yayın nedir?","Arkadaşınla birlikte yayın."),("Nasıl başlarım?","Uygulamadan davet et."),("Kaç kişi olur?","Uygulamadaki bilgiye bak.")],"Ortak yayın hakkında 👯"),
 ("YENİLİKLER","SORULARI",[("Yenilikleri nereden öğrenirim?","Instagram'dan takip et."),("Yeni özellik gelirse?","Duyurulur."),("Geri bildirim?","Mesaj atabilirsin.")],"Yeniliklerden haberdar ol 🔔"),
]

PALS = list(PAL.keys())
def _by(layout): return [i for i in OLD if i["layout"] == layout]
_H = _by("hero") + [H(a,b,c,d,PALS[(n*3)%6],e) for n,(a,b,c,d,e) in enumerate(HX)]
_S = _by("steps") + [S(a,b,c,PALS[(n*5+1)%6],d) for n,(a,b,c,d) in enumerate(SX)]
_P = _by("panda") + [P(a,b,c,d,PALS[(n*5+2)%6],e) for n,(a,b,c,d,e) in enumerate(PX)]
_T = _by("tips") + [T(a,b,c,PALS[(n*5+3)%6],d) for n,(a,b,c,d) in enumerate(TX)]
_F = _by("faq") + [F(a,b,c,PALS[(n*5+4)%6],d) for n,(a,b,c,d) in enumerate(FX)]
# Her gün 5 gönderi: kahraman, adım, panda, ipucu, soru. 30 gün hiçbiri tekrar etmez.
BANK = []
for _d in range(30):
    day = [_H[_d], _S[_d], _P[_d], _T[_d], _F[_d]]
    # aynı gün içinde ve gün sınırında aynı renk üst üste gelmesin
    for _k in range(1, 5):
        if day[_k]["pal"] == day[_k-1]["pal"]:
            day[_k] = dict(day[_k], pal=PALS[(PALS.index(day[_k]["pal"]) + 1) % 6])
    if BANK and day[0]["pal"] == BANK[-1]["pal"]:
        day[0] = dict(day[0], pal=PALS[(PALS.index(day[0]["pal"]) + 1) % 6])
    BANK += day
assert len(BANK) == 150
