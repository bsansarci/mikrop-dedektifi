# Mikrop Dedektifi - seslendirme dosyalarini uretir (ucretsiz, Microsoft Emel kadin sesi)
# Kurulum:  pip install edge-tts
# Calistir: python ses_uret.py      ->  "audio" klasorune 46 mp3 dosyasi yazar
import asyncio, os, edge_tts

SES = "tr-TR-EmelNeural"   # Turkce kadin sesi
HIZ = "-6%"                # biraz yavas: cocuklar icin daha anlasilir
TON = "+4Hz"               # biraz daha sicak ve neseli

METINLER = {
 "b-grip": "Hapşu! Hapşırıkla uçmaya bayılırım! Ama dirseğine hapşırırsan bana yol kalmaz.",
 "c-grip": "Grip Virüsü. Her kış ortaya çıkar; ateş, öksürük ve halsizlik yapar. Nasıl bulaşır? Öksürük ve hapşırıkla havaya saçılan minik damlacıklarla, bir de bu damlacıkların değdiği ellerle.",
 "b-korona": "Taç! Dikenlerim taç gibi! Havalandırılan sınıflardan ve sabunlu ellerden hiç hoşlanmam.",
 "c-korona": "Koronavirüs. Yüzeyindeki çıkıntılar taca benzediği için adını taç anlamına gelen corona sözcüğünden alır. Nasıl bulaşır? Konuşurken, öksürürken ve hapşırırken çıkan damlacıklarla; kapalı ve havasız yerlerde daha kolay.",
 "b-kizamik": "Benek! En hızlı bulaşanlardan biriyim! Ama aşılı çocuklara hiç yaklaşamam.",
 "c-kizamik": "Kızamık Virüsü. Ateş ve vücutta kırmızı benekler yapar. Bilinen en bulaşıcı virüslerden biridir. Nasıl bulaşır? Havadan. Hasta biri öksürdükten sonra bile bir süre havada kalabilir.",
 "b-suc": "Kaşıntı! Kabarcıklar benden! Kaşırsan iz bırakırım; aşı olursan hiç gelmem.",
 "c-suc": "Su Çiçeği. Vücutta kaşıntılı, içi su dolu kabarcıklar yapar. Nasıl bulaşır? Havadan ve kabarcıklara dokunarak.",
 "b-rota": "Vııın! Tekerlek gibi yuvarlanırım! Bebekken içilen damla aşı ve sabunlu eller beni frenler.",
 "c-rota": "Rotavirüs. Adı tekerlek anlamına gelen rota sözcüğünden gelir. Küçük çocuklarda ishale yol açar. Nasıl bulaşır? Yıkanmamış ellerden ağza.",
 "b-noro": "Hoppa! Birkaç tanem bile yeter! Jel bana vız gelir ama sabun ve su beni kaydırıp atar.",
 "c-noro": "Norovirüs. Mideyi ve bağırsakları bozar, kusma ve ishal yapar. Nasıl bulaşır? Kirli ellerden, yiyeceklerden ve yüzeylerden ağza.",
 "b-faj": "İniş! Ben bakteri avcısıyım, insanlara dokunmam! Ayaklarımla bakterinin üstüne konarım.",
 "c-faj": "Bakteriyofaj. Yalnızca bakterileri enfekte eden bir virüstür. Bilim insanları onları ilaçlara dirençli bakterilere karşı kullanmayı araştırıyor. Nasıl bulaşır? İnsanlara bulaşmaz; sadece bakterileri hedef alır.",
 "b-ecoli": "Bölün! Çoğumuz bağırsağında sana vitamin yaparız! Yaramaz kuzenlerim ise yıkanmamış sebzeleri sever.",
 "c-ecoli": "E koli. Bağırsağımızda yaşar ve çoğu türü zararsızdır, hatta K vitamini yapımına yardım eder. Bazı türleri ise ağır ishal yapar. İkiye bölünerek çoğalır. Nasıl bulaşır? Zararlı türleri az pişmiş etten ve yıkanmamış sebzelerden.",
 "b-salmonella": "Vızırt! Çiğ yumurta ve az pişmiş tavuk benim saklambaç yerim. İyi pişen yemekte saklanamam!",
 "c-salmonella": "Salmonella. Her yanındaki ince kamçılarla yüzer. Mide bulantısı ve ishal yapar. Nasıl bulaşır? Çiğ ya da az pişmiş yumurta ve tavuktan, onlara değen ellerden.",
 "b-kolera": "Vızz! Kuyruğumla kirli suda yüzerim. Temiz su içersen beni hiç görmezsin!",
 "c-kolera": "Kolera. Virgül şeklindedir ve tek kamçısıyla suda hızla yüzer. Şiddetli ishal yapar. Nasıl bulaşır? Kirli içme suyundan ve bu suyla yıkanmış yiyeceklerden.",
 "b-strep": "Zincir! El ele tutuşup boğazına gelirim. İlacını doktorun dediği kadar içersen zincirim kopar!",
 "c-strep": "Streptokok. Hücreleri zincir gibi art arda dizilir. Boğaz enfeksiyonuna , anjin, yol açabilir. Nasıl bulaşır? Öksürük ve hapşırık damlacıklarıyla, ortak kullanılan bardaklarla.",
 "b-staf": "Salkım! Derinde uslu dururum, ama açık bir yara bulursam yaramazlık yaparım. Yaranı temizle, bantla!",
 "c-staf": "Stafilokok. Üzüm salkımı gibi kümelenir. Çoğu zaman derimizde zararsızca yaşar. Nasıl bulaşır? Açık yaralardan içeri girerse iltihap yapabilir.",
 "b-lakto": "Mayala! Sütü yoğurda çeviren benim! Turşuda ve yoğurtta seni bekliyorum.",
 "c-lakto": "Laktobasil. Yararlı bir bakteridir. Sütü yoğurda, lahanayı turşuya çevirir ve bağırsak dengesine yardım eder. Nasıl bulaşır? Hastalık yapmaz; yoğurt ve turşu gibi fermente yiyeceklerde yaşar.",
 "b-maya": "Puf puf! Şeker yerim, gaz çıkarırım, hamur kabarır! Ekmeğin pofuduk olması benim sayemde.",
 "c-maya": "Ekmek Mayası. Tek hücreli bir mantardır. Tomurcuklanarak, yani üstünde yavru büyüterek çoğalır. Nasıl bulaşır? Hastalık yapmaz; ekmek, pide ve boza yapımında kullanılır.",
 "b-penisilyum": "Spor! Benden ilk antibiyotik yapıldı! Ama bayat ekmekte görürsen beni yeme.",
 "c-penisilyum": "Penisilyum. Ondan elde edilen penisilin, 1928’de keşfedilen ilk antibiyotiktir. Nasıl bulaşır? Sporları havada uçar; bayat ekmek ve meyvelerde küf olarak çıkar. Bazı küfler zehirli madde üretir.",
 "b-candida": "Uzan! Ağzında azıcık yaşarım. Dişini fırçalarsan dengemi korursun.",
 "c-candida": "Kandida. Ağzımızda ve bağırsağımızda az miktarda yaşayan bir mantardır. Nasıl bulaşır? Zaten vücudumuzda yaşar; denge bozulursa ağızda pamukçuk yapabilir.",
 "b-sitma": "Vızzz! Sivrisinek ısırığıyla gelirim. Sineklik ve durgun su bırakmamak beni uzak tutar.",
 "c-sitma": "Sıtma Paraziti. Kırmızı kan hücrelerinin içine yerleşen tek hücreli bir parazittir. Yüksek ateş yapar. Nasıl bulaşır? Yalnızca belirli sivrisineklerin ısırığıyla.",
 "b-siyano": "Oksijen! Güneşle besin yapar, oksijen üretirim. Soluduğun havaya milyarlarca yıldır katkım var!",
 "c-siyano": "Siyanobakteri. Bitkiler gibi fotosentez yapar. Dünya atmosferine oksijeni ilk dolduranlar onlardır. Nasıl bulaşır? Hastalık yapmaz; göllerde ve okyanuslarda yaşar.",
 "k-el": "Sabunla El Yıkama. Ellerimiz gün boyu her şeye dokunur. Sabun, mikropları elden söküp suyla akıtır. En az 20 saniye ovala. Parmak aralarını, başparmakları, tırnak uçlarını ve bilekleri unutma. Yemekten önce, tuvaletten sonra ve eve gelince yıka. Temiz bir havluyla kurula.",
 "k-dirsek": "Dirseğe Hapşır. Bir hapşırıkla binlerce minik damlacık havaya saçılır. Dirseğin onları yakalar, ellerin temiz kalır. Öksürürken ve hapşırırken ağzını dirseğinle ya da mendille kapat. Kullandığın mendili hemen çöpe at. Sonra ellerini yıka.",
 "k-asi": "Aşı. Aşı, bağışıklık sistemine mikrobu önceden tanıtır. Gerçek mikrop geldiğinde vücudun ona hazır olur. Aşı takvimini ailen ve doktorun takip eder. Aşıdan sonra kolunun biraz ağrıması normaldir. Aşı yalnızca seni değil, çevrendekileri de korur.",
 "k-pisir": "İyi Pişir, İyi Yıka. Bazı mikroplar çiğ yumurta, tavuk ve yıkanmamış sebzelerde saklanır. Isı onları yok eder. Yumurta ve tavuk iyice pişsin. Meyve ve sebzeleri yemeden önce yıka. Çiğ et ve salata aynı tahtada doğranmasın. Küflü yiyeceği yeme.",
 "k-su": "Temiz Su İç. Kirli su, kolera gibi mikropları taşıyabilir. Dışarıdan temiz görünse bile güvenli olmayabilir. Şebeke, arıtılmış ya da şişelenmiş sudan iç. Dere, göl ve kuyu suyunu doğrudan içme. Şüphedeysen bir büyüğüne sor.",
 "k-sinek": "Sivrisinekten Korun. Bazı sivrisinekler sıtma gibi hastalıkları taşır. Isırılmamak en iyi korunmadır. Pencerelerde sineklik kullan. Kovucuyu bir büyüğünle birlikte sür. Saksı altlığı gibi yerlerde su birikmesine izin verme; sivrisinekler orada çoğalır.",
 "k-yara": "Yarayı Temizle, Kapat. Derimiz bir kalkandır. Bir yara açılınca mikroplar içeri girebilir. Yarayı su ve sabunla nazikçe temizle. Temiz bir bantla kapat. Yara büyükse ya da kızarıp şişerse bir büyüğüne söyle.",
 "k-dis": "Diş Fırçala. Ağzımızda pek çok mikrop yaşar. Fırçalamak onların dengesini korur, dişlerini çürümekten kurtarır. Günde 2 kez, 2 dakika fırçala. Yatmadan önce fırçalamayı atlama. Diş fırçanı kimseyle paylaşma.",
 "k-hava": "Havalandır ve Dinlen. Kapalı, havasız odalarda damlacıklar havada birikir. Hastayken evde dinlenmek arkadaşlarını korur. Sınıfın ve odanın camını sık sık aç. Ateşin varsa evde dinlen. Kalabalıkta hapşırıyorsan maske takabilirsin.",
 "k-yuz": "Ellerin Yüzünden Uzak. Mikroplar ellerden göze, buruna ve ağza geçer. Telefon, tablet ve kapı kolları da mikrop taşır. Yıkanmamış ellerle gözlerini ovuşturma. Tırnak yeme. Ekranı temizleyip ellerini yıka."
}

async def main():
    os.makedirs("audio", exist_ok=True)
    for i, (ad, metin) in enumerate(METINLER.items(), 1):
        yol = os.path.join("audio", ad + ".mp3")
        await edge_tts.Communicate(metin, SES, rate=HIZ, pitch=TON).save(yol)
        print(f"{i}/{len(METINLER)}  {yol}")
    print("Bitti! 'audio' klasorunu Claude'a gonderebilirsin.")

asyncio.run(main())
