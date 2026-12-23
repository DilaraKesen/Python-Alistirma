ortalama = float(input("Dönem ortalamanizi giriniz:"))

if ortalama < 0 or ortalama > 100:
    print("Geçersiz ortalama! 0 ile 100 arasında bir değer giriniz.")
else:
    if ortalama >= 90:
        harf = "FF"
    elif ortalama >= 85:
        harf = "BA"
    elif ortalama >= 80:
        harf = "BB"
    elif ortalama >= 75:
        harf = "CB"
    elif ortalama >= 70:
        harf = "CC"
    elif ortalama >= 65:
        harf = "DC"
    elif ortalama >= 60:
        harf = "DD"
    elif ortalama >= 50:
        harf = "FD"
    else:
        harf = "FF"

        print(f"Harf notunuz: {harf}")