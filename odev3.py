# Mükemmel Sayı Bulma
sayı  =  int ( input ( "Sayı:" ))
i  =  1 
toplam  =  0 
while  ( i  <  sayı ): 
    if  ( sayı  %  i  ==  0 ): 
        toplam  +=  i 
    i  +=  1
if  ( toplam  ==  sayı ): 
    print ( sayı , "mükemmel bir sayıdır." ) 
else : 
    print ( sayı , "mükemmel bir sayı değildir." )
    
 # Armstrong Sayısı Bulma
sayı  =  input ( "Sayı:" ) 
basamak_sayisi  =  len ( sayı ) 
sayı  =  int ( sayı ) 
basamak  =  0 
toplam  =  0
gecici_sayısı  =  sayı
while  ( gecici_sayısı  >  0 ):
    basamak  =  gecici_sayısı  %  10
    toplam  +=  basamak  **  basamak_sayisi
    gecici_sayısı  //=  10
if  ( toplam  ==  sayı ): 
    print ( sayı , "bir armstrong sayısıdır." ) 
else : 
    print ( sayı , "bir armstrong sayısı değildir." )
    
# Kullanıcıdan Sayı Alıp Toplama
toplam = 0
sayı  =  input ( "Sayı:" )
    
if  ( sayı  ==  "q" ): 
    print ( "Çıkış Yapılıyor..." )
    exit ()
sayı  =  int ( sayı )
toplam  +=  sayı
print ( "Girdiğiniz Sayıların Toplamı:" , toplam )

