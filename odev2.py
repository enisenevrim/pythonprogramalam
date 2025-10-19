
# Kullanıcıdan boy ve kilo bilgilerini alarak vücut kitle indeksini hesaplayan program
boy  =  float ( input ( "Boyunuzu Giriniz:" )) 
kilo  =  int ( input ( "Kilonuzu Giriniz:" ))

bki  =   kilo  / (boy ** 2)
if  ( bki  <  18.5 ): 
    print ( "Zayıf" ) 
elif  (bki >= 18.5  ve  bki < 25):
    print ( "Normal" ) 
elif  (bki >= 25  ve  bki < 30): 
    print ( "Fazla Kilolu" ) 
else : 
    print ( "Obez" )
    
    
# Kullanıcıdan üç sayı alarak en büyük sayıyı bulan program
sayi1 = float(input("1. sayıyı girin"))
sayi2 = float(input("2. sayıyı girin"))
sayi3 = float(input("3. sayıyı girin"))
en_buyuk = max(sayi1, sayi2, sayi3)
print("En büyük sayı:", en_buyuk)

# Kullanıcıdan vize ve final notlarını alarak harf notunu hesaplayan program
vize1 = float(input("Vize 1 notu: "))
vize2 = float(input("Vize 2 notu: "))
final = float(input("Final notu: "))

toplam_not = (vize1 * 0.3) + (vize2 * 0.3) + (final * 0.4)

if toplam_not >= 90:
    harf = "AA"
elif toplam_not >= 85:
    harf = "BA"
elif toplam_not >= 80:
    harf = "BB"
elif toplam_not >= 75:
    harf = "CB"
elif toplam_not >= 70:
    harf = "CC"
elif toplam_not >= 65:
    harf = "DC"
elif toplam_not >= 60:
    harf = "DD"
elif toplam_not >= 55:
    harf = "FD"
else:
    harf = "FF"

print("Toplam Not: {:.2f}".format(toplam_not))
print("Harf Notu:", harf)

# Kullanıcıdan şekil türünü (üçgen veya dörtgen) ve kenar uzunluklarını alarak şeklin türünü belirleyen program
sekil = input("Hangi şekli kontrol etmek istiyorsunuz? (Üçgen / Dörtgen): ").lower()

if sekil == "dörtgen":
    a = int(input("1. kenar: "))
    b = int(input("2. kenar: "))
    c = int(input("3. kenar: "))
    d = int(input("4. kenar: "))

    if a == b == c == d:
        print("Bu bir kare.")
    elif a == c and b == d:
        print("Bu bir dikdörtgen.")
    else:
        print("Bu normal bir dörtgen.")

elif sekil == "üçgen":
    a = int(input("1. kenar: "))
    b = int(input("2. kenar: "))
    c = int(input("3. kenar: "))

    
    if (a + b > c) and (a + c > b) and (b + c > a):
        if a == b == c:
            print("Bu eşkenar üçgen.")
        elif a == b or b == c or a == c:
            print("Bu ikizkenar üçgen.")
        else:
            print("Bu normal bir üçgen.")
    else:
        print("Bu kenarlar bir üçgen oluşturamaz")

else:
    print("Sadece 'üçgen' veya 'dörtgen' yazabilirsiniz.")


