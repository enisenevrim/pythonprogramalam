
# Kullanıcıdan üç sayı alıp bu sayıların çarpımını ekrana yazdıran program 
a = float(input("1. sayı: "))
b = float(input("2. sayı: "))
c = float(input("3. sayı: "))
carpim = a * b * c
print("Çarpım = {}".format(carpim))

#kullanıcıdan alınan kilo boy ile beden kitle indeksi hesaplama
kilo = float(input("Kilo : "))
boy = float(input("Boy : "))
bki = kilo / (boy * boy)
print("Beden Kitle İndeksi: {:.2f}".format(bki))

# Kullanıcıdan kilometredeki yakan miktar ve kaç km yol yapıldığını alıp toplam tutarı ekrana yazdıran program
yakan_miktar  =  float ( input ( "Kilometredeki yakan miktarı:" ))
kilometre  =  int ( input ( "Kaç km yol yaptınız:" ))
print ( "Tutar: {} tl" . format ( yakan_miktar  *  kilometre ))

# Kullanıcıdan ad, soyad ve numara bilgilerini alıp ekrana yazdıran program
ad = input("Ad: ")
soyad = input("Soyad: ")
numara = input("Numara: ")
print(ad)
print(soyad)
print(numara)

# İki sayının değerlerini birbirleri ile değiştiren program
x = input(" ilk sasyıyı giriniz ")
y = input("ikinci sayıyı giriniz ")
print("ilk sayının asıl hali", x, "ikinci sayının asıl hali", y)
x, y = y, x
print("ilk sayının değiştirildikten sonraki hali", x, "ikinci sayının değiştirildikten sonraki hali", y)

# Kullanıcıdan dik kenarların uzunluklarını alıp hipotenüsü hesaplayan program
import math

a = float(input("a (dik kenar): "))
b = float(input("b (dik kenar): "))
c = math.sqrt(a**2 + b**2)
print("Hipotenüs (c): {:.4f}".format(c))


