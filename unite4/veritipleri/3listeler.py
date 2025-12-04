ilk_liste=["Ankara",312,0.6]
print(ilk_liste)
print(type(ilk_liste))

#Sıra sizde
#1. Elemanları haftanın günleri olan bir liste oluşturunuz ve ekrana yazdırınız.
haftanin_gunleri = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "cuma","Cumartesi", "Pazar"]
print(haftanin_gunleri)
#2. En sevdiğiniz 3 meyveyi liste haline getirerek ekrana yazdırınız.
sevdigim_meyveler=["Muz", "Çilek", "Avokado"]
print(sevdigim_meyveler)
#3. Sırasıyla pi sayısı, inç biriminin cm olarak karşılığı, mikroişlemcilerin kısaltması
#   , kullandığınız işletim sisteminin adı ve 48 bitin byte olarak karşılığını bir liste
#   haline getirerek ekrana yazdırınız.
liste2 = [3.14, 2.54, "CPU", "Windows 10", 48/8]
print(liste2)
#4. Ayların isimlerini içeren bir liste oluşturun ve yazdırın
aylar = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
print(aylar)
#İndis kullanımı liste içindeki bir elemana erişmek için kullanılır. Not: indisler sıfırdan başlar
print(aylar[2])
#Soru: Haziran ayını indis kullanarak yazdırın.
print(aylar[5])
print("------------------------------------------")

#Örnek
#     indexler  0 1 2 3 4  5  6  7  8
asal_sayilar = [2,3,5,7,11,13,17,19,23]
print(asal_sayilar[1:6])
print(asal_sayilar[5:])
print(asal_sayilar[:5])
#iki tane ":" işareti kullanılırsa sondaki sayı indexi atlama sayısını belirler
print(asal_sayilar[0:6:2])
print("------------------------------------------")

tek_sayilar=[3, 5, 7, 9, 11, 13, 15, 17, 19]
print(tek_sayilar[0:6])
print(tek_sayilar[2:5])
print(tek_sayilar[3:8])
print(tek_sayilar[:5])
print(tek_sayilar[3:])
print(tek_sayilar[0:8:2])
print(tek_sayilar[::3])
print("------------------------------------------")

# TODO Sıra Sizde
# TODO 1: Elemanları sırasıyla sanat, sanat, içindir olan listeyi sanat, toplum, içindir şeklinde değiştiriniz.
# TODO 2: Değerleri sırasıyla 3,1,2 olan listeyi 1,1,2 olarak değiştiriniz.
liste1 = ["sanat","sanat","içindir"]
print(liste1)
liste1[1] = "toplum"
print(liste1)

liste2 = [3,1,2]
print(liste2)
liste2 = [1,1,2]
print(liste2)
print("------------------------------------------")

# * Listein uzunluğunu veren fonksiyon len()
# ? Kullanımı: len(liste)
# ? Örnek 1:
sehirler = ["Kayseri","Nevşehir","Niğde","Adana","Konya"]
print("Şehirler listesinin eleman sayısı: ",len(sehirler))
print("------------------------------------------")

# * Bir elemanın listede olup olmadığını kontrol eden operatör "in" opratörü
# ? Kullanımı: "mavi" in renkler_listesi
# ? Örnek 1:
renkler = ["mavi","yeşil","kırmızı","mor"]
print("mavi" in renkler)
print("turuncu" in renkler)
print("------------------------------------------")
# TODO Sıra Sizde
# TODO hafta_ici isimli bir liste oluşturarak haftanın günlerini ekleyiniz. Daha sonra sırasıyla Cuma ve 
# TODO Cumartesi günlerinin listede olup olmadığını kontrol ediniz.
hafta_ici = ["Pazartesi","Salı","Çaşamba","Perşembe","Cuma"]
print("Cuma" in hafta_ici)
print("Cumartesi" in hafta_ici)
print("------------------------------------------\n")

# * Liste Fonksiyonları
print("------------------Liste Fonksiyonları------------------------")
# * append - extend  - insert - remove - pop   - clear 
# * sort   - reverse - copy   - del    - index - count
# ? 1.Append Fonksiyonu : Listenin sonuna eleman eklemek için kullanılır.
# ? Örnek:
donanim = ["yazıcı","klavye","işlemci","bellek","sabit disk"]
donanim.append("fare")
print(donanim),

# ? 2.Extend Fonksiyonu : Listeleri birleştirmek için kullanılır.
# ? Örnek:
yazilim = ["işletim sistemi","web tarayıcı"]
donanim.extend(yazilim)
print(donanim)
print(yazilim)

# !!!! Önemli NOT: Birleştirmek için + operatörüde kullanılabilir. Fakat listenin içeriğini değiştirmez!
liste1 = ["yazıcı","klavye","işlemci","bellek","sabit disk"]
liste2 = ["işletim sistemi","web tarayıcı"]
print(liste1 + liste2)
print(liste1)
print(liste2)

# ? 3.insert Fonksiyonu : Listenin belirtilen konumuna (indeksine) eleman eklemek için kullanılır.
# ? Örnek:
yazilim.insert(1,"Microsoft Visual Studio Code")
print(yazilim)

# ? 4. remove Fonksiyonu : Listenin bir elemanını değeri ile çıkarmak(silmek) için kullanılır.
# ? Örnek:
yazilim.remove("web tarayıcı")
print(yazilim)


# ? 5. pop Fonksiyonu : Listenin bir elemanını indeksi ile silmek için kullanılır
# ? Örnek:
yazilim.pop(0)
print(yazilim)

# ? 6. clear Fonksiyonu: Listeyi temizlemek için kullanılır
# ? Örnek:
yazilim.clear()
print(yazilim)

# ? 7. index Fonksiyon: bir elemanın index değerini verir.
# ? Örnek:
yazilim.append("Microsoft Visual Studio Code")
yazilim.append("Phyton")
yazilim.append("Java")
yazilim.append("C++")
yazilim.append("Windows")
yazilim.append("Chrome")
yazilim.append("Linux")
yazilim.append("Paint")
yazilim.append("Java")
yazilim.append("Java")
yazilim.append("Chrome")
print(yazilim.index("Linux"))
print(yazilim.index("C++"))

# ? count Fonksiyonu: bir elemandan listede kaç tane olduğunu bulur.
# ? Örnek:
print(yazilim.count("C++"))
print(yazilim.count("Java"))
print(yazilim.count("Chrome"))

# ? sort Fonksiyonu: bir listenin elemanlarını veri tiplerine göre(alfabetik yada sayısal olarak) sıralar
# ? Örnek
yazilim.sort()
print(yazilim)

# ? reverse Fonksiyonu: bir listenin elemanların sırasını tersine çevirir.
# ? Örnek:
yazilim.reverse()
print(yazilim)

# ? copy Fonksiyonu: bir listenin elemanlarını başka bir listeye kopyalar
# ? Örnek:
yeni_liste = yazilim.copy()
print(yeni_liste)

# ? del fonksiyonu: indeksi verilen elemanı siler. pop fonksiyonuna benzer ama kullanımı biraz farklı
# ? Örnek:
del yazilim[4]
# yazilim.pop(4)
print(yazilim)

# ! Önemli Not:
# ! pop , remove ve del fonksiyonları silme işlemi yapar. remove fonksiyonunda verilen değer silinirken
# ! pop ve del fonksiyonunda indeks numarasına göre silme yapar. pop ve del fonksiyonlarının kullanımı farklıdır!

# TODO aşağıdaki soruları meyveler listesine cevaplayın
meyveler = ["elma","armut","muz","avokado","vişne","portakal","mandalina","kiraz"]
# TODO Soru 1: meyveler listesinin 3. indekse sahip olan elemanını silin ve ekrana yazdırın
meyveler.pop(3)
print(meyveler)

# TODO Soru 2: meyveler listesinin sonuna "çilek" meyvesini ekleyin ve ekrana yazdırın
meyveler.append("çilek")
print(meyveler)

# TODO Soru 3: meyveler listesini alfabetik olarak sıralayın ve ekrana yazdırın
meyveler.sort()
print(meyveler)

# TODO Soru 4: meyveler listesinin sırasını tersine çevirin ve ekrana yazdırın
meyveler.reverse()
print(meyveler)

# TODO Soru 5: meyveler listesinin 5. indeksine "elma" meyvesini ekleyin" ve ekrana yazdırın
meyveler.insert(5,"elma")
print(meyveler)

# TODO Soru 6: meyveler listesinin içinde kaç tane "elma" değeri olduğunu bulun ve ekrana yazdırın
print(meyveler.count("elma"))


# ? İç içe liste Oluşturma
# ? Örnek:
meyveler=["elma","çilek","armut"]
alisveris_listesi=["süt","peynir",meyveler]
print(alisveris_listesi)

# ? Örnek: Farklı bir örnek daha
kategori_lisesi=["Bilgisayar","Telefon","Televizyon"]
bilgisayar_listesi=["Masaüstü Biglisayarlar","Dizüstü Bilgisayarlar","Oyuncu Biglisayarları","Toplama Bilgisayarlar"]
telefon_listesi=["Tuşlu Telefonlar","Akıllı Telefonlar","Ev telefonları"]
televizyon_listesi=["Tüplü Televizyon","LCD Televizyonlar","OLED Televizonlar"]






