import random

def rota_uzunlugu(rota, mesafe):
    toplam = 0
    for i in range(len(rota) - 1):
        toplam += mesafe[rota[i]][rota[i + 1]]
    return toplam

def tur_olustur(mesafe, feromon, alfa, beta):
    rota = [0]
    mevcut = 0
    ziyaret_edilmemis = list(range(1, len(mesafe)))
    while ziyaret_edilmemis:
        puanlar = []
        for hedef in ziyaret_edilmemis:
            iz = feromon[mevcut][hedef]
            uzaklik = mesafe[mevcut][hedef]
            puanlar.append(iz ** alfa * (1 / uzaklik) ** beta)
        sonraki = random.choices(ziyaret_edilmemis, weights=puanlar)[0]
        rota.append(sonraki)
        ziyaret_edilmemis.remove(sonraki)
        mevcut = sonraki
    rota.append(0)
    return rota

def feromon_azalt(feromonlar, buharlasma):
    for i in range(len(feromonlar)):
        for j in range(len(feromonlar)):
            feromonlar[i][j] *= 1 - buharlasma

def odul_ekle(feromonlar, rotalar, mesafeler):
    for rota in rotalar:
        odul = 1 / rota_uzunlugu(rota, mesafeler)
        for i in range(len(rota) - 1):
            baslangic = rota[i]
            bitis = rota[i + 1]
            feromonlar[baslangic][bitis] += odul
