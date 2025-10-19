sys_kul_adı = "enise" 

sys_parola  = "12345"

giriş_hakkı = 3
while True:
    kullanıcı_adı = input("Kullanıcı Adı:")
    parola = input("Parola:")

    if (kullanıcı_adı != sys_kul_adı and parola == sys_parola):
        print("Kullanıcı adı hatalı")
        giriş_hakkı -= 1
        print("Giriş Hakkı: ", giriş_hakkı)
    elif (kullanıcı_adı == sys_kul_adı and parola != sys_parola):
        print("Parola hatalı")
        giriş_hakkı -= 1

        print("Giriş Hakkı: ", giriş_hakkı)
    elif (kullanıcı_adı != sys_kul_adı and parola != sys_parola):
        print("Kullanıcı adı ve parola hatalı")
        giriş_hakkı -= 1
        print("Giriş Hakkı: ", giriş_hakkı)

    else:
        print("Başarıyla giriş yaptınız")
        break
    if (giriş_hakkı == 0 ):

        print("Giriş hakkınız bitti")
        break

