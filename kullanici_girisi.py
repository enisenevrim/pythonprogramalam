print("********Kullanıcı Girişi********")
sys_kul_adı = "enise" 

sys_parola  = "12345" 

kullanıcı_adı = input("Kullanıcı adını giriniz:") 
parola =  input("Parolanızı giriniz:")

if (kullanıcı_adı != sys_kul_adı and parola == sys_parola):
    print("Kullanıcı adı Hatalı")
elif (kullanıcı_adı == sys_kul_adı and parola != sys_parola):
    print("Parola Hatalı...")
elif (kullanıcı_adı != sys_kul_adı and parola != sys_parola):
    print("Kullanıcı adı ve parola Hatalı")
else:
    print("Başarıyla giriş yaptınız")
