cevap = input("Kütüphane üyesi misiniz? (E/H):").strip().lower()
üye = cevap == "e"
geciken = int(input("Geciken gün sayisini giriniz:"))

if üye and geciken == 0:
    print("Üyeler için gecikme ücreti yoktur.")
elif not üye:
    print("Önce kütüphaneye üye olmaniz gerekmektedir.")
else:
    print(f"Gecikme ücretiniz: {geciken * 7} TL")