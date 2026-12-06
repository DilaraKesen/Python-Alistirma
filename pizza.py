import math

pizzanin_yariçapi= float(input("Pizzanin yariçapini giriniz: (cm)"))
pizzanin_alani= math.pi * (pizzanin_yariçapi ** 2)
pizzanin_fiyati= float(input("Pizzanin fiyatini giriniz: (TL)"))

pizzanin_1_cm2_fiyati= pizzanin_fiyati / pizzanin_alani
print("Pizzanin 1 cm2 fiyati:", round(pizzanin_1_cm2_fiyati, 2), "TL") 