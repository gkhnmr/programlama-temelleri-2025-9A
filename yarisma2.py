import random

def oyun():
    gizli = random.randint(1, 50)
    hak = 7
    print("1 ile 50 arasında bir sayı tuttum. Tahmin et bakalım!")
    
    while hak > 0:
        tahmin = int(input(f"{hak} hakkın kaldı. Tahminin: "))
        if tahmin == gizli:
            print("Tebrikler! Doğru tahmin")
            break
        elif tahmin < gizli:
            print("Daha büyük bir sayı dene.")
        else:
            print("Daha küçük bir sayı dene.")
        hak -= 1
    else:
        print(f"Üzgünüm, doğru cevap {gizli}’ydi")

oyun()
