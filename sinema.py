yaş = int(input("Yaşinizi giriniz: "))
gün = input("Hangi gün gideceksiniz?:").lower()
if yaş < 7:
    print("Ücretsiz")
elif gün == "çarşamba":
    print("Çarşamba günü 7 yaş ve üzeri olanlara 120 TL")
elif yaş < 26:
    print("Öğrenci bileti: 85 TL")