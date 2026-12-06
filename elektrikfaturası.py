tüketim = float(input("Aylik tüketim (kWh): "))
birim_fiyat = float(input("Birim fiyat (TL/kWh): "))

tutar = tüketim * birim_fiyat
kdv = tutar * 0.20
genel_toplam = tutar + kdv

print(f"Tutar: {tutar: .2f} TL")
print(f"KDV: {kdv: .2f} TL")
print(f"Toplam: {genel_toplam: .2f} TL")