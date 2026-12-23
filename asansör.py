asansörün_kapasitesi= int(input("Asansörün kapasitesini giriniz: (kg)"))
binen_kişi_sayisi= int(input("Binen kişi sayısını giriniz:"))
ortalama_ağırlık= float(input("Ortalama ağırlığı giriniz: (kg)"))
print("asansör hareket edebilir mi?", binen_kişi_sayisi * ortalama_ağırlık <= asansörün_kapasitesi)