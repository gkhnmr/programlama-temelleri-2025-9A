sayi = 1919
print(sayi)

pi_sayisi = 3.14
print(pi_sayisi)

print("sayi değişkeninin veri tipi: ", type(sayi))
print("pi_sayisi değişkeninin veri tipi: ", type(pi_sayisi))


#Örnek: Sayısal veri tipleri ile aritmetiksel işlemler yapabiliriz
not1 = 56
not2 = 74
not3 = 89
ortalama = (not1 + not2 + not3) / 3
print(ortalama)


print(not1 > not2)

# input() fonksiyonu kullanıcıdan veri girişi almaya yarar!
# Örnek: Not: sayısal verilerde int() fonksiyonu ile dönüşüm yapmalıyız
yas= int(input("Yaşınızı giriniz:"))
print(yas)

#input yöntemiyle kullanıcıdan adını ve soyadını ayrı ayrı isteyin ve bu bilgileri terminal'de yazdırın!
#NOT: metinsel verilerde int() fonskiyonu ile dönüşüm yapmamıza gerek yok!
ad = input("Adınızı girin: ")
soyad = input("Soyadınızı girin: ")
print(ad, soyad)