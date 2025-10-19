#mükemmel sayı
def mukemmel_mi(sayi):
    toplam = 0
    for i in range(1, sayi):
        if sayi % i == 0:   
            toplam += i
    return toplam == sayi


print("1 ile 1000 arasındaki mükemmel sayılar:")
for n in range(1, 1001):
    if mukemmel_mi(n):
        print(n)
        
#ebob bulma
def ebob_bulma(sayı1,sayı2):

    i = 1
    ebob = 1
    while (i <= sayı1 and i <= sayı2 ):
        if ( not (sayı1 % i) and not (sayı2 % i)):
            ebob = i
        i += 1
    return ebob
sayı1 = int(input("Sayı-1:"))
sayı2 = int(input("Sayı-2:"))

print("Ebob:",ebob_bulma(sayı1,sayı2))

#EKOK bulma

def ekok_bulma(sayı1,sayı2):
    
    i = 2
    ekok = 1
    while True:
        if (sayı1 % i == 0 and sayı2 % i == 0):
            ekok *= i
            sayı1 //= i
            sayı2 //= i
        elif (sayı1 % i ==  0 and sayı2 % i != 0):
            ekok *= i
            sayı1 //= i
        elif (sayı1 % i != 0 and sayı2 % i == 0):
            ekok *= i
            sayı2 //= i
        else:
            i += 1
        if (sayı1 == 1 and sayı2 == 1):
            break
    return ekok

sayı1 = int(input("Sayı1:"))
sayı2 = int(input("Sayı2:"))

print("Ekok:",ekok_bulma(sayı1,sayı2))

#PiSagor üçlüleri
def pisagor_bulma():
    pisagor_listesi = list()
    for i in range(1,101):
        for j in range(1,101):
            c = (i ** 2 + j ** 2) ** 0.5
            if (c == int(c) ):
                pisagor_listesi.append((i,j,int(c)))
    return pisagor_listesi
for i in pisagor_bulma():
    print(i)
    
    