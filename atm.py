print("""
İşlemler:
1. Bakiye Sorgulama
2. Para Yatırma
3. Para Çekme
Programdan 'a' tuşu ile çıkabilirsiniz.
""")

bakiye  = 1000 

while True:
    işlem = input("İşlemi giriniz:")

    if (işlem == "a"):
        print("Yine bekleriz")
        break
    elif (işlem == "1"):
        print("Bakiyeniz {} tldir".format(bakiye))
    elif (işlem == "2"):
        miktar = int(input("Yatırmak istediğiniz tutar:"))

        bakiye += miktar
    elif (işlem == "3"):
        miktar = int(input("Çekmek istediğiniz tutar:"))
        if (bakiye - miktar < 0 ):
            print("bakiye yetersiz")
            print("Bakiyeniz {} tldir".format(bakiye))
            continue
        bakiye -= miktar
    else:
        print("Lütfen geçerli bir işlem giriniz.")
