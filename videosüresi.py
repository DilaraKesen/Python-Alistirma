toplam_saniye = 4050

saat = toplam_saniye // 3600
kalan_saniye = toplam_saniye % 3600

dakika = kalan_saniye // 60 
saniye = kalan_saniye % 60

print(f"{toplam_saniye} saniye = {saat} saat, {dakika} dakika, {saniye} saniyedir.")