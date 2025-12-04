def en_sik_kelime(metin):
    kelimeler = metin.lower().split()
    sayac = {}
    
    for kelime in kelimeler:
        if kelime in sayac:
            sayac[kelime] += 1
        else:
            sayac[kelime] = 1
    
    en_sik = None
    max_sayi = 0
    
    for kelime, sayi in sayac.items():
        if sayi > max_sayi:
            en_sik = kelime
            max_sayi = sayi
    
    return en_sik, max_sayi

# Örnek kullanım:
metin = "Python ile kod yazmak çok eğlenceli çünkü Python çok güçlü bir dil"
sonuc = en_sik_kelime(metin)
print(f"En sık geçen kelime: '{sonuc[0]}' ({sonuc[1]} kez)")
