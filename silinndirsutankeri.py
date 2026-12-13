import math

r = float (input("Yariçapi girin: "))
h = float (input("Yüksekliği girin: "))

hacim = math.pi * (r ** 2) * h
litre = hacim * 1000

print ("Hacim (m^3):", round(hacim,2))
print ("Hacim (litre):", round(litre,2)) 