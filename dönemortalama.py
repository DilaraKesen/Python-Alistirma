vize = float(input("Vize notunuzu giriniz:"))
kisa_sinav = float(input("Kisa sinav notunuzu giriniz:"))
final = float(input("Final notunuzu giriniz:"))
ortalama = vize * 0.20 + kisa_sinav * 0.40 + final * 0.40
print("Dönem ortalamaniz:", round(ortalama,2))